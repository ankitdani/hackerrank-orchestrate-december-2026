"""Read-only evidence tools. Every tool hides records published after the request's as_of date."""
import csv
import logging
import re
import sqlite3
from collections import defaultdict
from contextlib import closing
from functools import cache
from pathlib import Path

DATASET = Path(__file__).resolve().parent.parent / "dataset"
log = logging.getLogger(__name__)


@cache
def _index(table, key):
    """Rows of one SQLite table grouped by a column."""
    rows = defaultdict(list)
    with closing(sqlite3.connect((DATASET / f"{table}.sqlite").as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        for row in db.execute(f"SELECT * FROM {table}"):
            rows[row[key]].append(dict(row))
    return rows


def _visible(rows, as_of, *date_columns):
    """Rows whose dates are all on or before as_of, oldest first."""
    keep = [r for r in rows if all(r[c] <= as_of for c in date_columns)]
    return sorted(keep, key=lambda r: [r[c] for c in date_columns])


def load_requests(filename="marketing_requests.csv"):
    with open(DATASET / filename, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@cache
def _briefs():
    texts = [p.read_text(encoding="utf-8") for p in (DATASET / "campaign_briefs").glob("*.md")]
    return {re.search(r"\*\*Campaign ID\*\* `(\w+)`", text)[1]: text for text in texts}


def get_brief(request):
    return _briefs()[request["campaign_id"]]


def get_scopes(request):
    return _index("case_scopes", "case_id")[request["case_id"]]


def get_ad(ad_id):
    return _index("ads", "ad_id")[ad_id][0]


def _with_reports(delivery, as_of):
    key = delivery["delivery_id"]
    return delivery | {
        "outcomes": _visible(_index("outcome_reports", "delivery_id")[key], as_of, "reported_on"),
        "secondary": _visible(_index("secondary_reports", "delivery_id")[key], as_of, "reported_on"),
    }


def get_performance(request):
    """Deliveries in the case's scopes, each with its visible outcome and secondary reports."""
    as_of = request["as_of"]
    rows = [d for s in get_scopes(request) for d in _index("delivery_report", "scope_id")[s["scope_id"]]]
    found = [_with_reports(d, as_of) for d in _visible(rows, as_of, "delivery_date")]
    total = sum(len(_index(t, "delivery_id")[d["delivery_id"]])
                for d in rows for t in ("outcome_reports", "secondary_reports"))
    hidden = total - sum(len(d["outcomes"]) + len(d["secondary"]) for d in found)
    if hidden:
        log.debug("evidence_excluded case_id=%s kind=reports count=%d as_of=%s", request["case_id"], hidden, as_of)
    return found


def get_limits(request):
    """Ad limits published and in effect by as_of, oldest first."""
    as_of = request["as_of"]
    rows = [r for s in get_scopes(request) for r in _index("ad_limits", "scope_id")[s["scope_id"]]]
    found = _visible(rows, as_of, "effective_on", "reported_on")
    if len(found) < len(rows):
        log.debug("evidence_excluded case_id=%s kind=limits count=%d as_of=%s",
                 request["case_id"], len(rows) - len(found), as_of)
    return found


def get_comparisons(request):
    rows = [r for d in get_performance(request) for r in _index("ab_tests", "delivery_id")[d["delivery_id"]]]
    return _visible(rows, request["as_of"], "reported_on")


def get_video_segments(request):
    rows = [r for d in get_performance(request)
            for r in _index("video_segment_metrics", "delivery_id")[d["delivery_id"]]]
    return _visible(rows, request["as_of"], "reported_on")


def get_peers(request):
    """Peer deliveries for the same campaign, with their scope for judging comparability."""
    as_of = request["as_of"]
    peers = [a for a in _index("ads", "campaign_id")[request["campaign_id"]] if a["ad_source"] == "peer"]
    rows = [d for a in peers for d in _index("delivery_report", "ad_id")[a["ad_id"]]]
    return [_with_reports(d, as_of) | {"scope": _index("case_scopes", "scope_id")[d["scope_id"]][0]}
            for d in _visible(rows, as_of, "delivery_date")]


def source_ids(request):
    """Every record ID this case may cite. Future records are absent because the tools never return them."""
    ids = {request["case_id"], request["campaign_id"]}
    ids |= {s["scope_id"] for s in get_scopes(request)}
    ids |= {a["ad_id"] for a in _index("ads", "campaign_id")[request["campaign_id"]]}
    ids |= {r["limit_id"] for r in get_limits(request)}
    ids |= {r["comparison_id"] for r in get_comparisons(request)}
    ids |= {r["segment_report_id"] for r in get_video_segments(request)}
    for d in get_performance(request) + get_peers(request):
        ids |= {d["delivery_id"], d["scope_id"]} | {r["report_id"] for r in d["outcomes"] + d["secondary"]}
    return ids
