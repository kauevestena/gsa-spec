import json
import math
from pathlib import Path
import unittest


class Hist02DrainageLayout(unittest.TestCase):
    def test_pinned_layout_preserves_route_distances_and_area(self):
        p = Path(__file__).resolve().parents[1] / "fixtures/hist-02-drainage-layout/layout.json"
        layout = json.loads(p.read_text(encoding="utf-8"))
        self.assertEqual(layout["units"], "m")
        self.assertEqual(layout["source"]["region"], "old_center")
        self.assertEqual(layout["source"]["area"], "commerce_street_drainage")
        self.assertEqual(layout["source"]["revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(layout["origin_enu_m"], [500020, 7400025, 100])
        targets = layout["targets"]
        self.assertEqual([x["id"] for x in targets], [f"manhole_{i:02d}" for i in range(1, 13)])
        origin = layout["origin_enu_m"]
        polygon = layout["area_enu_m"]
        self.assertEqual(polygon, [[500010, 7400010], [500230, 7400010], [500230, 7400050], [500010, 7400050]])
        for i, t in enumerate(targets):
            with self.subTest(t=t["id"]):
                self.assertEqual(t["position_enu_m"], [500020 + 15 * i, 7400025, 100])
                local = [p - q for p, q in zip(t["position_enu_m"], origin)]
                self.assertEqual(t["position_local_enu_m"], local)
                self.assertEqual(local, [15 * i, 0, 0])
                self.assertTrue(500010 < t["position_enu_m"][0] < 500230)
                self.assertTrue(7400010 < t["position_enu_m"][1] < 7400050)
        self.assertEqual(math.dist(targets[0]["position_local_enu_m"], targets[-1]["position_local_enu_m"]), 165)
