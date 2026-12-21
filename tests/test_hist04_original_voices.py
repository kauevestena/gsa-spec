import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/hist-04-original-voices/0.1.0/catalog.json"


class Hist04OriginalVoicesTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_exact_bilingual_dialogue_and_beat_roles(self):
        data = self.catalog
        self.assertEqual((data["mission_id"], data["scope"]), ("HIST-04", "original_dialogue_only"))
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [644, 657])
        beats = data["beats"]
        self.assertEqual([row["id"] for row in beats], [
            "proposal", "preparation", "technical_discovery", "setback_or_correction", "delivery_and_consequence",
        ])
        self.assertEqual([row["speaker_id"] for row in beats], [
            "eng_arnaldo", "dona_clara", "eng_arnaldo", "inspetora_bia", "eng_arnaldo",
        ])
        for row in beats:
            self.assertEqual(row["dialogue_key"], "mission.hist_04.beat." + row["id"])
            self.assertEqual(set(row["text"]), {"en-US", "pt-BR"})
        encoded = json.dumps(beats, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(encoded.encode()).hexdigest(), "a60c6c7ba86223800557acb6767af10a72b963493a4955554bedea49d8d61564")

    def test_only_approved_committed_delivery_can_show_final_line(self):
        self.assertEqual([row["previewable"] for row in self.catalog["beats"]], [True, True, True, True, False])
        self.assertEqual(self.catalog["delivery_gate"], "approved_delivery_committed")
        progression = (ROOT / "specs/progression.md").read_text(encoding="utf-8")
        self.assertIn("HIST-04 delivery line is not part of the briefing", progression)
        self.assertIn("This transcript does not select a sign-spacing accuracy metric", progression)
