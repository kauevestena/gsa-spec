import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/hist-01-original-voices/0.1.0/catalog.json"


class Hist01OriginalVoicesTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_exact_bilingual_dialogue_and_beat_roles(self):
        data = self.catalog
        self.assertEqual((data["mission_id"], data["scope"]), ("HIST-01", "original_dialogue_only"))
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [119, 132])
        beats = data["beats"]
        self.assertEqual([row["id"] for row in beats], [
            "proposal", "preparation", "technical_discovery", "setback_or_correction", "delivery_and_consequence",
        ])
        self.assertEqual([row["speaker_id"] for row in beats], [
            "dona_clara", "dona_clara", "eng_arnaldo", "inspetora_bia", "dona_clara",
        ])
        for row in beats:
            self.assertEqual(row["dialogue_key"], "mission.hist_01.beat." + row["id"])
            self.assertEqual(set(row["text"]), {"en-US", "pt-BR"})
        encoded = json.dumps(beats, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(encoded.encode()).hexdigest(), "5a817bd2458ae50eafe19f9d2324268985e8a738e824fc3b6d81c30c7cc600da")

    def test_rework_and_delivery_are_not_briefing_outcomes(self):
        self.assertEqual([row["display_gate"] for row in self.catalog["beats"]], [
            "briefing", "briefing", "briefing", "qc_rework_required", "approved_delivery_committed",
        ])
        handoff = (ROOT / "specs/progression.md").read_text(encoding="utf-8").split("## HIST-02", 1)[0]
        self.assertIn("story QC actually requires rework", handoff)
        self.assertIn("The original delivery line is not part of the briefing", handoff)
