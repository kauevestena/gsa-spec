import json
import math
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-sky-dgnss/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalDgnssVisibilityReferenceTest(unittest.TestCase):
    def test_archive_is_bilingual_and_read_only(self):
        self.assertEqual(CATALOG["id"], "geopedia.gnss_dgnss")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [386, 396])
        fields = CATALOG["article"]
        self.assertEqual(set(fields), {"title", "example", "unit_effect", "model_limit"})
        for text in fields.values():
            self.assertEqual(set(text), {"en-US", "pt-BR"})
            self.assertTrue(all(value.strip() for value in text.values()))

    def test_horizontal_sigma_does_not_remove_local_multipath(self):
        ex = CATALOG["teaching_example"]
        self.assertEqual(ex["scope"], "original_DGNSS_component_sigma_and_window_only")
        baseline = math.hypot(ex["rover_east_m"] - ex["base_east_m"], ex["north_separation_m"])
        self.assertGreater(ex["up_separation_m"], 0.0)
        self.assertEqual(baseline, ex["horizontal_baseline_m"])
        self.assertAlmostEqual(baseline / 1000 * ex["decorrelation_sigma_m_per_km"], 0.06)
        self.assertAlmostEqual(ex["per_component_decorrelation_sigma_m"], 0.06)
        uncorrected = ex["common_error_e_m"] + ex["local_rover_multipath_e_m"]
        self.assertAlmostEqual(uncorrected - ex["common_error_e_m"], ex["corrected_e_error_with_zero_residual_draw_m"])
        start, end = ex["window_s"]
        cases = ex["window_cases"]
        self.assertEqual([p["epoch_s"] for p in cases], [start - 0.01, start, end, end + 0.01])
        self.assertEqual([p["in_window"] for p in cases], [False, True, True, False])
        for sample in cases:
            self.assertEqual(start <= sample["epoch_s"] <= end, sample["in_window"])
