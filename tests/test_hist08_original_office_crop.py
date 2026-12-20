"""Check independently classified lane/Office witnesses from the original Night of Rain."""
import json
import unittest
from pathlib import Path


class RainOriginalOfficeCropTest(unittest.TestCase):
    def test_support_is_not_the_driving_lane(self):
        fixtures = Path(__file__).resolve().parents[1] / "fixtures"
        crop = json.loads((fixtures / "hist-08-original-office-crop/0.1.0/support.json").read_text())
        layout = json.loads((fixtures / "hist-08-original-layout/0.1.0/layout.json").read_text())
        self.assertEqual(crop["suite"], "hist-08-original-office-crop/0.1.0")
        self.assertEqual(crop["mission"], layout["mission"])
        self.assertEqual(crop["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        start, end = layout["centerline_enu_m"]
        half_width = layout["survey_lane_half_width_m"]
        end_extra = layout["approach_extension_each_end_m"]
        floor, ceiling = layout["survey_lane_open_height_m"]
        west, east, north = start[0], end[0], start[1]
        self.assertEqual(crop["bounds_east_north_m"],
                         [[west, north - half_width], [east, north + half_width]])
        self.assertEqual((crop["road_up_m"], crop["elevation_tolerance_m"]), (start[2], 0.4))
        (min_e, min_n), (max_e, max_n) = crop["bounds_east_north_m"]
        witnesses = crop["probes"]
        self.assertEqual(len({w["id"] for w in witnesses}), 12)
        self.assertEqual(len(witnesses), 12)
        self.assertEqual([w["point_enu_m"] for w in witnesses[:2]],
                         [layout["upload_pads_enu_m"][0], layout["upload_pads_enu_m"][-1]])
        for w in witnesses:
            with self.subTest(probe=w["id"]):
                e, n, u = w["point_enu_m"]
                self.assertEqual(w["in_lane"], west - end_extra <= e <= east + end_extra
                                 and abs(n - north) <= half_width and floor < u < ceiling)
                self.assertEqual(w["in_office_crop"], min_e <= e <= max_e and min_n <= n <= max_n
                                 and abs(u - crop["road_up_m"]) <= crop["elevation_tolerance_m"])


if __name__ == "__main__":
    unittest.main()
