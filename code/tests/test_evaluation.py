"""The evaluator must accept right answers and catch broken ones. No test here calls OpenAI."""
import importlib.util
import json
import logging
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
import main
import model
import tools

spec = importlib.util.spec_from_file_location("evaluator", CODE / "evaluation" / "main.py")  # both files are main.py
evaluator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluator)

SCORED = {r["case_id"]: r for r in tools.load_requests()}


def solved(case_id):
    """A finished row and its trace, with the model calls switched off."""
    with tempfile.TemporaryDirectory() as folder, mock.patch.object(main, "TRACES", Path(folder)), \
            mock.patch.object(model, "read_rules", return_value=([], [])), \
            mock.patch.object(main.writer, "write", side_effect=model.ModelError("off")):
        row = main.plan_case(SCORED[case_id])
        trace = json.loads((Path(folder) / f"{case_id}.json").read_text(encoding="utf-8"))
    return {k: str(v) for k, v in row.items()}, trace


def verdict(case_id, row, trace, **options):
    return evaluator.evaluate(SCORED[case_id], row, trace, **options)


def answer(**fails):
    return {name: {"reason": "r", "problem_quote": fails.get(name, ""), "verdict": "fail" if name in fails else "pass"}
            for name in evaluator.CRITERIA}


class EvaluatorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        logging.disable(logging.CRITICAL)
        cls.addClassCleanup(logging.disable, logging.NOTSET)
        cls.row, cls.trace = solved("case_107")

    def broken(self, column, change):
        value = json.loads(self.row[column])
        change(value)
        return verdict("case_107", self.row | {column: json.dumps(value)}, self.trace, judge=False)

    def test_published_samples_pass(self):
        requests = evaluator.load_csv(evaluator.DATASET / "sample_marketing_requests.csv")
        rows = evaluator.load_csv(evaluator.DATASET / "sample_output.csv")
        for case_id, request in requests.items():
            with self.subTest(case_id):
                records = evaluator.truth(request)
                self.assertEqual([], [p for check in (evaluator.metric_problems, evaluator.comparison_problems,
                                                      evaluator.decision_problems, evaluator.evidence_problems)
                                      for p in check(request, rows[case_id], records)])

    def test_right_plan_passes_and_broken_ones_fail(self):
        self.assertEqual(verdict("case_107", self.row, self.trace, judge=False)["verdict"], "PASS")
        broken = {
            "a wrong amount": ("allocations_json", lambda v: v[0].update(allocation_usd=v[0]["allocation_usd"] - 1)),
            "no allocation": ("allocations_json", lambda v: v.clear()),
            "a wrong metric": ("decision_metrics_json", lambda v: v[0]["primary"].update(value=v[0]["primary"]["value"] + 0.02)),
            "another case's record": ("evidence_refs_json", lambda v: v.append({"source_id": "delivery_2106", "detail": "x"})),
            "an invented record": ("evidence_refs_json", lambda v: v.append({"source_id": "delivery_999999", "detail": "x"})),
            "no citations": ("evidence_refs_json", lambda v: v.clear()),
        }
        for name, (column, change) in broken.items():
            with self.subTest(name):
                self.assertEqual(self.broken(column, change)["verdict"], "FAIL")

    def test_booking_nothing_fails_when_bookings_are_offered(self):
        for case_id in ("case_293", "case_442"):
            row, trace = solved(case_id)
            self.assertEqual(verdict(case_id, row, trace, judge=False)["verdict"], "PASS")
            row |= {"allocations_json": "[]", "unallocated_budget_usd": SCORED[case_id]["budget_usd"]}
            self.assertEqual(verdict(case_id, row, trace, judge=False)["verdict"], "FAIL")

    def test_model_objection_gives_review_but_never_hides_a_failure(self):
        trace = self.trace | {"advice": {"rationale": "x"}}
        with mock.patch.object(evaluator, "review", return_value=(answer(creative="x"), [])):
            self.assertEqual(verdict("case_107", self.row, trace)["verdict"], "REVIEW")
            empty = self.row | {"evidence_refs_json": "[]"}
            self.assertEqual(verdict("case_107", empty, trace)["verdict"], "FAIL")

    def test_objection_must_quote_the_plan_and_the_judge_sees_nothing_after_the_cutoff(self):
        records = evaluator.truth(SCORED["case_107"])
        with mock.patch.object(model, "checked_call", return_value=({}, [])) as call:
            evaluator.review(SCORED["case_107"], self.row, records, self.trace)
        _, _, _, text, _, check = call.call_args.args
        self.assertEqual(check(answer(evidence=self.row["rationale"][:30])), [])
        self.assertTrue(check(answer(evidence="words the plan does not contain")))
        self.assertTrue(check(answer(evidence="")))
        given = json.loads(text)["records_and_context"]
        for table in ("outcome_reports", "secondary_reports"):
            self.assertTrue(given[table])
            self.assertTrue(all(r["reported_on"] <= SCORED["case_107"]["as_of"] for r in given[table]))

    def test_shares_no_code_with_the_agent(self):
        source = (CODE / "evaluation" / "main.py").read_text(encoding="utf-8")
        self.assertNotRegex(source, r"(?m)^\s*(?:import|from)\s+(?:solver|rules|tools|writer)\b")


if __name__ == "__main__":
    unittest.main()
