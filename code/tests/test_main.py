import contextlib
import csv
import io
import json
import logging
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import main
import solver
import tools

SAMPLES = tools.load_requests("sample_marketing_requests.csv")
SCORED = {r["case_id"]: r for r in tools.load_requests()}


def row(request):
    return main.build_row(request, solver.solve(request))


def metrics_by_placement(cell):
    """Metric records keyed by ad and scope. A few samples add or omit count fields, so compare the shared ones."""
    return {(m["ad_variant_id"], m["scope"]["scope_id"]):
            {part: {k: v for k, v in m[part].items() if k not in ("numerator", "denominator")}
             for part in ("primary", "secondary")} for m in json.loads(cell)}


class BuildRowTest(unittest.TestCase):
    def test_columns_match_the_published_header(self):
        with open(tools.DATASET / "output.csv", encoding="utf-8", newline="") as f:
            self.assertEqual(list(row(SAMPLES[0])), next(csv.reader(f)))

    def test_matches_sample_allocations_and_metrics(self):
        with open(tools.DATASET / "sample_output.csv", encoding="utf-8", newline="") as f:
            expected = {r["case_id"]: r for r in csv.DictReader(f)}
        for request in SAMPLES:
            with self.subTest(request["case_id"]):
                got, want = row(request), expected[request["case_id"]]
                self.assertCountEqual(json.loads(got["allocations_json"]), json.loads(want["allocations_json"]))
                self.assertEqual(str(got["unallocated_budget_usd"]), want["unallocated_budget_usd"])
                self.assertEqual(metrics_by_placement(got["decision_metrics_json"]),
                                 metrics_by_placement(want["decision_metrics_json"]))

    def test_pending_is_null_and_measured_zero_is_zero(self):
        statuses = set()
        for request in SCORED.values():
            for m in json.loads(row(request)["decision_metrics_json"]):
                for part in (m["primary"], m["secondary"]):
                    statuses.add(part["status"])
                    self.assertEqual(part["value"] is None, part["status"] != "confirmed", request["case_id"])
        self.assertEqual(statuses, {"confirmed", "pending", "unavailable"})

    def test_unfunded_case_explains_itself(self):
        got = row(SCORED["case_429"])
        self.assertEqual(got["allocations_json"], "[]")
        self.assertIn("misses the secondary limit", got["rationale"])


class RowErrorsTest(unittest.TestCase):
    def setUp(self):
        self.request = SCORED["case_323"]
        self.plan = solver.solve(self.request)
        self.row = main.build_row(self.request, self.plan)

    def assertRejected(self, reason, **changes):
        errors = main.row_errors(self.request, self.plan, self.row | changes)
        self.assertTrue(any(reason in e for e in errors), errors)

    def test_accepts_every_published_sample(self):
        with open(tools.DATASET / "sample_output.csv", encoding="utf-8", newline="") as f:
            published = {r["case_id"]: r for r in csv.DictReader(f)}
        for request in SAMPLES:
            with self.subTest(request["case_id"]):
                self.assertEqual(main.row_errors(request, solver.solve(request), published[request["case_id"]]), [])

    def test_accepts_every_scored_row(self):
        for case_id, request in SCORED.items():
            with self.subTest(case_id):
                plan = solver.solve(request)
                self.assertEqual(main.row_errors(request, plan, main.build_row(request, plan)), [])

    def test_rejects_bad_structure(self):
        missing = {k: v for k, v in self.row.items() if k != "rationale"}
        self.assertIn("columns", main.row_errors(self.request, self.plan, missing)[0])
        self.assertRejected("case_id", case_id="case_1")
        self.assertRejected("rationale", rationale=" ")
        self.assertRejected("line break", rationale="two\nlines")
        self.assertRejected("not valid JSON", comparisons_json="[")
        self.assertRejected("array of objects", comparisons_json="{}")
        self.assertRejected("required field", allocations_json='[{"ad_variant_id":"ad_05"}]')

    def test_rejects_wrong_amounts(self):
        self.assertRejected("differ from the solver", allocations_json="[]")
        self.assertRejected("not 120", unallocated_budget_usd=5)

    def test_rejects_pending_shown_as_zero(self):
        metrics = json.loads(self.row["decision_metrics_json"])
        metrics[0]["primary"] |= {"value": 0, "status": "pending"}
        self.assertRejected("status pending", decision_metrics_json=json.dumps(metrics))

    def test_rejects_unknown_and_future_sources(self):
        self.assertRejected("unknown source", evidence_refs_json='[{"source_id":"ad-limit_x","detail":"x"}]')
        # case_293 has a spend limit dated after its cutoff.
        request = SCORED["case_293"]
        future = [r["limit_id"] for s in tools.get_scopes(request)
                  for r in tools._index("ad_limits", "scope_id")[s["scope_id"]] if r["reported_on"] > request["as_of"]]
        self.assertTrue(future)
        plan = solver.solve(request)
        row = main.build_row(request, plan) | {
            "evidence_refs_json": json.dumps([{"source_id": future[0], "detail": "x"}])}
        self.assertIn(f"unknown source {future[0]}", main.row_errors(request, plan, row))


class RunTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.output, self.traces = Path(folder.name) / "output.csv", Path(folder.name) / "traces"
        approve_all = lambda request, found: ([
            {"ad_id": ad, "source_id": r["source_id"], "evidence": "x", "meets_requirement": True}
            for r in found if r["kind"] == "creative_requirement" for ad in r["ad_ids"]], [])
        # Never call OpenAI from a test.
        for target, name, value in ((main, "OUTPUT", self.output), (main, "TRACES", self.traces),
                                    (main.model, "read_rules", lambda request: ([], [])),
                                    (main.model, "judge_creatives", approve_all),
                                    (main.writer, "write", mock.Mock(side_effect=main.model.ModelError))):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)

    def test_full_run_writes_one_row_per_request(self):
        self.assertEqual(main.main([]), 0)
        data = self.output.read_bytes()
        self.assertNotIn(b"\r", data)
        rows = list(csv.reader(io.StringIO(data.decode("utf-8"))))
        self.assertEqual(rows[0], main.COLUMNS)
        self.assertEqual([r[0] for r in rows[1:]], list(SCORED))
        self.assertEqual(len(list(self.traces.iterdir())), 500)
        self.assertEqual(main.main([]), 0)
        self.assertEqual(self.output.read_bytes(), data)

    def test_one_failure_keeps_the_previous_output(self):
        self.output.write_text("previous")
        for broken in (mock.patch.object(main, "row_errors", lambda r, *_: ["bad"] if r["case_id"] == "case_36" else []),
                       mock.patch.object(solver, "solve", side_effect=RuntimeError)):
            with broken:
                self.assertEqual(main.main([]), 1)
            self.assertEqual(self.output.read_text(), "previous")

    def test_unjudged_creative_is_never_funded(self):
        with mock.patch.object(main.model, "judge_creatives", side_effect=main.model.ModelError):
            self.assertEqual(main.run([SCORED["case_639"]]), ([], 1))
        with mock.patch.object(main.model, "judge_creatives", lambda *_: ([
                {"ad_id": ad, "source_id": "case_639", "evidence": "x", "meets_requirement": False}
                for ad in ("ad_71", "ad_188")], [])):
            rows, failed = main.run([SCORED["case_639"]])
        self.assertEqual((rows[0]["allocations_json"], rows[0]["unallocated_budget_usd"], failed), ("[]", 150, 0))

    def test_failed_second_reading_does_not_stop_the_plan(self):
        with mock.patch.object(main.model, "read_rules", side_effect=main.model.ModelError):
            self.assertEqual(main.run([SCORED["case_323"]])[1], 0)

    def test_partial_run_prints_instead_of_writing(self):
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(main.main(["--case", "case_323"]), 0)
        self.assertEqual(json.loads(printed.getvalue())["case_id"], "case_323")
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
