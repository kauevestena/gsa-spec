import json
from math import dist
from pathlib import Path
import unittest


class FinalePointViewTest(unittest.TestCase):
    def test_original_non_scientific_view_and_3d_refresh(self):
        f = Path(__file__).resolve().parents[1] / "fixtures/hist-11-postgame-point-view/0.1.0/cases.json"
        d = json.loads(f.read_text())
        self.assertEqual(d["suite"], "hist-11-postgame-point-view/0.1.0")
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["view"], {
            "half_width_m": 100, "spacing_m": 2.5, "refresh_distance_m": 30, "point_limit": 18000,
        })
        self.assertEqual(len(d["switch_cases"]), 5)
        self.assertEqual(len(d["refresh_cases"]), 5)
        for case in d["switch_cases"]:
            with self.subTest(case=case["id"]):
                enabled = case["requested"] and (case["hist11_completed"] or case["filter_unlocked"])
                self.assertEqual(case["visible"], [not enabled, enabled, not enabled and case["show_survey_cloud"]])
        for case in d["refresh_cases"]:
            with self.subTest(case=case["id"]):
                refresh = case["enabled"] and (
                    case["anchor_m"] is None or dist(case["anchor_m"], case["position_m"]) >= 30
                )
                self.assertEqual(case["refresh"], refresh)
        self.assertGreater(dist([0, 0, 100], [0, 24, 118]), 24)
