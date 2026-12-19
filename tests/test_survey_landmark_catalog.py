import json
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LandmarkCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "fixtures/survey-landmark-catalog/0.1.0/catalog.json"
        cls.catalog = json.loads(path.read_text(encoding="utf-8"))
        cls.rows = cls.catalog["landmarks"]

    def test_stable_original_id_and_region(self):
        expected = [
            ("landmark_old_center_zero_stone", "old_center"),
            ("landmark_old_center_clock_tower", "old_center"),
            ("landmark_port_customs_pillar", "porto"),
            ("landmark_port_lighthouse_bench", "porto"),
            ("landmark_waterfront_tide_gauge", "orla"),
            ("landmark_waterfront_promenade_obelisk", "orla"),
            ("landmark_hills_triangulation_beacon", "serra"),
            ("landmark_hills_viaduct_monolith", "serra"),
        ]
        self.assertEqual([(row["id"], row["region"]) for row in self.rows], expected)
        self.assertEqual(
            Counter(row["region"] for row in self.rows),
            {"old_center": 2, "porto": 2, "orla": 2, "serra": 2},
        )
        self.assertEqual(self.catalog["schema_version"], "0.1.0")
        self.assertEqual(self.catalog["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")

    def test_bilingual_names_match_gameplay_and_keep_zero_stone_alias(self):
        docs = (ROOT / "specs/gameplay.md").read_text(encoding="utf-8")
        for row in self.rows:
            self.assertEqual(set(row["name"]), {"en-US", "pt-BR"})
            for label in row["name"].values():
                self.assertIn(label, docs)
        self.assertEqual(self.rows[0]["name"]["en-US"], "Zero Stone of São Datum")
        self.assertEqual(self.rows[0]["original_collectible_name_en"], "São Datum Zero Stone")

    def test_context_does_not_encode_playable_data(self):
        self.assertEqual(set(self.catalog), {"schema_version", "scope", "source", "landmarks"})
        self.assertEqual(self.catalog["scope"], "survey_landmark_names_and_history")
        for row in self.rows:
            expected_keys = {"id", "region", "name"}
            if row["region"] == "old_center":
                expected_keys.add("historical_context")
                self.assertEqual(set(row["historical_context"]), {"en-US", "pt-BR"})
                self.assertTrue(all(text.strip() for text in row["historical_context"].values()))
            if row["id"] == "landmark_old_center_zero_stone":
                expected_keys.add("original_collectible_name_en")
            self.assertEqual(set(row), expected_keys)
