import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "fixtures/geopedia-dmi-zupt/0.1.0/catalog.json"


class DmiZuptGeopediaTest(unittest.TestCase):
    def test_original_article_is_bilingual_and_pinned(self):
        data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.dmi_zupt")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [1382, 1392])
        article = data["article"]
        self.assertEqual(set(article), {"title", "example", "unit_effect", "model_limit"})
        for lines in article.values():
            self.assertEqual(set(lines), {"en-US", "pt-BR"})
        body = json.dumps(article, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
        self.assertEqual(hashlib.sha256(body).hexdigest(), "b827219a119827e75a250c0662eabe940d0678a600d9f621c5548be3cb57ca7c")

    def test_reading_cannot_substitute_for_the_contract(self):
        card = (ROOT / "specs/geopedia-survey-reference.md").read_text(encoding="utf-8")
        section = card.split("## DMI and zero-velocity update", 1)[1]
        self.assertIn("strictly below", section)
        self.assertIn("2.0 continuous seconds", section)
        self.assertIn("does not establish the position", section)
        self.assertIn("central offload platform does not become a portal stop", section)
