"""Turns solved plans into output.csv rows."""
import json

import tools

UNITS = {"cost_per_outcome": "USD", "net_value": "USD", "max_confirmed_outcomes": "count"}
REASONS = {
    "no_outcomes": "no qualifying outcomes",
    "outcome_pending": "the qualifying outcome is still pending",
    "outcome_unavailable": "the primary metric cannot be calculated",
    "secondary_pending": "the secondary metric is still pending",
    "secondary_unavailable": "there is no usable secondary result",
    "fails_secondary_limit": "it misses the secondary limit",
    "zero_cap": "its spend cap is $0",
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


def _eligible(plan):
    return [p for p in plan["placements"] if p["eligible"]]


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
    } for p in _eligible(plan)]


def evidence_refs(request, plan):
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
                     f"is {_rate(p):.2f}% against a limit of {request['secondary_operator']} "
                     f"{request['secondary_limit_pct']}%.")
    if not plan["allocations"]:
        why = "; ".join(f"{p['ad_id']} in {regions[p['scope_id']]}: {REASONS[p['blocked_by']]}" for p in _eligible(plan))
        parts.append(f"Fund nothing yet. {why}.")
    elif plan["unallocated"]:
        parts.append(f"Keep ${_number(plan['unallocated'])} unallocated because no other eligible ad "
                     "can take it within its cap and the secondary limit.")
    return " ".join(parts)


def build_row(request, plan):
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
        "evidence_refs_json": cell(evidence_refs(request, plan)),
        "rationale": template_rationale(request, plan),
    }
