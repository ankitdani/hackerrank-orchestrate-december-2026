"""Deterministic budget allocation. No model is involved in any number produced here."""
from collections import defaultdict
from fractions import Fraction

import tools


def _latest(reports, column, name):
    """Newest report for one event or metric. Operational dashboards never count as qualifying results."""
    rows = [r for r in reports if r[column] == name
            and not (r.get("measurement_definition") or "").startswith("Operational")]
    return rows[-1] if rows else None


def _status(reports, column):
    """One result is usable only when every pooled delivery has reported it. Null means pending, not zero."""
    if None in reports:
        return "unavailable"
    return "pending" if any(r[column] is None for r in reports) else "confirmed"


def meets_limit(numerator, denominator, operator, limit_pct):
    # Whole counts, not rounded percentages: some cases sit exactly on the limit.
    rate, limit = Fraction(numerator * 100, denominator), Fraction(limit_pct)
    return rate <= limit if operator == "<=" else rate >= limit


def _primary(objective, spend, outcomes, value_per_outcome):
    """The client's primary metric and a sort key where lower is better."""
    if objective == "cost_per_outcome":
        return spend / outcomes, spend / outcomes
    if objective == "net_value":
        net = outcomes * value_per_outcome - spend
        return net, -net / spend
    if objective == "max_confirmed_outcomes":
        return outcomes, -outcomes
    raise ValueError(f"unknown objective {objective}")


def measure(request):
    """One record per ad and scope, pooling its deliveries, with metrics, caps and any reason it cannot run."""
    scopes = {s["scope_id"]: s for s in tools.get_scopes(request)}
    limits = {(r["ad_id"], r["scope_id"]): r for r in tools.get_limits(request)}  # the last one in force wins
    # Some net_value requests give the value only in prose. Ranking them as if it were $0 is meaningless.
    value_missing = request["objective"] == "net_value" and not request["outcome_value_usd"]
    value = float(request["outcome_value_usd"] or 0) - float(request["incentive_cost_usd"] or 0)
    groups = defaultdict(list)
    for d in tools.get_performance(request):
        groups[d["ad_id"], d["scope_id"]].append(d)

    placements = []
    for (ad_id, scope_id), deliveries in groups.items():
        outcome = [_latest(d["outcomes"], "event", request["success_event"]) for d in deliveries]
        secondary = [_latest(d["secondary"], "metric", request["secondary_metric"]) for d in deliveries]
        limit = limits.get((ad_id, scope_id))
        p = {
            "ad_id": ad_id, "scope_id": scope_id,
            "eligible": bool(scopes[scope_id]["eligible"]),
            "scope_cap": scopes[scope_id]["max_spend_usd"],
            "ad_cap": None if limit is None else 0 if limit["remaining_capacity"] == 0 else limit["max_spend_usd"],
            "limit_id": limit and limit["limit_id"],
            "spend": sum(d["spend_usd"] for d in deliveries),
            "impressions": sum(d["impressions"] for d in deliveries),
            "clicks": sum(d["clicks"] for d in deliveries),
            "delivery_ids": [d["delivery_id"] for d in deliveries],
            "report_ids": [r["report_id"] for r in outcome + secondary if r],
            "primary_status": _status(outcome, "count"),
            "secondary_status": _status(secondary, "numerator"),
            "outcomes": None, "primary": None, "rank": None,
            "numerator": None, "denominator": None, "meets_limit": None,
        }
        if p["primary_status"] == "confirmed":
            p["outcomes"] = sum(r["count"] for r in outcome)
            if value_missing:
                p["primary_status"] = "unavailable"
            elif p["outcomes"]:
                p["primary"], p["rank"] = _primary(request["objective"], p["spend"], p["outcomes"], value)
            elif request["objective"] == "cost_per_outcome":
                p["primary_status"] = "unavailable"
        if p["secondary_status"] == "confirmed":
            p["numerator"] = sum(r["numerator"] for r in secondary)
            p["denominator"] = sum(r["denominator"] for r in secondary)
            if p["denominator"]:
                p["meets_limit"] = meets_limit(p["numerator"], p["denominator"],
                                               request["secondary_operator"], request["secondary_limit_pct"])
            else:
                p["secondary_status"] = "unavailable"
        p["blocked_by"] = _blocked_by(p)
        placements.append(p)
    return placements


def _blocked_by(p):
    if not p["eligible"]:
        return "ineligible_placement"
    if p["outcomes"] == 0:
        return "no_outcomes"
    if p["primary_status"] != "confirmed":
        return f"outcome_{p['primary_status']}"
    if p["secondary_status"] != "confirmed":
        return f"secondary_{p['secondary_status']}"
    if not p["meets_limit"]:
        return "fails_secondary_limit"
    if p["ad_cap"] == 0 or p["scope_cap"] == 0:
        return "zero_cap"
    return None


def solve(request):
    """Fund the best passing placements in order, up to each ad and scope cap."""
    placements = measure(request)
    left = float(request["budget_usd"])
    used = defaultdict(float)
    allocations = []
    for p in sorted((p for p in placements if not p["blocked_by"]),
                    key=lambda p: (p["rank"], p["ad_id"], p["scope_id"])):
        room = [left]
        if p["ad_cap"] is not None:
            room.append(p["ad_cap"])
        if p["scope_cap"] is not None:
            room.append(p["scope_cap"] - used[p["scope_id"]])
        amount = round(min(room), 2)
        if amount <= 0:
            p["blocked_by"] = "budget_or_placement_full"
            continue
        allocations.append({"ad_id": p["ad_id"], "scope_id": p["scope_id"], "usd": amount})
        used[p["scope_id"]] += amount
        left = round(left - amount, 2)
    return {"allocations": allocations, "unallocated": left, "placements": placements}
