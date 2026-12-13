import json
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import main
import rules
import solver
import tools

SCORED = {r["case_id"]: r for r in tools.load_requests()}
RULES = {case_id: rules.parse(r) for case_id, r in SCORED.items()}
HAND_CASES = json.loads((Path(__file__).parent / "hand_cases.json").read_text(encoding="utf-8"))


def solve(case_id, approved_ads=None):
    return solver.solve(SCORED[case_id], RULES[case_id], approved_ads)


def funded(case_id, approved_ads=None):
    return {f"{a['ad_id']}/{a['scope_id']}": a["usd"] for a in solve(case_id, approved_ads)["allocations"]}


class ParseTest(unittest.TestCase):
    def test_finds_every_known_rule(self):
        found = Counter(kind for found in RULES.values() for kind in {r["kind"] for r in found})
        self.assertEqual(found, {
            "min_outcomes": 40, "shared_cap": 18, "contribution": 16, "block": 20, "option": 2, "per_market_limit": 1,
            "bounded_secondary": 2, "zero_check": 2, "test_price": 14, "test_slot": 6, "result_deadline": 6,
            "test_only_if_zero": 20, "creative_requirement": 66})
        self.assertEqual(Counter(map(rules.route, RULES.values())), {"A": 304, "B": 130, "C": 66})

    def test_every_net_value_request_has_a_value(self):
        for case_id, request in SCORED.items():
            if request["objective"] == "net_value" and not request["outcome_value_usd"]:
                self.assertIn("contribution", {r["kind"] for r in RULES[case_id]}, case_id)

    def test_audited_rate_floor_is_not_a_minimum_count(self):
        audited = [c for c, r in SCORED.items() if "The audited rate must be at least" in r["question"]]
        self.assertEqual(len(audited), 10)
        for case_id in audited:
            self.assertNotIn("min_outcomes", {r["kind"] for r in RULES[case_id]}, case_id)

    def test_rejects_a_rule_its_source_does_not_support(self):
        request, good = SCORED["case_82"], RULES["case_82"][0]
        self.assertEqual(rules.rule_errors(good, request), [])
        for change in ({"quote": "The shared cap is $110."}, {"cap_usd": 999}, {"ad_ids": ["ad_135", "ad_1"]},
                       {"source_id": "case_83"}, {"quote": ""}):
            with self.subTest(change):
                self.assertTrue(rules.rule_errors(good | change, request))

    def test_unknown_limit_note_goes_to_a_model(self):
        note = {"reason": "Only run this on rainy days.", "ad_id": "ad_1", "scope_id": "scope_1", "limit_id": "x"}
        found = rules._note_rules(SCORED["case_82"], note)
        self.assertEqual(rules.route(found), "C")


class SolveWithRulesTest(unittest.TestCase):
    def test_hand_cases(self):
        self.assertEqual(len(HAND_CASES), 12)
        for case in HAND_CASES:
            with self.subTest(case["case_id"]):
                self.assertEqual(funded(case["case_id"], case["approved_ads"]), case["allocations"])
                self.assertEqual(solve(case["case_id"], case["approved_ads"])["unallocated"], case["unallocated"])

    def test_twins_differ_only_by_their_rule(self):
        self.assertEqual(sorted(funded("case_293").values()), [60, 60])  # no 12% market limit, unlike case_442
        self.assertEqual({k.split("/")[0] for k in funded("case_643")}, {"ad_107"})  # worst case over the limit
        self.assertEqual({k.split("/")[0] for k in funded("case_532")}, {"ad_11"})  # other contribution terms

    def test_too_few_outcomes_blocks_an_ad(self):
        request = SCORED["case_323"]
        found = [{"kind": "min_outcomes", "minimum": 18}]
        self.assertEqual(solver.solve(request, found)["allocations"], [])

    def test_prices_and_dates_of_proposed_tests(self):
        want = {"case_50": [True], "case_88": [False], "case_138": [True], "case_426": [False],
                "case_433": [False, True], "case_459": [False, False], "case_153": [False]}
        for case_id, feasible in want.items():
            self.assertEqual([t["feasible"] for t in solve(case_id)["tests"]], feasible, case_id)

    def test_every_plan_respects_its_limits_and_gives_a_valid_row(self):
        for case_id, request in SCORED.items():
            with self.subTest(case_id):
                found, plan = RULES[case_id], solve(case_id)
                by_key = {(p["ad_id"], p["scope_id"]): p for p in plan["placements"]}
                spent = Counter()
                for a in plan["allocations"]:
                    p = by_key[a["ad_id"], a["scope_id"]]
                    self.assertTrue(p["eligible"] and p["meets_limit"] and a["usd"] > 0)
                    self.assertTrue(p["ad_cap"] is None or a["usd"] <= p["ad_cap"])
                    spent[a["ad_id"]] += a["usd"]
                    spent[a["scope_id"]] += a["usd"]
                for s in tools.get_scopes(request):
                    self.assertTrue(s["max_spend_usd"] is None or spent[s["scope_id"]] <= s["max_spend_usd"])
                for r in found:
                    if r["kind"] == "shared_cap":
                        self.assertLessEqual(sum(spent[ad] for ad in r["ad_ids"]), r["cap_usd"])
                self.assertEqual(main.row_errors(request, plan, main.build_row(request, plan, found)), [])


if __name__ == "__main__":
    unittest.main()
