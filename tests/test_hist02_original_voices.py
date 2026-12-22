import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/hist-02-original-voices/0.1.0/catalog.json"


class Hist02OriginalVoicesTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_exact_bilingual_dialogue_and_beat_roles(self):
        data = self.catalog
        self.assertEqual((data["mission_id"], data["scope"]), ("HIST-02", "original_dialogue_only"))
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [140, 153])
        beats = data["beats"]
        self.assertEqual([row["id"] for row in beats], [
            "proposal", "preparation", "technical_discovery", "setback_or_correction", "delivery_and_consequence",
        ])
        self.assertEqual([row["speaker_id"] for row in beats], [
            "eng_arnaldo", "dona_clara", "eng_arnaldo", "inspetora_bia", "eng_arnaldo",
        ])
        for row in beats:
            self.assertEqual(row["dialogue_key"], "mission.hist_02.beat." + row["id"])
            self.assertEqual(set(row["text"]), {"en-US", "pt-BR"})
        encoded = json.dumps(beats, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(encoded.encode()).hexdigest(), "fcc47fb4e86d35cb1a88cd8d19ea8893e2ebe9c5b0cbbaf2004ca1ba0871c4f9")

    def test_only_approved_committed_delivery_can_show_final_line(self):
        self.assertEqual([row["previewable"] for row in self.catalog["beats"]], [True, True, True, False, False])
        self.assertEqual(self.catalog["delivery_gate"], "approved_delivery_committed")
        self.assertEqual(self.catalog["correction_gate"], "office_review_found_rain_blurred_images")
        progression = (ROOT / "specs/progression.md").read_text(encoding="utf-8")
        self.assertIn("HIST-02 delivery line only after approved delivery commits", progression)
        self.assertIn("does not add a separate blockage criterion", progression)
