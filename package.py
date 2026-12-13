"""Builds the upload archives and checks them. It never changes output.csv or the original session files.

  python package.py               code.zip and chat_transcript.zip
  python package.py transcript    chat_transcript.zip only; run it again after closing the last coding session
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SESSIONS = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT.parent))
SKIP = {".cache", "__pycache__", ".venv"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
TOKEN = re.compile(r"\b(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16})")
KEPT_EMAILS = {"noreply@anthropic.com"}


def api_key():
    for line in (ROOT / ".env").read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("OPENAI_API_KEY="):
            return line.split("=", 1)[1].strip().strip("\"'")
    sys.exit("no OPENAI_API_KEY in .env, so the archives cannot be checked for it")


def zip_folder(folder, target, prefix=""):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(p for p in folder.rglob("*") if p.is_file()):
            z.write(path, prefix + path.relative_to(folder).as_posix())


def fresh(name):
    folder = ROOT / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir()
    return folder


def build_code():
    stage = fresh("submission-stage")
    shutil.copytree(ROOT / "code", stage, dirs_exist_ok=True, ignore=lambda _, names: SKIP & set(names))
    zip_folder(stage, ROOT / "code.zip")


def walk(item):
    yield item
    for child in item.values() if isinstance(item, dict) else item if isinstance(item, list) else ():
        yield from walk(child)


def private_images(records):
    """The data of every picture read from outside the repository: screenshots with other people's names, a QR code."""
    reads, images = set(), set()
    for o in walk(records):
        if isinstance(o, dict) and o.get("type") == "tool_use" and isinstance(o.get("input"), dict):
            path = str(o["input"].get("file_path", "")).replace("\\", "/").lower()
            if path.endswith((".png", ".jpg", ".jpeg")) and ROOT.parent.name.lower() in path and ROOT.name.lower() not in path:
                reads.add(o["id"])
    for o in walk(records):
        if isinstance(o, dict) and o.get("type") == "tool_result" and o.get("tool_use_id") in reads:
            images |= {q["data"] for q in walk(o.get("content")) if isinstance(q, dict) and isinstance(q.get("data"), str)}
    return images


def redact(item, images, counts):
    if isinstance(item, dict):
        return {k: redact(v, images, counts) for k, v in item.items()}
    if isinstance(item, list):
        return [redact(v, images, counts) for v in item]
    if not isinstance(item, str):
        return item
    for image in images:
        if image in item:
            counts["images"] += item.count(image)
            item = item.replace(image, "[image redacted]")

    def hide(match):
        if match[0].lower() in KEPT_EMAILS:
            return match[0]
        counts["emails"] += 1
        return "[email redacted]"
    return EMAIL.sub(hide, item)


def build_transcript():
    if not SESSIONS.is_dir():
        sys.exit(f"no coding sessions found in {SESSIONS}")
    stage, counts = fresh("agent-trace") / "claude-code", {"images": 0, "emails": 0}
    for path in sorted(p for p in SESSIONS.rglob("*") if p.is_file() and "memory" not in p.relative_to(SESSIONS).parts):
        target = stage / path.relative_to(SESSIONS)
        target.parent.mkdir(parents=True, exist_ok=True)
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix in (".jsonl", ".record"):
            records = [json.loads(line) for line in text.splitlines() if line.strip()]
            images = private_images(records)
            text = "".join(json.dumps(redact(r, images, counts), ensure_ascii=False) + "\n" for r in records)
        else:
            text = redact(text, (), counts)
        target.write_text(text, encoding="utf-8", newline="\n")
    print(f"redacted {counts['emails']} email addresses and {counts['images']} pictures in the copies")
    zip_folder(ROOT / "agent-trace", ROOT / "agent-trace.zip", "agent-trace/")
    with zipfile.ZipFile(ROOT / "chat_transcript.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "log.txt", "log.txt")
        z.write(ROOT / "agent-trace.zip", "agent-trace.zip")


def check(name, key):
    """Stops when an archive is damaged or holds the key, a token or an email address."""
    with zipfile.ZipFile(ROOT / name) as z:
        if z.testzip():
            sys.exit(f"{name} is damaged")
        for member in z.namelist():
            text = z.read(member).decode("utf-8", "replace")
            emails = set() if member.endswith(".zip") else {e.lower() for e in EMAIL.findall(text)} - KEPT_EMAILS
            if key in text or TOKEN.search(text) or emails or Path(member).name == ".env":
                sys.exit(f"{name}: {member} holds private data ({len(emails)} email addresses)")
        print(f"{name}: {len(z.namelist())} files, {(ROOT / name).stat().st_size / 1e6:.1f} MB, no key, token or email found")


if __name__ == "__main__":
    secret = api_key()
    built = ["agent-trace.zip", "chat_transcript.zip"]
    if sys.argv[1:] != ["transcript"]:
        build_code()
        built.insert(0, "code.zip")
    build_transcript()
    for archive in built:
        check(archive, secret)
