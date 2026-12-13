"""The model is replaced by a stub, so these tests never call OpenAI."""
import json
import logging
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import main
import model
import rules
import solver
import tools
import writer

SCORED = {r["case_id"]: r for r in tools.load_requests()}


def solved(case_id, judged=()):
    request = SCORED[case_id]
    found = rules.parse(request)
    approved = [j["ad_id"] for j in judged if j["meets_requirement"]] if judged else None
    return request, found, solver.solve(request, found, approved), list(judged)


def proposal(**changes):
    return {"arms": ["current", "new"], "varied": ["first line"], "held_fixed": ["audience"], "test_price_name": None,
            "decision_rule": "Switch if cheaper and within the limit."} | changes


def answer(**changes):
    return {"creative_recommendations": [], "completed_tests": [], "proposed_tests": [], "evidence": [],
            "rationale": "Nothing to add."} | changes


class FactsTest(unittest.TestCase):
    def test_every_request_has_facts_and_a_reason_for_each_unfunded_ad(self):
        for case_id in SCORED:
            with self.subTest(case_id):
                given = writer.facts(*solved(case_id))
                json.dumps(given)
                for p in given["placements"]:
                    self.assertTrue(p["funded_usd"] or p["why_not_funded"])

    def test_arms_are_pooled_only_inside_one_scope(self):
        def arms(case_id):
            return [(a["arm_id"], len(a["delivery_ids"]), a["qualifying_outcomes"])
                    for a in writer.completed_tests(SCORED[case_id])[0]["arm_results"]]
        self.assertEqual(arms("case_107"), [("arm_01", 1, 80), ("arm_02", 2, 168)])
        # The refill delivery of case_52 ran in another scope, with repeat shoppers.
        self.assertEqual([a[:2] for a in arms("case_52")], [("arm_01", 1), ("arm_02", 1), ("arm_02", 1)])

    def test_separate_audit_and_ineligible_market_are_explained(self):
        audits = [p["separate_audit"]["results"][0]["count"] for p in writer.facts(*solved("case_429"))["placements"]
                  if p["region"] == "US Eastern"]
        self.assertEqual(audits, [0, 0])
        florida = next(p for p in writer.facts(*solved("case_106"))["placements"] if p["ad_id"] == "ad_118")
        self.assertIn("not eligible", florida["why_not_funded"])


class AnswerErrorsTest(unittest.TestCase):
    def check(self, case_id, expected, **changes):
        request, found, plan, judged = solved(case_id)
        given = writer.facts(request, found, plan, judged)
        errors = writer.answer_errors(answer(**changes), given, request, plan)
        if expected is None:
            self.assertEqual(errors, [])
        else:
            self.assertTrue(any(expected in e for e in errors), errors)

    def test_accepts_a_sound_answer(self):
        self.check("case_323", None, rationale="Fund ad_05 at $6.58 per request. Its 9.62% rejection rate meets 12%.")

    def test_rejects_invented_or_missing_content(self):
        self.check("case_323", "numbers that are not in the facts: [6.11]", rationale="Fund ad_05 at $6.11.")
        self.check("case_323", "does not name the funded", rationale="Fund the best ad.")
        self.check("case_323", "outcome-report_1 is not a source", rationale="Fund ad_05.",
                   evidence=[{"source_id": "outcome-report_1", "detail": "x"}])
        self.check("case_107", "must cover exactly ['ab-test_107']", rationale="Fund ad_156.")

    def test_rejects_a_test_the_request_rules_out(self):
        self.check("case_263", "does not allow a new test", rationale="Fund ad_61.", proposed_tests=[proposal()])
        self.check("case_323", "two arms and one varied", rationale="Fund ad_05.",
                   proposed_tests=[proposal(varied=["image", "headline"])])
        self.check("case_433", "Standard is not feasible", rationale="Fund ad_24.",
                   proposed_tests=[proposal(test_price_name="Standard")])
        self.check("case_433", "describe it in proposed_tests", rationale="Fund ad_24.")


class WriteTest(unittest.TestCase):
    def write(self, case_id, answers):
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)
        with mock.patch.object(model, "call", side_effect=[(a, {"cost_usd": 0}) for a in answers]):
            return writer.write(*solved(case_id))

    def test_code_fills_the_price_and_dates_of_a_test(self):
        advice, _ = self.write("case_433", [answer(
            rationale="Fund ad_24.\nWait.", proposed_tests=[proposal(test_price_name="Accelerated")])])
        test = advice["comparisons"][0]
        self.assertEqual((test["status"], test["comparison_id"], test["estimated_cost_usd"], test["available_for_test_usd"],
                          test["fits_budget"], test["fits_deadline"], test["settles_on"]),
                         ("proposed", None, 22, 30, True, True, "2026-02-25"))
        self.assertEqual(advice["rationale"], "Fund ad_24. Wait.")
        request, found, plan, _ = solved("case_433")
        self.assertEqual(main.row_errors(request, plan, main.build_row(request, plan, found, (), advice)), [])

    def test_two_bad_answers_keep_the_solver_plan(self):
        bad = answer(rationale="Fund ad_05 at $6.11.")
        with self.assertRaises(model.ModelError):
            self.write("case_323", [bad, bad])
        for case_id in ("case_323", "case_107", "case_58"):  # 58 has a pending arm
            request, found, plan, _ = solved(case_id)
            row = main.build_row(request, plan, found)
            self.assertEqual(main.row_errors(request, plan, row), [])
            self.assertEqual(len(json.loads(row["comparisons_json"])), len(writer._by_comparison(request)))



class DerivedFactsTest(unittest.TestCase):
    def test_pending_condition_must_reach_the_rationale(self):
        request, found, plan, judged = solved("case_432")
        given = writer.facts(request, found, plan, judged)
        self.assertIn("pending", given["follow_up_condition"][0])

        def complaints(text):
            return [e for e in writer.answer_errors(answer(rationale=text), given, request, plan) if "settles at zero" in e]
        self.assertTrue(complaints("Fund ad_23. Do not test now."))
        self.assertFalse(complaints("Fund ad_23. Test ad_21 only if its count settles at zero."))
        self.assertIn("settled at zero", writer._follow_up(solved("case_578")[2])[0])

    def test_peer_rate_follows_what_the_report_counts(self):
        def rates(case_id, delivery_id):
            given = writer.facts(*solved(case_id))
            peer = next(p for p in given["peers"] if p["delivery_id"] == delivery_id)
            return {k: v for k, v in peer.items() if k.endswith("rate_pct")}
        self.assertEqual(rates("case_68", "delivery_1977"), {"engagement_rate_pct": 2.97})
        self.assertEqual(rates("case_106", "delivery_2014"), {"outbound_click_rate_pct": 3.4})

    def test_identical_parts_of_a_finished_test(self):
        request, found, plan, _ = solved("case_41")
        self.assertEqual(writer.facts(request, found, plan, [])["completed_tests"][0]["identical_in_both_arms"],
                         ["button", "media files"])

    def test_dollars_per_arm_need_a_priced_test(self):
        request, found, plan, judged = solved("case_250")
        given = writer.facts(request, found, plan, judged)
        errors = writer.answer_errors(answer(proposed_tests=[proposal(held_fixed=["$291.06 spend per arm"])]), given, request, plan)
        self.assertTrue(any("per arm" in e for e in errors))
    def test_line_breaks_are_removed_without_breaking_the_text(self):
        self.assertEqual(writer._one_line({"a": ["x\n\ty", "x\\ny", None]}), {"a": ["x y", "x y", None]})

    def test_reasons_come_from_the_solver(self):
        def placement(case_id, ad_id, region):
            given = writer.facts(*solved(case_id))
            return next(p for p in given["placements"] if (p["ad_id"], p["region"]) == (ad_id, region))
        ad = placement("case_419", "ad_01", "New York City")
        self.assertIn("as ad_05 in this placement", ad["why_funded"])
        self.assertIn("cap", ad["amount_set_by"])
        self.assertIn("only ad with results", placement("case_432", "ad_23", "Greater London")["why_funded"])
        self.assertIn("pending", placement("case_432", "ad_21", "Greater London")["why_not_funded"])


if __name__ == "__main__":
    unittest.main()
