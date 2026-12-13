"""These tests use a fake client, so they never call OpenAI."""
import logging
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import model


class FakeClient:
    def __init__(self, text='{"ok": true}', status="completed"):
        self.calls = []
        self.responses = SimpleNamespace(create=self.create)
        self.text, self.status = text, status

    def create(self, **params):
        self.calls.append(params)
        return SimpleNamespace(
            status=self.status, output_text=self.text, service_tier=params["service_tier"],
            usage=SimpleNamespace(input_tokens=1_000_000, output_tokens=100_000,
                                  input_tokens_details=SimpleNamespace(cached_tokens=500_000)))


class CallTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        patch = mock.patch.object(model, "CACHE", Path(folder.name))
        patch.start()
        self.addCleanup(patch.stop)
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)

    def ask(self, client, question="q", **options):
        with mock.patch.object(model, "_client", lambda: client):
            return model.call("test", "case_1", "instructions", question, {}, **options)

    def test_repeat_call_is_free_and_keeps_its_usage(self):
        client = FakeClient()
        first, second = self.ask(client), self.ask(client)
        self.assertEqual(first, second)
        self.assertEqual(len(client.calls), 1)
        self.ask(client, question="changed")
        self.assertEqual(len(client.calls), 2)

    def test_cost_follows_the_published_prices(self):
        # luna on Flex: (0.5M x $0.10 + 0.5M x $0.01 + 0.1M x $0.50) / 2
        self.assertAlmostEqual(self.ask(FakeClient())[1]["cost_usd"], 0.0525)
        # sol at the standard price: 0.5M x $2 + 0.5M x $0.10 + 0.1M x $10
        self.assertAlmostEqual(self.ask(FakeClient(), model=model.SOL)[1]["cost_usd"], 2.05)
        self.assertAlmostEqual(model.spent(), 2.1025)

    def test_stops_at_the_spend_limit(self):
        client = FakeClient()
        with mock.patch.object(model, "SPEND_LIMIT_USD", 0.05):
            self.ask(client)
            with self.assertRaises(model.SpendLimitReached):
                self.ask(client, question="another")
            self.ask(client)  # cached answers still work
        self.assertEqual(len(client.calls), 1)

    def test_unusable_answers_are_paid_for_but_not_cached(self):
        for client in (FakeClient(status="incomplete"), FakeClient(text="")):
            before = model.spent()
            with self.assertRaises(model.ModelError):
                self.ask(client)
            self.assertGreater(model.spent(), before)
        self.ask(FakeClient())


class CheckedCallTest(unittest.TestCase):
    """Answers come from a stub, so only the checks are tested."""
    REQUESTS = {r["case_id"]: r for r in model.tools.load_requests()}

    def setUp(self):
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)

    def ask(self, answers, function, case_id, *args):
        self.prompts = []

        def call(stage, subject, instructions, content, schema, **options):
            self.prompts.append(content)
            return answers[len(self.prompts) - 1], {"cost_usd": 0}
        with mock.patch.object(model, "call", call):
            return function(self.REQUESTS[case_id], *args)

    def judgement(self, *passing, **changes):
        quote = "display only the top 76% of the image"
        return {"ads": [{"ad_id": ad, "source_id": "case_638", "requirement_quote": quote, "evidence": "x",
                         "meets_requirement": ad in passing} | changes for ad in ("ad_71", "ad_188")]}

    def test_bad_judgement_is_returned_with_the_reason_then_refused(self):
        found = model.rules.parse(self.REQUESTS["case_638"])
        good = self.judgement("ad_188")
        for bad in (self.judgement(requirement_quote="any image is fine"), self.judgement(source_id="case_639"),
                    self.judgement(ad_id="ad_1"), {"ads": good["ads"][:1]}):
            with self.subTest(bad):
                ads, usages = self.ask([bad, good], model.judge_creatives, "case_638", found)
                self.assertEqual((ads, len(usages)), (good["ads"], 2))
                self.assertIn("previous answer was rejected", self.prompts[1])
                with self.assertRaises(model.ModelError):
                    self.ask([bad, bad], model.judge_creatives, "case_638", found)

    def test_real_media_is_checked_before_every_ad_is_turned_down(self):
        found = model.rules.parse(self.REQUESTS["case_638"])
        none, one = self.judgement(), self.judgement("ad_188")
        self.assertEqual(self.ask([none, one], model.judge_creatives, "case_638", found)[0], one["ads"])
        images = [c for c in self.prompts[1] if c["type"] == "input_image"]
        self.assertEqual((type(self.prompts[0]), len(images)), (str, 2))

    def test_second_reading_needs_a_real_quote(self):
        made_up = {"rules": [{"kind": "other", "source_id": "case_82", "quote": "Spend everything."}]}
        with self.assertRaises(model.ModelError):
            self.ask([made_up, made_up], model.read_rules, "case_82")

    def test_judge_sees_only_what_was_played(self):
        notes = model.load_media_notes()
        full = model.creative_evidence(self.REQUESTS["case_639"], "ad_188", notes)
        self.assertIn("summary", full["media"][0]["notes"])
        played = model.creative_evidence(self.REQUESTS["case_391"], "ad_220", notes)
        self.assertEqual(played["played_windows_s"], [(4.9, 10.5)])
        scenes = played["media"][0]["notes"]["scenes"]
        self.assertTrue(scenes and all(s["start_s"] < 10.5 and s["end_s"] >= 4.9 for s in scenes))
        self.assertNotIn("summary", played["media"][0]["notes"])


class MediaTest(unittest.TestCase):
    def test_every_media_file_is_listed_once(self):
        paths = model.media_paths()
        self.assertEqual(len(paths), 88)
        self.assertTrue(all((model.tools.DATASET / p).exists() for p in paths))

    def test_video_frames_carry_their_times(self):
        try:
            model._program("ffmpeg")
        except FileNotFoundError:
            self.skipTest("ffmpeg not found")
        frames = model.video_frames(
            model.tools.DATASET / "media/cadbury/secret-santa-jeff-6s-1654608049659933.mp4")
        self.assertEqual([t for t, _ in frames], [half / 2 for half in range(12)])  # 6.06 s, skipping the very end
        self.assertTrue(all(image.startswith(b"\xff\xd8") for _, image in frames))


if __name__ == "__main__":
    unittest.main()
