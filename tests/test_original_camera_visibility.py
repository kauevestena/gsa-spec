import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-camera-visibility/0.1.0/cases.json"


class OriginalCameraVisibilityTest(unittest.TestCase):
    def test_pinned_source(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "2ab490d49625c645aa7c3e0a3e42d9f53468df3a")
        self.assertEqual(d["source"]["profile_blob"], "f784bedfdaca081644c11ba1ccf0de1f366a9b63")
        self.assertEqual(d["source"]["tests_blob"], "250d6e3f90e8a129593762bf9a21da707070a1ac")
        p = d["profile"]
        self.assertEqual((p["range_m"], p["total_sample_rays"], p["required_unoccluded_rays"],
                          p["min_projected_dimension_px"], p["min_corner_depth_exclusive_m"]),
                         (100, 5, 3, 16, .05))

    def test_original_prepared_visibility_and_observation_boundary(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        accepted_ids = []
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                self.assertIn(c["unoccluded_visible_rays"], range(6))
                minimum = min(c["unclipped_width_px"], c["unclipped_height_px"])
                accepted = (
                    not c["ground"] and 0 < c["center_camera_depth_m"] <= 100
                    and c["center_projection_visible"] and c["unoccluded_visible_rays"] >= 3
                    and c["all_corners_depth_gt_005"] and minimum >= 16
                )
                self.assertEqual(c["expected"]["accepted"], accepted)
                observed = c["expected"]["observed_feature"]
                if not accepted:
                    self.assertIsNone(observed)
                    continue
                accepted_ids.append(c["id"])
                self.assertEqual(observed, {
                    "visible_sample_rays": c["unoccluded_visible_rays"], "total_sample_rays": 5,
                    "min_projected_dimension_px": minimum,
                    "requires_privacy_review": c["privacy_review"],
                })
                self.assertNotIn("center_camera_depth_m", observed)
        self.assertEqual(len(d["cases"]), 11)
        self.assertEqual(accepted_ids, ["minimum_pass", "privacy_pass", "range_boundary"])
