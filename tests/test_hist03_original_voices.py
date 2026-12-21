import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/hist-03-original-voices/0.1.0/catalog.json"


class Hist03OriginalVoicesTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_exact_bilingual_voice_and_authorship(self):
        data = self.catalog
        self.assertEqual(data["scope"], "original_dialogue_only")
        self.assertEqual(data["mission_id"], "HIST-03")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [161, 174])
        self.assertEqual([beat["speaker_id"] for beat in data["beats"]],
                         ["inspetora_bia", "dona_clara", "eng_arnaldo", "inspetora_bia", "inspetora_bia"])
        for beat in data["beats"]:
            self.assertEqual(beat["dialogue_key"], "mission.hist_03.beat." + beat["id"])
            self.assertEqual(set(beat["text"]), {"en-US", "pt-BR"})
        encoded = json.dumps(data["beats"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(encoded.encode()).hexdigest(), "324b6c8dd4aa971f05bcd71665de84858c2f8908f415a85a3a7c37ef7a25b2a1")

    def test_delivery_outcome_is_not_briefing_content(self):
        self.assertEqual([x["previewable"] for x in self.catalog["beats"]], [True, True, True, True, False])
        self.assertEqual(self.catalog["beats"][-1]["original_trigger"], "contract_delivered")
        progression = (ROOT / "specs/progression.md").read_text(encoding="utf-8")
        self.assertIn("Only show the delivery line as a player outcome after accepted delivery is committed.", progression)
