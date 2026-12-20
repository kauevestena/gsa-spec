from decimal import Decimal as D
import json
from pathlib import Path
import unittest


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def load(package, file):
    return json.loads((FIXTURES / package / "0.1.0" / file).read_text(), parse_float=D)


class TestOriginalCourseSurface(unittest.TestCase):
    def test_geometry_and_distinct_surface_lane_footprints(self):
        design = load("hist-08-original-course-surface", "surfaces.json")
        route = load("hist-08-original-layout", "layout.json")
        self.assertEqual(design["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual((design["mission"], design["surface_family"]), (route["mission"], route["surface"]))
        west, east = route["centerline_enu_m"]
        self.assertEqual(design["frame_origin_enu_m"], west)
        self.assertEqual(east[0] - west[0], 300)
        extension = route["approach_extension_each_end_m"]
        half = route["survey_lane_half_width_m"]
        lower, upper = route["survey_lane_open_height_m"]
        road, *panels = design["boxes"]
        self.assertEqual(road, {"id": "RainSurveyRoad", "min_offset_m": [-15, D("-6.75"), D("-0.20")],
                               "max_offset_m": [315, D("6.75"), 0]})
        self.assertEqual(road["max_offset_m"][1] - road["min_offset_m"][1], route["road_surface_width_m"])
        self.assertEqual(len(panels), len(route["check_panels"]))
        for surface, point in zip(panels, route["check_panels"]):
            lo, hi = surface["min_offset_m"], surface["max_offset_m"]
            self.assertEqual(surface["id"], point["id"])
            self.assertEqual((hi[0] - lo[0], hi[1] - lo[1], lo[2], hi[2]), (2, 2, 0, point["height_above_road_m"]))
            self.assertEqual([west[0] + (hi[0] + lo[0]) / 2, west[1] + (hi[1] + lo[1]) / 2, west[2] + hi[2]],
                             point["center_top_enu_m"])
        self.assertEqual(len(design["top_projection_probes"]), 12)
        for probe in design["top_projection_probes"]:
            with self.subTest(probe=probe["id"]):
                x, y = probe["east_north_offset_m"]
                visible = [b for b in design["boxes"] if b["min_offset_m"][0] <= x <= b["max_offset_m"][0]
                           and b["min_offset_m"][1] <= y <= b["max_offset_m"][1]]
                top = max(visible, key=lambda b: b["max_offset_m"][2], default=None)
                u = west[2] + top["max_offset_m"][2] if top else None
                in_lane = -extension <= x <= east[0] - west[0] + extension and abs(y) <= half and lower < u < upper if top else None
                self.assertEqual((top["id"] if top else None, u, in_lane),
                                 (probe["top_surface"], probe["top_up_m"], probe["in_lane_at_top"]))
