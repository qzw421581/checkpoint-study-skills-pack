import tempfile
import unittest
from pathlib import Path

import demo
from examples.synthetic_records import SOURCE, ATTENTION_OPTIONAL, ATTENTION_VERIFIED


class SkillPackTests(unittest.TestCase):
    def test_ingestion_is_idempotent_and_keeps_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(demo.ingest(root, SOURCE), "saved")
            self.assertEqual(demo.ingest(root, SOURCE), "unchanged")
            files = list((root / "notes").glob("*.json"))
            self.assertEqual(len(files), 1)
            self.assertEqual(__import__("json").loads(files[0].read_text())["source_id"], SOURCE["source_id"])

    def test_profile_demo_keeps_date_assistance_uncertainty_and_synthetic_correction(self):
        result = demo.profile_demo()
        self.assertTrue(result["synthetic"])
        self.assertEqual(result["evidence"]["date"], "2026-12-02")
        self.assertEqual(result["evidence"]["assistance"], "hinted")
        self.assertIn("low", result["evidence"]["confidence"])
        self.assertEqual(result["correction"]["actor"], "synthetic learner")
        self.assertEqual(result["evidence"]["source_reference"], "demo:assignment:001")
        self.assertEqual(result["correction"]["source_reference"], result["evidence"]["evidence_id"])
        self.assertNotEqual(result["correction"]["before"], result["correction"]["after"])

    def test_changed_source_updates_one_note(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(demo.ingest(root, SOURCE), "saved")
            self.assertEqual(demo.ingest(root, {**SOURCE, "content": "A different fictional note."}), "updated")
            self.assertEqual(len(list((root / "notes").glob("*.json"))), 1)

    def test_source_id_cannot_escape_notes_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(demo.ingest(root, {**SOURCE, "source_id": "../../escape"}), "saved")
            self.assertEqual(len(list((root / "notes").glob("*.json"))), 1)
            self.assertFalse((root / "escape.json").exists())

    def test_yungu_failure_preserves_prior_state(self):
        result = demo.yungu_demo(fail=True)
        self.assertFalse(result["outcome"]["complete"])
        self.assertTrue(result["preserved_on_failure"])
        self.assertEqual(result["stored_state"]["checkpoint"], "previous-success")

    def test_yungu_success_is_explicitly_synthetic(self):
        result = demo.yungu_demo()
        self.assertTrue(result["outcome"]["synthetic"])
        self.assertTrue(result["outcome"]["complete"])

    def test_attention_requires_linked_verified_obligation_evidence(self):
        self.assertEqual(demo.classify(ATTENTION_OPTIONAL), "fyi_or_needs_verification")
        self.assertEqual(demo.classify(ATTENTION_VERIFIED), "action_required")
        incomplete = {**ATTENTION_VERIFIED, "evidence": {**ATTENTION_VERIFIED["evidence"],
            "authority": {"verified": False, "source_message_id": "demo:authority", "sender_id_verified": False, "can_assign": False}}}
        self.assertEqual(demo.classify(incomplete), "needs_verification")
        self.assertEqual(demo.classify({**ATTENTION_OPTIONAL, "text": "Please submit by Friday"}),
                         "fyi_or_needs_verification")
        self.assertEqual(demo.classify({**ATTENTION_VERIFIED, "evidence": {"scope": {"verified": True}}}),
                         "needs_verification")
        self.assertEqual(demo.classify({**ATTENTION_VERIFIED, "evidence":
                          {**ATTENTION_VERIFIED["evidence"], "conflict": True}}), "needs_verification")


if __name__ == "__main__":
    unittest.main()
