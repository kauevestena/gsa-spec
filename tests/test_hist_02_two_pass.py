import json
from math import atan2, degrees, dist
from pathlib import Path
import unittest


class Hist02TwoPass(unittest.TestCase):
    def test_portable_route_preserves_original_platform_offsets(self):
        fixture = Path(__file__).resolve().parents[1] / "fixtures/hist-02-two-pass/passes.json"
        route = json.loads(fixture.read_text(encoding="utf-8"))
        layout = json.loads((fixture.parent / route["target_layout"]).read_text(encoding="utf-8"))
        self.assertEqual(route["source_revision"], layout["source"]["revision"])
        self.assertEqual(route["contract_id"], "contract_hist_02")
        self.assertEqual(route["platform"], "handcart")
        self.assertEqual(route["original_final_absolute_rmse_sample_count"], 12)
        west, east = route["visits"]
        self.assertEqual(west["platform_offset_enu_m"], [-1.5, -5, 0])
        self.assertEqual(east["platform_offset_enu_m"], [1.5, -5, 0])
        self.assertEqual([p["next_stage"] for p in route["visits"]], ["protected_review"] * 2)
        self.assertEqual([p["original_witness"] for p in route["visits"]],
                         ["needs_parallax", "approved_after_both_passes"])
        for target in layout["targets"]:
            with self.subTest(id=target["id"]):
                xyz = target["position_enu_m"]
                first, second = [
                    [component + offset for component, offset in zip(xyz, visit["platform_offset_enu_m"])]
                    for visit in route["visits"]
                ]
                self.assertEqual(dist(first, second), 3)
                self.assertEqual(first[1:], [7400020, 100])
                self.assertEqual(second[1:], [7400020, 100])
                yaw_w = atan2(xyz[1] - first[1], xyz[0] - first[0])
                yaw_e = atan2(xyz[1] - second[1], xyz[0] - second[0])
                # Horizontal headings only, not camera parallax or an acceptance check.
                self.assertAlmostEqual(degrees(yaw_e - yaw_w), 33.39848846799)
