import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-height-frame/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalHeightFrameReferenceTest(unittest.TestCase):
    def test_archives_exact_original_id_and_bilingual_fields(self):
        self.assertEqual(CATALOG["id"], "geopedia.height_frame")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [446, 468])
        self.assertEqual(set(CATALOG["articles"]), {"datum_projection", "heights"})
        for article in CATALOG["articles"].values():
            self.assertEqual(set(article), {"title", "example", "unit_effect", "model_limit"})
            for field in article.values():
                self.assertEqual(set(field), {"en-US", "pt-BR"})
                self.assertTrue(all(text.strip() for text in field.values()))

    def test_equal_up_offsets_do_not_imply_equal_orthometric_heights(self):
        sample = CATALOG["teaching_example"]
        self.assertEqual(sample["scope"], "existing_read_only_two_point_geoid_example")
        self.assertEqual(sample["frame_id"], "SAO_DATUM_LOCAL_V1")
        self.assertEqual(sample["origin_enu_m"], [500000, 7400000, 100])
        heights = []
        levels = []
        for case in sample["cases"]:
            offsets = [absolute - origin for absolute, origin in zip(case["absolute_enu_m"], sample["origin_enu_m"], strict=True)]
            self.assertEqual(offsets, case["expected_local_enu_m"])
            undulation = sample["geoid_at_origin_m"] + sample["geoid_east_slope"] * offsets[0] + sample["geoid_north_slope"] * offsets[1]
            self.assertAlmostEqual(undulation, case["geoid_undulation_m"])
            heights.append(case["absolute_enu_m"][2] - undulation)
            levels.append(offsets[2])
            self.assertAlmostEqual(heights[-1], case["expected_orthometric_m"])
        self.assertEqual(levels, [12.5, 12.5])
        self.assertAlmostEqual(heights[0] - heights[1], 0.200)
