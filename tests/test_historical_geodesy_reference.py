import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures"
REV = "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"
KEYS = ("title", "example", "unit_effect", "model_limit")
LOCALES = ("en-US", "pt-BR")
ORIGINAL_TEXT_SHA256 = "bf1eaf29bfa2a75e09ec29c008de83539f607b7bec78f0cca4fc108f6f34dee7"



class HistoricalGeodesyReferenceTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((FIXTURES / "historical-geodesy-reference/0.1.0/catalog.json")
                               .read_text(encoding="utf-8"))

    def test_keeps_exact_bilingual_original_and_read_only_scope(self):
        self.assertEqual(set(self.data), {"version", "source", "entry_id", "scope",
                                         "related_landmark_ids", "article"})
        self.assertEqual(self.data["source"], {
            "original_revision": REV,
            "catalog": "src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs",
            "locales": {"en-US": "game/localization/en_US.po", "pt-BR": "game/localization/pt_BR.po"},
        })
        self.assertEqual(self.data["version"], "0.1.0")
        self.assertEqual(self.data["entry_id"], "geopedia_historical_geodesy")
        self.assertEqual(self.data["scope"], "read_only_reference")
        article = self.data["article"]
        self.assertEqual(set(article), set(KEYS))
        for field in KEYS:
            self.assertEqual(set(article[field]), set(LOCALES))
            for locale in LOCALES:
                self.assertEqual(article[field][locale], article[field][locale].strip())
                self.assertTrue(article[field][locale])
        text = "\n".join(article[key][locale] for key in KEYS for locale in LOCALES)
        self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(), ORIGINAL_TEXT_SHA256)

    def test_short_clock_name_refers_to_existing_old_center_mark_only(self):
        landmarks = json.loads((FIXTURES / "survey-landmark-catalog/0.1.0/catalog.json")
                               .read_text(encoding="utf-8"))["landmarks"]
        by_id = {row["id"]: row for row in landmarks}
        self.assertEqual(self.data["related_landmark_ids"], [
            "landmark_old_center_zero_stone", "landmark_old_center_clock_tower"
        ])
        stone, clock = [by_id[mark] for mark in self.data["related_landmark_ids"]]
        self.assertEqual((stone["region"], clock["region"]), ("old_center", "old_center"))
        self.assertEqual(clock["name"], {"en-US": "Old Commerce Clock Bench",
                                         "pt-BR": "Referência do Relógio do Comércio"})
        self.assertIn("Clock Tower", self.data["article"]["example"]["en-US"])
        self.assertIn("Torre do Relógio", self.data["article"]["example"]["pt-BR"])
