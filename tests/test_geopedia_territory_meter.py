import json
import unittest
from bisect import bisect_right
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-territory-meter/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalTerritoryMeterTest(unittest.TestCase):
    def test_archive_is_bilingual_and_read_only(self):
        self.assertEqual(CATALOG["id"], "geopedia.territory_attention")
        self.assertEqual(CATALOG["scope"], "original_read_only_meter_reference")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [1490, 1500])
        fields = CATALOG["article"]
        self.assertEqual(set(fields), {"title", "example", "unit_effect", "model_limit"})
        for text in fields.values():
            self.assertEqual(set(text), {"en-US", "pt-BR"})
            self.assertTrue(all(value.strip() for value in text.values()))

    def test_display_boundaries_do_not_imply_an_interruption(self):
        example = CATALOG["teaching_example"]
        self.assertEqual(example["scope"], "original_display_vs_pending_activity_only")
        boundaries = example["level_boundaries"]
        self.assertEqual(boundaries, [20, 40, 60, 80, 100])
        cases = example["meter_cases"]
        self.assertEqual(len(cases), 10)
        for i, boundary in enumerate(boundaries):
            below, exact = cases[2 * i:2 * i + 2]
            self.assertAlmostEqual(below["score"], boundary - 0.01)
            self.assertEqual(exact["score"], boundary)
            self.assertEqual(below["level"], bisect_right(boundaries, below["score"]))
            self.assertEqual(exact["level"], bisect_right(boundaries, exact["score"]))
        normal, calm = example["calm_pair"]
        self.assertFalse(normal["calm"])
        self.assertTrue(calm["calm"])
        self.assertEqual((normal["recorded_score"], normal["displayed_level"]), (60, 3))
        self.assertEqual(normal["recorded_score"], calm["recorded_score"])
        self.assertEqual(normal["displayed_level"], calm["displayed_level"])
        self.assertEqual(normal["interruption"], "undetermined_from_the_meter")
        self.assertEqual(calm["interruption"], "suppressed")
