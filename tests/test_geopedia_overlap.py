import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-overlap/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalOverlapReferenceTest(unittest.TestCase):
    def test_original_lesson_is_bilingual_and_read_only(self):
        self.assertEqual(CATALOG["id"], "geopedia.overlap")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [398, 408])
        self.assertEqual(set(CATALOG["article"]), {"title", "example", "unit_effect", "model_limit"})
        for field in CATALOG["article"].values():
            self.assertEqual(set(field), {"en-US", "pt-BR"})
            self.assertTrue(all(value.strip() for value in field.values()))

    def test_unequal_areas_and_zero_are_not_missing_geometry(self):
        ex = CATALOG["teaching_example"]
        self.assertEqual(ex["scope"], "synthetic_support_rectangles_not_mission_gate")
        self.assertEqual(ex["denominator"], "larger_footprint_area")
        self.assertEqual(ex["scooter_example_minimum"], 0.6)
        valid = []
        for case in ex["cases"]:
            a, b = case["first_m"], case["second_m"]
            if b is None:
                self.assertFalse(case["has_sufficient_geometry"])
                self.assertIsNone(case["reported_overlap"])
                self.assertFalse(case["meets_example_minimum"])
                continue
            area_a = (a[2] - a[0]) * (a[3] - a[1])
            area_b = (b[2] - b[0]) * (b[3] - b[1])
            intersection = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
            self.assertEqual(case["intersection_m2"], intersection)
            self.assertEqual(case["larger_footprint_m2"], max(area_a, area_b))
            self.assertGreater(area_a, area_b)
            self.assertTrue(case["has_sufficient_geometry"])
            self.assertAlmostEqual(case["reported_overlap"], intersection / max(area_a, area_b))
            self.assertEqual(case["meets_example_minimum"], case["reported_overlap"] >= ex["scooter_example_minimum"])
            valid.append(case["reported_overlap"])
        self.assertEqual(valid, [0.5, 0.0])
