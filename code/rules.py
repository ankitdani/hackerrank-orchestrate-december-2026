"""Turns rules written in questions and limit notes into typed records the solver can apply.

Every rule is a dict with `kind`, `source_id` and the exact `quote` it came from, plus the fields for its kind:
  min_outcomes          minimum
  shared_cap            ad_ids, cap_usd
  contribution          ad_id, usd_per_outcome, before_incentive
  block                 ad_id, scope_id, price_usd            one whole booking, at most one per request
  option                name, legs, overlaps                  a fixed booking with its own projected counts
  per_market_limit      limit_pct
  bounded_secondary     counted, unresolved, total
  zero_check            metric
  test_price            media_per_arm_usd, setup_fee_usd
  test_slot             name, total_cost_usd, people_per_arm, available_per_arm, per_day, review_days, start
  result_deadline       date
  test_only_if_zero     ad_id
  creative_requirement  ad_ids                                the quote is the requirement; a model must judge it
"""
import re
from datetime import datetime

import tools

_NUMBER_WORDS = {"no": 0, "zero": 0, "one": 1, "two": 2, "three": 3}
_MONEY = r"\$(\d+(?:\.\d+)?)"
# Notes that only explain the numeric cap already stored in max_spend_usd or remaining_capacity.
_CAP_ONLY_NOTES = [
    r"Placement approval for this variant and segment\.",
    r"Current signed spend clearance for this placement\.",
    r"Current approved ceiling for this delivery line\.",
    r"Approved local backup capacity\.",
    r"Signed placement clearance for the current rollout\.",
    r"Updated operations approval for .+\. Availability is local and cannot be transferred\.",
    r"(Earlier p|P)rovisional .+",
]


def notes_in_force(request):
    """The limit that applies to each ad and scope. Later notes replace earlier ones."""
    return list({(r["ad_id"], r["scope_id"]): r for r in tools.get_limits(request)}.values())


def sources(request):
    """The texts a rule may quote."""
    return {request["case_id"]: request["question"]} | {r["limit_id"]: r["reason"] for r in notes_in_force(request)}


def _date(text, request):
    """'January 31' in the year of the request, as an ISO date."""
    return datetime.strptime(f"{text} {request['as_of'][:4]}", "%B %d %Y").date().isoformat()


def _number(text):
    value = _NUMBER_WORDS.get(text.lower())
    return value if value is not None else float(text) if "." in text else int(text)


def _question_rules(request):
    text, source = request["question"], request["case_id"]

    def rule(kind, match, **fields):
        return {"kind": kind, "source_id": source, "quote": match[0], **fields}

    if m := re.search(r"Require at least (\d+) confirmed outcomes before funding an unproven option\.", text):
        yield rule("min_outcomes", m, minimum=int(m[1]))

    if m := re.search(r"The shared cap covers (ad_\d+) and (ad_\d+) together\."
                      rf"(?: The shared cap published and effective on [\d-]+ (?:was|is) {_MONEY}\.)+", text):
        caps = re.findall(rf"effective on ([\d-]+) (?:was|is) {_MONEY}", m[0])
        in_force = max(c for c in caps if c[0] <= request["as_of"])
        yield rule("shared_cap", m, ad_ids=[m[1], m[2]], cap_usd=_number(in_force[1]))

    if m := re.search(rf"The signed contribution terms published and effective on ([\d-]+) are {_MONEY} per qualifying "
                      rf"unit for (ad_\d+) and {_MONEY} for (ad_\d+)\.", text):
        if m[1] <= request["as_of"]:
            for usd, ad_id in ((m[2], m[3]), (m[4], m[5])):
                yield rule("contribution", m, ad_id=ad_id, usd_per_outcome=_number(usd), before_incentive=False)

    yield from _option_rules(request)

    if m := re.search(r"There is also a (\d+)% \w+ cap in every funded market\.", text):
        yield rule("per_market_limit", m, limit_pct=int(m[1]))

    if m := re.search(r"It covers a fixed (\d+)-checkout cohort: \d+ have been adjudicated and (\w+) are unresolved\."
                      r".+?records (\d+) misroutes among the \d+ adjudicated checkouts\.", text):
        yield rule("bounded_secondary", m, counted=int(m[3]), unresolved=_number(m[2]), total=int(m[1]))

    if m := re.search(r"Require zero live-mode misroutes in the separate live-mode routing review\.", text):
        yield rule("zero_check", m, metric="live_mode_misrouting_rate")

    if m := re.search(rf"A useful comparison requires at least {_MONEY} of media per arm"
                      rf"(?: plus a one-time {_MONEY} setup fee)?\.", text):
        yield rule("test_price", m, media_per_arm_usd=_number(m[1]), setup_fee_usd=_number(m[2] or "0"))

    if m := re.search(r"(?:by|on|[Tt]he) (?:the )?((?:January|February|December) \d+)\b", text):
        yield rule("result_deadline", m, date=_date(m[1], request))

    if m := re.search(r"Recommend a follow-up creative test for (ad_\d+) only if the current cohort has a settled count "
                      r"of zero\.", text):
        yield rule("test_only_if_zero", m, ad_id=m[1])

    case_ads = sorted({d["ad_id"] for d in tools.get_performance(request)})
    if m := (re.search(r"Placement approval requires the shipped creative to use .+?\.(?= [A-Z]|$)", text)
             or re.search(r"A rollout ad can use confirmed .+?(?=What can go live)", text)):
        yield rule("creative_requirement", m, ad_ids=case_ads)


def _option_rules(request):
    """The Starbucks plan: two standalone buys and a bundle, each with its own projected counts."""
    text = request["question"]
    single = (rf"(\w+) (video|text): spend {_MONEY} on (ad_\d+) in \w+ for (\d+) qualifying orders from (\d+) installs "
              r"with (\d+) expected uninstalls?\.")
    bundle = (rf"Two-market bundle: spend {_MONEY} on (\w+) (ad_\d+) for (\d+) qualifying orders and {_MONEY} on (\w+) "
              r"(ad_\d+) for (\d+)\. The bundle projects (\d+) uninstalls? from (\d+) \w+ installs and (\d+) from (\d+) "
              r"\w+ installs\.")

    def leg(ad_id, region, usd, outcomes, count, base):
        return {"ad_id": ad_id, "region": region, "usd": _number(usd), "outcomes": int(outcomes),
                "secondary_count": int(count), "secondary_base": int(base)}

    names = []
    for m in re.finditer(single, text):
        names.append(f"{m[1]} {m[2]}")
        yield {"kind": "option", "source_id": request["case_id"], "quote": m[0], "name": names[-1], "overlaps": [],
               "legs": [leg(m[4], m[1], m[3], m[5], m[7], m[6])]}
    if m := re.search(bundle, text):
        yield {"kind": "option", "source_id": request["case_id"], "quote": m[0], "name": "Two-market bundle",
               "overlaps": names, "legs": [leg(m[3], m[2], m[1], m[4], m[9], m[10]),
                                           leg(m[7], m[6], m[5], m[8], m[11], m[12])]}


def _note_rules(request, note):
    text, ad_id = note["reason"], note["ad_id"]

    def rule(kind, quote, **fields):
        return {"kind": kind, "source_id": note["limit_id"], "quote": quote, **fields}

    if m := re.match(rf"Signed indivisible booking for the next flight: {_MONEY} total, one market and ad\.", text):
        return [rule("block", m[0], ad_id=ad_id, scope_id=note["scope_id"], price_usd=_number(m[1]))]

    if m := re.match(rf"Signed account finance terms for this full {_MONEY} booking\. Contribution is {_MONEY} per "
                     r"qualifying order, after merchandise and fulfillment costs and before the per-order incentive\.", text):
        return [rule("block", m[0], ad_id=ad_id, scope_id=note["scope_id"], price_usd=_number(m[1])),
                rule("contribution", m[0], ad_id=ad_id, usd_per_outcome=_number(m[2]), before_incentive=True)]

    if m := re.search(rf"The separate New York test slot is (\w+ \d+)\. The agreed media floor is {_MONEY} for each arm and "
                      rf"the experiment readout setup is {_MONEY} once\. Each arm must book (\d+) distinct eligible "
                      r"recipients, with (\d+) available per arm in total and (\d+) assigned per arm per day\. "
                      r"Allow (\w+) days after delivery", text):
        return [rule("test_slot", m[0], name="New York test slot", total_cost_usd=2 * _number(m[2]) + _number(m[3]),
                     media_per_arm_usd=_number(m[2]), setup_fee_usd=_number(m[3]), people_per_arm=int(m[4]),
                     available_per_arm=int(m[5]), per_day=int(m[6]), review_days=_number(m[7]),
                     start=_date(m[1], request))]

    if m := re.search(rf"London talent clearance for the new overlay begins ([\d-]+)\..+?Media is {_MONEY} per arm with no "
                      r"setup charge\. The slot takes (\d+) unique eligible people per arm, with (\d+) available per arm "
                      r"and room to assign (\d+) per arm each day\. Allow (\w+) days after delivery", text):
        return [rule("test_slot", m[0], name="London test slot", total_cost_usd=2 * _number(m[2]),
                     media_per_arm_usd=_number(m[2]), setup_fee_usd=0, people_per_arm=int(m[3]),
                     available_per_arm=int(m[4]), per_day=int(m[5]), review_days=_number(m[6]), start=m[1])]

    if m := re.search(rf"Start (\w+ \d+) and allow (\w+) more days after delivery.+?Standard costs {_MONEY} total, needs "
                      r"(\d+) assigned users per arm, has (\d+) available per arm in total, and delivers (\d+) per arm per "
                      rf"day\. Accelerated costs {_MONEY} total, needs (\d+) per arm, can deliver (\d+) per arm per day, and "
                      r"has (\d+) approved unique users per arm in total", text):
        shared = {"media_per_arm_usd": None, "setup_fee_usd": None, "review_days": _number(m[2]),
                  "start": _date(m[1], request)}
        return [rule("test_slot", m[0], name="Standard", total_cost_usd=_number(m[3]), people_per_arm=int(m[4]),
                     available_per_arm=int(m[5]), per_day=int(m[6]), **shared),
                rule("test_slot", m[0], name="Accelerated", total_cost_usd=_number(m[7]), people_per_arm=int(m[8]),
                     available_per_arm=int(m[10]), per_day=int(m[9]), **shared)]

    if any(re.fullmatch(pattern, text) for pattern in _CAP_ONLY_NOTES):
        return []
    # Anything else restricts what may run, or is wording we have never seen. Either way a model must read it.
    return [rule("creative_requirement", text, ad_ids=[ad_id])]


def parse(request):
    """Every rule code can read for this request. Raises if one does not match its own source."""
    found = list(_question_rules(request))
    for note in notes_in_force(request):
        found += _note_rules(request, note)
    for rule in found:
        if errors := rule_errors(rule, request):
            raise ValueError(f"{request['case_id']} {rule['kind']}: {errors}")
    return found


def rule_errors(rule, request):
    """Why a rule cannot be trusted. Used for parsed rules and for rules a model reports."""
    text = sources(request).get(rule["source_id"])
    if text is None:
        return [f"source {rule['source_id']} is not visible evidence for this case"]
    quote = rule["quote"]
    if not quote or quote not in text:
        return ["the quote is not in the source"]

    stated = {float(n) for n in re.findall(r"\d+(?:\.\d+)?", quote)}
    stated |= {float(n) for word, n in _NUMBER_WORDS.items() if re.search(rf"\b{word}\b", quote, re.I)}
    case_ads = {d["ad_id"] for d in tools.get_performance(request)}
    errors = []

    def check(name, value):
        if isinstance(value, dict):
            for key, inner in value.items():
                check(key, inner)
        elif isinstance(value, list):
            for inner in value:
                check(name, inner)
        elif name in ("ad_id", "ad_ids") and value not in case_ads:
            errors.append(f"{value} is not in this case")
        elif isinstance(value, (int, float)) and not isinstance(value, bool) and float(value) not in stated:
            # A test total is the sum of two arms and a fee, and an absent setup fee is zero.
            if name != "total_cost_usd" and not (name == "setup_fee_usd" and value == 0):
                errors.append(f"{name} {value} is not in the quote")

    for name, value in rule.items():
        if name not in ("kind", "source_id", "quote"):
            check(name, value)
    return errors


def route(rules):
    """C needs a model to judge a creative, B has rules that code applies, A has neither."""
    if any(r["kind"] == "creative_requirement" for r in rules):
        return "C"
    return "B" if rules else "A"
