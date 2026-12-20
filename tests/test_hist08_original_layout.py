"""Geometry only: original HIST-08 lane is neither the full road nor the filter crop."""

import json
import unittest
from pathlib import Path


class RainOriginalLayoutTest(unittest.TestCase):
    def test_original_lane_edges_and_reference_marks(self):
        repo = Path(__file__).resolve().parents[1]
        data = json.loads((repo / "fixtures/hist-08-original-layout/0.1.0/layout.json").read_text())
        self.assertEqual((data["suite"], data["mission"], data["area"], data["surface"]), (
            "hist-08-original-layout/0.1.0", "HIST-08", "waterfront_rain_avenue", "rain_avenue",
        ))
        start, end = data["centerline_enu_m"]
        self.assertEqual(start, [501350, 7400836, 99.65])
        self.assertEqual(end, [501650, 7400836, 99.65])
        extension = data["approach_extension_each_end_m"]
        width = data["survey_lane_half_width_m"]
        bottom, top = data["survey_lane_open_height_m"]
        left, right = start[0] - extension, end[0] + extension
        self.assertEqual((end[0] - start[0], extension, right - left), (300, 8, 316))
        self.assertEqual((width * 2, bottom, top, data["road_surface_width_m"]), (4, 98, 103, 13.5))

        def in_lane(point):
            east, north, up = point
            return left <= east <= right and abs(north - start[1]) <= width and bottom < up < top

        pads = data["upload_pads_enu_m"]
        self.assertEqual(pads, [[start[0] + east, start[1], 100] for east in (-8, 100, 200, 308)])
        self.assertTrue(all(in_lane(point) for point in pads))
        panels = data["check_panels"]
        self.assertEqual(len(panels), 3)
        for i, (panel, height) in enumerate(zip(panels, (0.04, 0.08, 0.12))):
            self.assertEqual(panel["id"], f"RainCheckPanel{i}")
            self.assertEqual(panel["height_above_road_m"], height)
            point = panel["center_top_enu_m"]
            self.assertEqual(point[:2], [start[0] + 50 + 100 * i, start[1]])
            self.assertAlmostEqual(point[2] - start[2], height, places=10)
            self.assertTrue(in_lane(point))

        probes = data["lane_probes"]
        self.assertEqual(len(probes), 16)
        self.assertEqual(len({probe["id"] for probe in probes}), 16)
        for probe in probes:
            with self.subTest(probe=probe["id"]):
                self.assertEqual(in_lane(probe["point_enu_m"]), probe["in_lane"])


if __name__ == "__main__":
    unittest.main()
