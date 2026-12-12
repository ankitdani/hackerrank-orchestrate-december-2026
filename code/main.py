"""Plans every request and writes output.csv. Run with: python code/main.py"""
import argparse
import csv
import json
import logging
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import model
import rules
import solver
import tools

OUTPUT = Path(__file__).resolve().parent.parent / "output.csv"
TRACES = Path(__file__).resolve().parent / "traces"
log = logging.getLogger(__name__)

COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
           "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
STATUSES_WITH_VALUE = {"confirmed", "partial_window", "projected"}
STATUSES_WITHOUT_VALUE = {"pending", "unavailable"}
UNITS = {"cost_per_outcome": "USD", "net_value": "USD", "max_confirmed_outcomes": "count"}
REASONS = {
    "no_outcomes": "no qualifying outcomes",
    "outcome_pending": "the qualifying outcome is still pending",
    "outcome_unavailable": "the primary metric cannot be calculated",
    "secondary_pending": "the secondary metric is still pending",
    "secondary_unavailable": "there is no usable secondary result",
    "fails_secondary_limit": "it misses the secondary limit",
    "zero_cap": "its spend cap is $0",
    "fails_worst_case": "its worst-case secondary rate misses the limit",
    "below_minimum_outcomes": "it has too few confirmed outcomes",
    "fails_zero_check": "it does not pass the separate zero-count check",
    "creative_not_approved": "its creative does not meet the placement rule",
    "no_worthwhile_booking": "its fixed booking is not worth its price or does not fit the limits",
}


def _number(value):
    """Two decimals at most, and whole numbers without a trailing .0."""
    if value is None:
        return None
    value = round(value, 2)
    return int(value) if value == int(value) else value


def _words(name):
    return name.replace("_", " ")


def _rate(p):
    return 100 * p["numerator"] / p["denominator"] if p["denominator"] else None


def _rate_text(p):
    if p["worst_case"]:
        case = p["worst_case"]
        return f"at worst {100 * case['worst'] / case['total']:.2f}%"
    return f"{_rate(p):.2f}%"


def _eligible(plan):
    return [p for p in plan["placements"] if p["eligible"]]


def _extra_metrics(p):
    """Forecast and worst-case fields, only for the requests that call for them."""
    extra = {}
    if p["worst_case"]:
        extra["secondary_range"] = {f"{k}_case": _number(100 * p["worst_case"][k] / p["worst_case"]["total"])
                                    for k in ("best", "worst")}
    if p["forecast"]:
        extra["forecast"] = p["forecast"] | {"status": "projected"}
    return extra


def decision_metrics(request, plan):
    return [{
        "ad_variant_id": p["ad_id"],
        "scope": {"scope_id": p["scope_id"]},
        "spend_usd": _number(p["spend"]),
        "qualifying_outcomes": p["outcomes"],
        "primary": {"name": request["objective"], "value": _number(p["primary"]),
                    "unit": UNITS[request["objective"]], "status": p["primary_status"]},
        "secondary": {"name": request["secondary_metric"], "value": _number(_rate(p)),
                      "unit": "percent", "status": p["secondary_status"],
                      "operator": request["secondary_operator"],
                      "limit": _number(float(request["secondary_limit_pct"])),
                      "meets_limit": p["meets_limit"]},
        **_extra_metrics(p),
    } for p in _eligible(plan)]


def evidence_refs(request, plan, found=(), judged=()):
    """Every record behind the metrics and caps, once each."""
    regions = {s["scope_id"]: s["region"] for s in tools.get_scopes(request)}
    refs = {request["case_id"]: f"Budget ${_number(float(request['budget_usd']))}. Goal: {_words(request['objective'])}. "
                                f"Limit: {_words(request['secondary_metric'])} {request['secondary_operator']} "
                                f"{request['secondary_limit_pct']}%. Evidence cutoff {request['as_of']}."}

    def settles(report):
        return f" Expected {report['settles_on']}." if report["settles_on"] else ""

    for p in _eligible(plan):
        ad, region = p["ad_id"], regions[p["scope_id"]]
        cap = "No spend cap." if p["scope_cap"] is None else f"Spend cap ${_number(p['scope_cap'])}."
        refs[p["scope_id"]] = f"Eligible placement in {region}. {cap}"
        if p["limit"]:
            refs[p["limit"]["limit_id"]] = (f"{ad} in {region} is capped at ${_number(p['ad_cap'])} "
                                            f"from {p['limit']['effective_on']}.")
        for d in p["deliveries"]:
            refs[d["delivery_id"]] = (f"{ad} ran in {region} on {d['delivery_date']}. ${_number(d['spend_usd'])} spent, "
                                      f"{d['impressions']:,} impressions, {d['clicks']:,} clicks.")
        for r in p["outcome_reports"]:
            refs[r["report_id"]] = (f"{ad} in {region}: {_words(r['event'])} is pending.{settles(r)}" if r["count"] is None
                                    else f"{ad} in {region}: {r['count']} {_words(r['event'])}.")
        for r in p["secondary_reports"]:
            refs[r["report_id"]] = (f"{ad} in {region}: {_words(r['metric'])} is pending.{settles(r)}"
                                    if r["numerator"] is None else
                                    f"{ad} in {region}: {_words(r['metric'])} was {r['numerator']} of {r['denominator']}.")
    for rule in found:
        if rule["source_id"] != request["case_id"] and rule["source_id"] in refs and rule["quote"] not in refs[rule["source_id"]]:
            refs[rule["source_id"]] += f" Note: {rule['quote']}"
    for j in judged:
        verdict = "Meets" if j["meets_requirement"] else "Does not meet"
        refs[j["ad_id"]] = f"{verdict} the creative requirement in {j['source_id']}. {' '.join(j['evidence'].split())}"
    return [{"source_id": source, "detail": detail} for source, detail in refs.items()]


def template_rationale(request, plan):
    """Plain summary used until the advice writer replaces it."""
    regions = {s["scope_id"]: s["region"] for s in tools.get_scopes(request)}
    by_key = {(p["ad_id"], p["scope_id"]): p for p in plan["placements"]}
    parts = []
    for a in plan["allocations"]:
        p = by_key[a["ad_id"], a["scope_id"]]
        value = f"${p['primary']:.2f}" if UNITS[request["objective"]] == "USD" else p["primary"]
        parts.append(f"Fund {a['ad_id']} in {regions[a['scope_id']]} with ${_number(a['usd'])}. "
                     f"Its {_words(request['objective'])} is {value} and its {_words(request['secondary_metric'])} "
                     f"is {_rate_text(p)} against a limit of {request['secondary_operator']} "
                     f"{request['secondary_limit_pct']}%.")
        if p["forecast"]:
            parts[-1] += f" This {p['forecast']['booking']} booking projects {p['forecast']['outcomes']} outcomes."
    if not plan["allocations"]:
        why = "; ".join(f"{p['ad_id']} in {regions[p['scope_id']]}: {REASONS[p['blocked_by']]}" for p in _eligible(plan))
        parts.append(f"Fund nothing yet. {why}.")
    elif plan["unallocated"]:
        reason = ("fixed bookings cannot be split" if plan["bookings"] else
                  "no other eligible ad can take it within its cap and the secondary limit")
        parts.append(f"Keep ${_number(plan['unallocated'])} unallocated because {reason}.")
    return " ".join(parts)


def build_row(request, plan, found=(), judged=()):
    """One output.csv row. Creative advice and comparisons stay empty until the advice writer fills them."""
    def cell(items):
        return json.dumps(items, ensure_ascii=False, separators=(",", ":"))

    return {
        "case_id": request["case_id"],
        "allocations_json": cell([{"ad_variant_id": a["ad_id"], "scope": {"scope_id": a["scope_id"]},
                                   "allocation_usd": _number(a["usd"])} for a in plan["allocations"]]),
        "unallocated_budget_usd": _number(plan["unallocated"]),
        "decision_metrics_json": cell(decision_metrics(request, plan)),
        "creative_recommendations_json": cell([]),
        "comparisons_json": cell([]),
        "evidence_refs_json": cell(evidence_refs(request, plan, found, judged)),
        "rationale": template_rationale(request, plan),
    }


def row_errors(request, plan, row):
    """Reasons this row must not be written. An empty list means it passed."""
    if list(row) != COLUMNS:
        return [f"columns are {list(row)}"]
    errors = []
    if row["case_id"] != request["case_id"]:
        errors.append(f"case_id is {row['case_id']}")
    if not row["rationale"].strip():
        errors.append("rationale is empty")

    cells = {}
    for column in (c for c in COLUMNS if c.endswith("_json")):
        try:
            cells[column] = json.loads(row[column])
        except ValueError:
            return errors + [f"{column} is not valid JSON"]
        if not isinstance(cells[column], list) or not all(isinstance(item, dict) for item in cells[column]):
            return errors + [f"{column} is not an array of objects"]
    if any("\n" in str(value) or "\r" in str(value) for value in row.values()):
        errors.append("a cell contains a line break")

    try:
        got = [(a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in cells["allocations_json"]]
        if sorted(got) != sorted((a["ad_id"], a["scope_id"], a["usd"]) for a in plan["allocations"]):
            errors.append("allocations differ from the solver")
        total = sum(usd for _, _, usd in got) + float(row["unallocated_budget_usd"])
        if abs(total - float(request["budget_usd"])) > 0.005:
            errors.append(f"allocations plus unallocated come to {total:.2f}, not {request['budget_usd']}")

        for m in cells["decision_metrics_json"]:
            for part in ("primary", "secondary"):
                status, value = m[part]["status"], m[part]["value"]
                if status not in (STATUSES_WITHOUT_VALUE if value is None else STATUSES_WITH_VALUE):
                    errors.append(f"{m['ad_variant_id']} {part} has value {value} with status {status}")

        known = tools.source_ids(request)
        for ref in cells["evidence_refs_json"]:
            if ref["source_id"] not in known:
                errors.append(f"unknown source {ref['source_id']}")
            if not ref["detail"].strip():
                errors.append(f"source {ref['source_id']} has no detail")
    except (KeyError, TypeError, ValueError) as e:
        errors.append(f"a required field is missing or has the wrong type: {e!r}")
    return errors


def trace(request, found, read, judged, usages, plan, row, errors):
    """What was retrieved and decided for one request, without repeating the raw records."""
    raw = {"limit", "deliveries", "outcome_reports", "secondary_reports"}
    return {
        "request": request,
        "retrieved": {
            "brief": request["campaign_id"],
            "scopes": [s["scope_id"] for s in tools.get_scopes(request)],
            "deliveries": [d["delivery_id"] for p in plan["placements"] for d in p["deliveries"]],
            "reports": [r["report_id"] for p in plan["placements"] for r in p["outcome_reports"] + p["secondary_reports"]],
            "limits": [r["limit_id"] for r in tools.get_limits(request)],
        },
        "route": rules.route(found),
        "rules": found,
        "rules_read_by_model": read,
        "creative_judgements": judged,
        "model_calls": usages,
        "bookings": plan["bookings"],
        "tests": plan["tests"],
        "recommend_test": plan["recommend_test"],
        "creative_unjudged": plan["creative_unjudged"],
        "placements": [{k: v for k, v in p.items() if k not in raw} for p in plan["placements"]],
        "allocations": plan["allocations"],
        "unallocated": plan["unallocated"],
        "rationale": row["rationale"],
        "row_errors": errors,
    }


def second_reading(request, found):
    """The model's own list of rules. It only raises a flag; the rules in `found` decide."""
    try:
        read, usages = model.read_rules(request)
    except model.ModelError as e:
        log.warning("second_reading_failed case_id=%s reason=%s", request["case_id"], e)
        return None, []
    extra = sorted({r["kind"] for r in read} - {r["kind"] for r in found})
    if extra:
        log.warning("route_disagreement case_id=%s model_only=%s", request["case_id"], ",".join(extra))
    return read, usages


def plan_case(request):
    """Plan one request and save its trace. Returns its row, or None if it failed."""
    case_id = request["case_id"]
    try:
        found = rules.parse(request)
        read, usages = second_reading(request, found)
        judged, approved = [], None
        if rules.route(found) == "C":
            # No fallback: money must not go to an ad whose creative nobody has judged.
            judged, more = model.judge_creatives(request, found)
            usages = usages + more
            approved = [j["ad_id"] for j in judged if j["meets_requirement"]]
        plan = solver.solve(request, found, approved)
        row = build_row(request, plan, found, judged)
        errors = row_errors(request, plan, row)
        (TRACES / f"{case_id}.json").write_text(
            json.dumps(trace(request, found, read, judged, usages, plan, row, errors), ensure_ascii=False, indent=1)
            + "\n", encoding="utf-8", newline="\n")
    except Exception:
        log.exception("case_failed case_id=%s", case_id)
        return None
    if errors:
        log.error("row_invalid case_id=%s errors=%s", case_id, errors)
        return None
    return row


def run(requests):
    """Returns the rows that passed, in request order, and how many failed."""
    TRACES.mkdir(exist_ok=True)
    with ThreadPoolExecutor(8) as pool:
        rows = [row for row in pool.map(plan_case, requests) if row]
    failed = len(requests) - len(rows)
    log.info("run_done rows=%d failed=%d", len(rows), failed)
    return rows, failed


def write_output(rows):
    # Write beside the target and swap, so a crash never leaves a half-written output.csv.
    partial = OUTPUT.with_suffix(".csv.tmp")
    with open(partial, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(partial, OUTPUT)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", help="plan one request and print its row")
    parser.add_argument("--limit", type=int, help="plan the first N requests and print their rows")
    args = parser.parse_args(argv)

    requests = tools.load_requests()
    if args.case:
        requests = [r for r in requests if r["case_id"] == args.case]
        if not requests:
            parser.error(f"no scored request called {args.case}")
    if args.limit is not None:
        requests = requests[:args.limit]

    rows, failed = run(requests)
    if args.case or args.limit is not None:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False, indent=1))
    elif failed:
        log.error("output_not_written failed=%d", failed)
    else:
        write_output(rows)
        log.info("output_written path=%s rows=%d", OUTPUT.name, len(rows))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx2").setLevel(logging.WARNING)
    sys.exit(main())
