import csv
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import solver
import tools

SAMPLES = tools.load_requests("sample_marketing_requests.csv")
SCORED = {r["case_id"]: r for r in tools.load_requests()}


def funded(case_id):
    return {(a["ad_id"], a["scope_id"]): a["usd"] for a in solver.solve(SCORED[case_id])["allocations"]}


class SolverTest(unittest.TestCase):
    def test_matches_every_sample(self):
        with open(tools.DATASET / "sample_output.csv", encoding="utf-8", newline="") as f:
            expected = {r["case_id"]: r for r in csv.DictReader(f)}
        self.assertEqual(len(SAMPLES), 37)
        for request in SAMPLES:
            with self.subTest(request["case_id"]):
                want = expected[request["case_id"]]
                plan = solver.solve(request)
                self.assertEqual(
                    {(a["ad_id"], a["scope_id"]): a["usd"] for a in plan["allocations"]},
                    {(a["ad_variant_id"], a["scope"]["scope_id"]): a["allocation_usd"]
                     for a in json.loads(want["allocations_json"])})
                self.assertEqual(plan["unallocated"], float(want["unallocated_budget_usd"]))

    def test_signed_report_beats_newer_dashboard(self):
        # ad_01 looks cheaper on the dashboard (27 requests) but has only 13 signed ones.
        self.assertEqual(funded("case_323"), {("ad_05", "scope_490"): 120})

    def test_pools_both_treatment_deliveries(self):
        self.assertEqual(funded("case_107"), {("ad_156", "scope_160"): 160})

    def test_latest_pending_audit_defers_the_ad(self):
        self.assertEqual({ad for ad, _ in funded("case_189")}, {"ad_139"})

    def test_missing_outcome_value_is_not_ranked_as_zero(self):
        missing = [c for c, r in SCORED.items() if r["objective"] == "net_value" and not r["outcome_value_usd"]]
        self.assertEqual(len(missing), 16)
        for case_id in missing:
            self.assertEqual(funded(case_id), {}, case_id)

    def test_rate_exactly_on_the_limit_passes(self):
        self.assertTrue(solver.meets_limit(1, 10, "<=", "10"))
        self.assertTrue(solver.meets_limit(47, 50, ">=", "94"))
        self.assertFalse(solver.meets_limit(101, 1000, "<=", "10"))

    def test_every_scored_plan_respects_the_hard_limits(self):
        self.assertEqual(len(SCORED), 500)
        for case_id, request in SCORED.items():
            with self.subTest(case_id):
                plan = solver.solve(request)
                by_key = {(p["ad_id"], p["scope_id"]): p for p in plan["placements"]}
                spent = {}
                for a in plan["allocations"]:
                    p = by_key[a["ad_id"], a["scope_id"]]
                    self.assertTrue(p["eligible"] and p["meets_limit"] and a["usd"] > 0)
                    self.assertTrue(p["ad_cap"] is None or a["usd"] <= p["ad_cap"])
                    spent[a["scope_id"]] = spent.get(a["scope_id"], 0) + a["usd"]
                for s in tools.get_scopes(request):
                    self.assertTrue(s["max_spend_usd"] is None or spent.get(s["scope_id"], 0) <= s["max_spend_usd"])
                self.assertAlmostEqual(sum(spent.values()) + plan["unallocated"], float(request["budget_usd"]))


class CutoffTest(unittest.TestCase):
    def test_no_tool_returns_future_evidence(self):
        for case_id, request in SCORED.items():
            with self.subTest(case_id):
                as_of = request["as_of"]
                deliveries = tools.get_performance(request) + tools.get_peers(request)
                dates = [d["delivery_date"] for d in deliveries]
                dates += [r["reported_on"] for d in deliveries for r in d["outcomes"] + d["secondary"]]
                for rows in (tools.get_limits(request), tools.get_comparisons(request),
                             tools.get_video_segments(request)):
                    dates += [r["reported_on"] for r in rows]
                dates += [r["effective_on"] for r in tools.get_limits(request)]
                self.assertLessEqual(max(dates), as_of)
                self.assertIn(request["campaign_id"], tools.get_brief(request))


if __name__ == "__main__":
    unittest.main()
