"""OpenAI calls with a disk cache and a spend limit, plus one set of notes per ad image or video.

Create or complete media_notes.json with: python code/model.py
"""
import argparse
import base64
import hashlib
import json
import logging
import os
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path

import tools

HERE = Path(__file__).resolve().parent
CACHE = HERE / ".cache"
MEDIA_NOTES = HERE / "media_notes.json"
SPEND_LIMIT_USD = 4.75  # the budget is $5; the gap covers calls already in flight
LUNA, SOL = "gpt-6-luna", "gpt-6.2-sol"
PRICES = {LUNA: (0.10, 0.01, 0.50), SOL: (2.00, 0.10, 10.00)}  # USD per 1M input, cached input, output tokens
log = logging.getLogger(__name__)
_lock = threading.Lock()


class ModelError(Exception):
    """The call finished without a usable answer."""


class SpendLimitReached(Exception):
    """No further paid call is allowed."""


@cache
def _client():
    from openai import OpenAI  # imported here so cached runs and tests need neither the package nor a key
    env_file = HERE.parent / ".env"
    if "OPENAI_API_KEY" not in os.environ and env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "OPENAI_API_KEY":
                os.environ["OPENAI_API_KEY"] = value.strip().strip("\"'")
    return OpenAI(max_retries=4, timeout=600)


def spent():
    """Total USD paid so far, across every run."""
    ledger = CACHE / "spend.jsonl"
    if not ledger.exists():
        return 0.0
    return sum(json.loads(line)["cost_usd"] for line in ledger.read_text(encoding="utf-8").splitlines())


def cost_usd(model, usage, tier):
    fresh, cached, output = PRICES[model]
    hits = usage["cached_tokens"]
    total = ((usage["input_tokens"] - hits) * fresh + hits * cached + usage["output_tokens"] * output) / 1e6
    return total / 2 if tier == "flex" else total


def call(stage, subject, instructions, content, schema, model=LUNA, effort="low", max_output_tokens=8000):
    """One structured answer. Returns the parsed JSON plus its recorded usage, from the cache when possible."""
    params = {
        "model": model, "instructions": instructions, "input": [{"role": "user", "content": content}],
        "reasoning": {"effort": effort}, "max_output_tokens": max_output_tokens,
        "text": {"format": {"type": "json_schema", "name": stage, "strict": True, "schema": schema}},
    }
    key = hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()
    saved = CACHE / f"{key}.json"
    if saved.exists():
        record = json.loads(saved.read_text(encoding="utf-8"))
        return record["answer"], record["usage"]

    with _lock:
        if spent() >= SPEND_LIMIT_USD:
            log.error("spend_limit_reached stage=%s subject=%s limit_usd=%.2f", stage, subject, SPEND_LIMIT_USD)
            raise SpendLimitReached(f"${SPEND_LIMIT_USD} already spent")
    started = time.monotonic()
    # Flex is half price and slower. gpt-6.2-sol does not offer it.
    response = _client().responses.create(**params, service_tier="flex" if model == LUNA else "default")
    usage = {"model": model, "input_tokens": response.usage.input_tokens,
             "cached_tokens": response.usage.input_tokens_details.cached_tokens,
             "output_tokens": response.usage.output_tokens}
    usage["cost_usd"] = cost_usd(model, usage, response.service_tier)
    # Record the cost before judging the answer: unusable answers are billed too.
    with _lock:
        CACHE.mkdir(exist_ok=True)
        with open(CACHE / "spend.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"stage": stage, "subject": subject, **usage}) + "\n")
    log.info("model_call stage=%s subject=%s model=%s tier=%s tokens_in=%d tokens_out=%d cost_usd=%.5f duration_s=%.1f",
             stage, subject, model, response.service_tier, usage["input_tokens"], usage["output_tokens"],
             usage["cost_usd"], time.monotonic() - started)
    if response.status != "completed":
        raise ModelError(f"{stage} {subject}: response {response.status}")
    try:
        answer = json.loads(response.output_text)
    except ValueError as e:  # a refusal has no JSON text
        raise ModelError(f"{stage} {subject}: no JSON answer") from e
    partial = saved.with_suffix(f".{threading.get_ident()}.tmp")
    partial.write_text(json.dumps({"answer": answer, "usage": usage}, ensure_ascii=False), encoding="utf-8")
    os.replace(partial, saved)
    return answer, usage


def _program(name):
    """ffmpeg or ffprobe from PATH, or from the folder in FFMPEG_DIR."""
    found = shutil.which(name, path=os.environ.get("FFMPEG_DIR")) or shutil.which(name)
    if not found:
        raise FileNotFoundError(f"{name} is not on PATH; set FFMPEG_DIR to its folder")
    return found


def video_frames(path):
    """(seconds, JPEG bytes) every half second."""
    seconds = float(subprocess.run(
        [_program("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, check=True, text=True).stdout)
    frames = []
    for t in (half / 2 for half in range(int(seconds * 2) + 1)):
        if t > seconds - 0.1:  # ffmpeg fails when asked for the very end of a video
            break
        image = subprocess.run(
            [_program("ffmpeg"), "-v", "error", "-ss", str(t), "-i", str(path), "-frames:v", "1",
             "-f", "image2pipe", "-c:v", "mjpeg", "-q:v", "3", "-"], capture_output=True, check=True).stdout
        frames.append((t, image))
    return frames


def _object(**properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


_TEXT, _NUMBER = {"type": "string"}, {"type": ["number", "null"]}
MEDIA_SCHEMA = _object(
    summary=_TEXT,
    visible_text={"type": "array", "items": _object(
        text=_TEXT, english=_TEXT, start_s=_NUMBER, end_s=_NUMBER, top_pct=_NUMBER, bottom_pct=_NUMBER)},
    scenes={"type": "array", "items": _object(start_s={"type": "number"}, end_s={"type": "number"}, description=_TEXT)},
    people=_TEXT, products=_TEXT, offer=_TEXT, call_to_action=_TEXT, places_and_addresses=_TEXT,
    languages={"type": "array", "items": _TEXT},
)
MEDIA_INSTRUCTIONS = """You describe one advertisement so that others can make decisions without seeing it.
Report only what is visible. Never guess a brand, place, offer or claim that is not shown.
- visible_text: every readable line, copied exactly in its original script, with an English translation in `english`
  (repeat the text if it is already English). Copy addresses, dates, prices and small print in full.
  For a still image, top_pct and bottom_pct give the line's vertical position, where 0 is the top edge and 100 the
  bottom, and start_s and end_s are null. For a video, start_s and end_s are the first and last frame times that show
  the line, and top_pct and bottom_pct are null.
- scenes: for a video, the shots in order with start and end times taken from the frame labels. For a still, [].
- Use an empty string when a field does not apply. If text is too small or blurred to read, say so in summary.
A video is given as labelled frames without sound, so never describe its audio."""


def _image(data):
    return {"type": "input_image", "detail": "high",
            "image_url": "data:image/jpeg;base64," + base64.b64encode(data).decode()}


def describe(media_path):
    path = tools.DATASET / media_path
    if path.suffix == ".mp4":
        content = [{"type": "input_text", "text": "Video frames in order."}]
        for t, image in video_frames(path):
            content += [{"type": "input_text", "text": f"Frame at {t:.1f} s"}, _image(image)]
    else:
        content = [{"type": "input_text", "text": "Still image."}, _image(path.read_bytes())]
    return call("media_notes", media_path, MEDIA_INSTRUCTIONS, content, MEDIA_SCHEMA,
                max_output_tokens=20000)[0]


def media_paths():
    return sorted({p for ads in tools._index("ads", "ad_id").values() for p in ads[0]["media_path"].split("\n") if p})


def load_media_notes():
    return json.loads(MEDIA_NOTES.read_text(encoding="utf-8")) if MEDIA_NOTES.exists() else {}


def write_media_notes(paths):
    """Describe the given files and merge them into media_notes.json. Returns how many failed."""
    def attempt(path):
        try:
            return path, describe(path)
        except SpendLimitReached:
            return path, None
        except Exception:
            log.exception("media_failed path=%s", path)
            return path, None

    with ThreadPoolExecutor(8) as pool:
        results = dict(pool.map(attempt, paths))
    notes = load_media_notes() | {path: note for path, note in results.items() if note}
    MEDIA_NOTES.write_text(json.dumps(dict(sorted(notes.items())), ensure_ascii=False, indent=1) + "\n",
                           encoding="utf-8", newline="\n")
    failed = sum(note is None for note in results.values())
    log.info("media_done described=%d failed=%d total_spent_usd=%.4f", len(results) - failed, failed, spent())
    return failed


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx2").setLevel(logging.WARNING)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="media paths as written in ads.sqlite; all files by default")
    sys.exit(1 if write_media_notes(parser.parse_args().paths or media_paths()) else 0)
