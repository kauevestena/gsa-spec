"""Numeric checks for the original HIST-05 reference geometry only."""

import json
import math
import unittest
from pathlib import Path


class BusOriginalLayoutTest(unittest.TestCase):
    def test_source_geometry_and_inclusive_lane_edges(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-layout/0.1.0/layout.json"
        row = json.loads(path.read_text())
        self.assertEqual(row["suite"], "hist-05-original-layout/0.1.0")
        self.assertEqual(row["mission"], "HIST-05")
        self.assertEqual(row["area"], "port_waterfront_bus_corridor")
        half = row["lane_half_width_m"]
        self.assertEqual(half, 2.25)
        legs = row["legs_enu_m"]
        self.assertEqual([(v["id"], v["start"], v["end"]) for v in legs], [
            ("port", [500900, 7401130, 100], [500900, 7400900, 100]),
            ("waterfront", [500900, 7400900, 100], [501130, 7400900, 100]),
        ])
        self.assertEqual(sum(math.dist(v["start"], v["end"]) for v in legs), 460)

        def contains(point):
            return any(all(min(v["start"][i], v["end"][i]) - half <= point[i]
                           <= max(v["start"][i], v["end"][i]) + half for i in (0, 1)) for v in legs)

        signs = row["stop_signs"]
        self.assertEqual(len(signs), 6)
        self.assertEqual([v["id"] for v in signs], [
            f"bus_stop_{region}_{i:02d}" for region in ("port", "waterfront") for i in (1, 2, 3)
        ])
        for i, sign in enumerate(signs):
            index = i % 3
            if i < 3:
                self.assertEqual(sign["region"], "port")
                self.assertEqual(sign["center_enu_m"], [500900 + 6, 7401030 + 40 * index, 102])
            else:
                self.assertEqual(sign["region"], "waterfront")
                self.assertEqual(sign["center_enu_m"], [501030 + 40 * index, 7400900 + 6, 102])
            self.assertFalse(contains(sign["center_enu_m"]))
        self.assertEqual(len(row["horizontal_probes"]), 12)
        self.assertEqual(len({probe["id"] for probe in row["horizontal_probes"]}), 12)
        for probe in row["horizontal_probes"]:
            with self.subTest(probe=probe["id"]):
                self.assertEqual(contains(probe["point_enu_m"]), probe["in_lane"])


if __name__ == "__main__":
    unittest.main()
