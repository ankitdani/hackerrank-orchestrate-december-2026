"""Deterministic budget allocation. No model is involved in any number produced here."""
import itertools
from collections import defaultdict
from datetime import date, timedelta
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


def measure(request, rules=(), approved_ads=None):
    """One record per ad and scope, pooling its deliveries, with metrics, caps and any reason it cannot run."""
    scopes = {s["scope_id"]: s for s in tools.get_scopes(request)}
    limits = {(r["ad_id"], r["scope_id"]): r for r in tools.get_limits(request)}  # the last one in force wins
    incentive = float(request["incentive_cost_usd"] or 0)
    values = {r["ad_id"]: r["usd_per_outcome"] - (incentive if r["before_incentive"] else 0)
              for r in _of(rules, "contribution")}
    # None when no value is stated. Ranking net value as if it were $0 is meaningless.
    shared_value = float(request["outcome_value_usd"]) - incentive if request["outcome_value_usd"] else None
    groups = defaultdict(list)
    for d in tools.get_performance(request):
        groups[d["ad_id"], d["scope_id"]].append(d)

    placements = []
    for (ad_id, scope_id), deliveries in groups.items():
        outcome = [_latest(d["outcomes"], "event", request["success_event"]) for d in deliveries]
        secondary = [_latest(d["secondary"], "metric", request["secondary_metric"]) for d in deliveries]
        limit = limits.get((ad_id, scope_id))
        value = values.get(ad_id, shared_value)
        value_missing = request["objective"] == "net_value" and value is None
        p = {
            "ad_id": ad_id, "scope_id": scope_id,
            "eligible": bool(scopes[scope_id]["eligible"]),
            "scope_cap": scopes[scope_id]["max_spend_usd"],
            "ad_cap": None if limit is None else 0 if limit["remaining_capacity"] == 0 else limit["max_spend_usd"],
            "limit": limit,
            "deliveries": deliveries,
            "outcome_reports": [r for r in outcome if r],
            "secondary_reports": [r for r in secondary if r],
            "spend": sum(d["spend_usd"] for d in deliveries),
            "impressions": sum(d["impressions"] for d in deliveries),
            "clicks": sum(d["clicks"] for d in deliveries),
            "primary_status": _status(outcome, "count"),
            "secondary_status": _status(secondary, "numerator"),
            "value_per_outcome": value, "outcomes": None, "primary": None, "rank": None,
            "numerator": None, "denominator": None, "meets_limit": None, "worst_case": None, "forecast": None,
        }
        if p["primary_status"] == "confirmed":
            p["outcomes"] = sum(r["count"] for r in outcome)
            if value_missing or (request["objective"] == "cost_per_outcome" and p["outcomes"] == 0):
                p["primary_status"] = "unavailable"
            else:
                p["primary"], p["rank"] = _primary(request["objective"], p["spend"], p["outcomes"], value)
        if p["secondary_status"] == "confirmed":
            p["numerator"] = sum(r["numerator"] for r in secondary)
            p["denominator"] = sum(r["denominator"] for r in secondary)
            if p["denominator"]:
                p["meets_limit"] = meets_limit(p["numerator"], p["denominator"],
                                               request["secondary_operator"], request["secondary_limit_pct"])
            else:
                p["secondary_status"] = "unavailable"
        for r in _of(rules, "bounded_secondary"):
            if p["secondary_status"] == "pending" and secondary[-1]["denominator"] == r["total"]:
                p["worst_case"] = {"best": r["counted"], "worst": r["counted"] + r["unresolved"], "total": r["total"]}
                best, worst = (meets_limit(p["worst_case"][k], r["total"], request["secondary_operator"],
                                           request["secondary_limit_pct"]) for k in ("best", "worst"))
                p["meets_limit"] = best if best == worst else None
        p["blocked_by"] = _blocked_by(p, request, rules, approved_ads)
        placements.append(p)
    return placements


def _blocked_by(p, request, rules, approved_ads):
    """The first reason this placement cannot be funded, or None."""
    if not p["eligible"]:
        return "ineligible_placement"
    if p["outcomes"] == 0:
        return "no_outcomes"
    if p["primary_status"] != "confirmed":
        return f"outcome_{p['primary_status']}"
    if p["worst_case"]:
        if not p["meets_limit"]:
            return "fails_worst_case"
    elif p["secondary_status"] != "confirmed":
        return f"secondary_{p['secondary_status']}"
    elif not p["meets_limit"]:
        return "fails_secondary_limit"
    if p["ad_cap"] == 0 or p["scope_cap"] == 0:
        return "zero_cap"
    if any(p["outcomes"] < r["minimum"] for r in _of(rules, "min_outcomes")):
        return "below_minimum_outcomes"
    for r in _of(rules, "zero_check"):
        audits = [_latest(d["secondary"], "metric", r["metric"]) for d in p["deliveries"]]
        if any(a is None or a["numerator"] != 0 for a in audits):
            return "fails_zero_check"
    if approved_ads is not None and p["ad_id"] not in approved_ads:
        return "creative_not_approved"
    return None


def _of(rules, kind):
    return [r for r in rules if r["kind"] == kind]


def _fill(request, placements, rules):
    """Fund the best passing placements in order, up to the ad, scope and shared caps."""
    left = float(request["budget_usd"])
    used = defaultdict(float)
    shared = [{"ads": r["ad_ids"], "left": r["cap_usd"]} for r in _of(rules, "shared_cap")]
    allocations = []
    for p in sorted((p for p in placements if not p["blocked_by"]),
                    key=lambda p: (p["rank"], p["ad_id"], p["scope_id"])):
        groups = [g for g in shared if p["ad_id"] in g["ads"]]
        room = [left] + [g["left"] for g in groups]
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
        for g in groups:
            g["left"] -= amount
    return allocations


def _bookings(request, placements, rules):
    """The fixed bookings on offer, each with its projected outcomes and what it is worth to the client."""
    by_key = {(p["ad_id"], p["scope_id"]): p for p in placements}
    regions = {(s["region"], s["scope_id"]) for s in tools.get_scopes(request) if s["eligible"]}
    bookings = []
    for r in _of(rules, "block"):
        p = by_key[r["ad_id"], r["scope_id"]]
        outcomes = int(Fraction(str(r["price_usd"])) * (p["outcomes"] or 0) / Fraction(str(round(p["spend"], 2))))
        worth = outcomes
        if request["objective"] == "net_value":
            worth = round(outcomes * p["value_per_outcome"] - r["price_usd"], 2)
        bookings.append({"name": f"{r['ad_id']} block", "overlaps": None, "worth": worth, "legs": [
            {"ad_id": r["ad_id"], "scope_id": r["scope_id"], "usd": r["price_usd"], "outcomes": outcomes}]})
    for r in _of(rules, "option"):
        legs = [leg | {"scope_id": next(scope for region, scope in regions if region == leg["region"])}
                for leg in r["legs"]]
        bookings.append({"name": r["name"], "overlaps": r["overlaps"], "worth": sum(leg["outcomes"] for leg in legs),
                         "legs": legs})
    return bookings


def _bookings_fit(request, chosen, by_key, rules):
    """Whether these bookings can be bought together."""
    # Blocks are mutually exclusive. Options exclude only those they overlap.
    if len(chosen) > 1 and any(b["overlaps"] is None for b in chosen):
        return False
    names = {b["name"] for b in chosen}
    if any(names & set(b["overlaps"] or []) for b in chosen):
        return False
    legs = [leg for b in chosen for leg in b["legs"]]
    if sum(leg["usd"] for leg in legs) > float(request["budget_usd"]):
        return False
    per_ad, per_scope = defaultdict(float), defaultdict(float)
    for leg in legs:
        p = by_key[leg["ad_id"], leg["scope_id"]]
        if p["blocked_by"]:
            return False
        per_ad[leg["ad_id"], leg["scope_id"]] += leg["usd"]
        per_scope[leg["scope_id"]] += leg["usd"]
        if p["ad_cap"] is not None and per_ad[leg["ad_id"], leg["scope_id"]] > p["ad_cap"]:
            return False
        if p["scope_cap"] is not None and per_scope[leg["scope_id"]] > p["scope_cap"]:
            return False

    projected = [leg for leg in legs if "secondary_base" in leg]
    if projected:  # projected counts must meet the limit together, and in each market when a rule says so
        def passes(group, limit):
            return meets_limit(sum(leg["secondary_count"] for leg in group), sum(leg["secondary_base"] for leg in group),
                               request["secondary_operator"], limit)
        if not passes(projected, request["secondary_limit_pct"]):
            return False
        for r in _of(rules, "per_market_limit"):
            for scope_id in {leg["scope_id"] for leg in projected}:
                if not passes([leg for leg in projected if leg["scope_id"] == scope_id], str(r["limit_pct"])):
                    return False
    return True


def _best_bookings(request, placements, bookings, rules):
    """Try every combination. Keep the most valuable one that fits, then the cheapest, then the first by name."""
    by_key = {(p["ad_id"], p["scope_id"]): p for p in placements}
    best, best_key = [], None
    for size in range(1, len(bookings) + 1):
        for chosen in itertools.combinations(bookings, size):
            worth = sum(b["worth"] for b in chosen)
            key = (-worth, sum(leg["usd"] for b in chosen for leg in b["legs"]), [b["name"] for b in chosen])
            if worth > 0 and _bookings_fit(request, chosen, by_key, rules) and (best_key is None or key < best_key):
                best, best_key = chosen, key
    allocations = []
    for booking in bookings:
        booking["chosen"] = booking in best
        for leg in booking["legs"]:
            p = by_key[leg["ad_id"], leg["scope_id"]]
            if booking["chosen"]:
                allocations.append({"ad_id": leg["ad_id"], "scope_id": leg["scope_id"], "usd": leg["usd"]})
                p["forecast"] = {"booking": booking["name"]} | {k: v for k, v in leg.items()
                                                                if k in ("outcomes", "secondary_count", "secondary_base")}
                if request["objective"] == "net_value":
                    p["forecast"]["net_value"] = booking["worth"]
    funded = {(a["ad_id"], a["scope_id"]) for a in allocations}
    for p in placements:
        if not p["blocked_by"] and (p["ad_id"], p["scope_id"]) not in funded:
            p["blocked_by"] = "better_booking_available" if funded else "no_worthwhile_booking"
    return allocations


def price_tests(request, rules, unallocated):
    """Whether each priced test fits the money left after the rollout and the stated result date."""
    deadline = next((r["date"] for r in _of(rules, "result_deadline")), None)
    tests = [{"name": "test", "estimated_cost_usd": 2 * r["media_per_arm_usd"] + r["setup_fee_usd"]}
             for r in _of(rules, "test_price")]
    for r in _of(rules, "test_slot"):
        days = -(-r["people_per_arm"] // r["per_day"])  # part of a delivery day counts as a full day
        settles = date.fromisoformat(r["start"]) + timedelta(days=days + r["review_days"])
        tests.append({"name": r["name"], "estimated_cost_usd": r["total_cost_usd"], "people_per_arm": r["people_per_arm"],
                      "available_per_arm": r["available_per_arm"],
                      "enough_people": r["available_per_arm"] >= r["people_per_arm"], "starts_on": r["start"],
                      "settles_on": settles.isoformat()})
        if deadline:
            tests[-1]["fits_deadline"] = settles.isoformat() <= deadline
    for t in tests:
        t["available_for_test_usd"] = unallocated
        t["fits_budget"] = t["estimated_cost_usd"] <= unallocated
        t["feasible"] = t["fits_budget"] and t.get("fits_deadline", True) and t.get("enough_people", True)
    return tests


def solve(request, rules=(), approved_ads=None):
    """The budget plan. `approved_ads` lists the ads whose creative meets the placement rule, once someone has judged it."""
    placements = measure(request, rules, approved_ads)
    bookings = _bookings(request, placements, rules)
    if bookings:
        allocations = _best_bookings(request, placements, bookings, rules)
    else:
        allocations = _fill(request, placements, rules)
    unallocated = round(float(request["budget_usd"]) - sum(a["usd"] for a in allocations), 2)
    # A conditional test needs a settled zero. A pending count is not a zero.
    zero = {p["ad_id"]: p["outcomes"] == 0 for p in placements if p["eligible"]}
    return {
        "allocations": allocations, "unallocated": unallocated, "placements": placements, "bookings": bookings,
        "tests": price_tests(request, rules, unallocated),
        "recommend_test": {r["ad_id"]: zero.get(r["ad_id"], False) for r in _of(rules, "test_only_if_zero")},
        "creative_unjudged": approved_ads is None and bool(_of(rules, "creative_requirement")),
    }
