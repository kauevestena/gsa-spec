"""Check original raw station reduction and Office repeat in one composed witness."""

import json
import math
import unittest
from pathlib import Path

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


class RawToOfficeTest(unittest.TestCase):
    def test_serra_raw_shots_to_unchanged_cadastre(self):
        folder = FIXTURES / "hist-09-raw-to-office/0.1.0"
        inputs = json.loads((folder / "inputs.json").read_text())
        expectations = json.loads((folder / "expected.json").read_text())
        original = json.loads((FIXTURES / "hist-09-original-layout/0.1.0/layout.json").read_text())
        self.assertEqual(inputs["suite"], expectations["suite"])
        self.assertEqual(inputs["layout"], original["suite"])
        self.assertEqual(len(inputs["cases"]), 5)
        self.assertEqual([v["id"] for v in inputs["cases"]], [v["id"] for v in expectations["cases"]])
        site = next(row for row in original["sites"] if row["id"] == inputs["monument_id"])
        published = tuple(site["published_prism_enu_m"])
        stations = (site["station_a_ground_enu_m"], site["station_b_ground_enu_m"])
        for case, expected in zip(inputs["cases"], expectations["cases"]):
            with self.subTest(case=case["id"]):
                latest = {}
                for raw in case["shots"]:
                    slot, tick = raw["station_index"], raw["physics_tick"]
                    self.assertIn(slot, (0, 1))
                    self.assertGreater(tick, 0)
                    self.assertGreaterEqual(raw["timestamp_s"], 0)
                    self.assertTrue(all(math.isfinite(v) for v in raw.values()))
                    slope, az, el = raw["slope_m"], raw["azimuth_rad"], raw["elevation_rad"]
                    self.assertTrue(0 < slope <= 30 and abs(az) <= math.pi and abs(el) <= math.pi / 2)
                    if slot not in latest or tick > latest[slot][0]:
                        horizontal = slope * math.cos(el)
                        e, n, u = stations[slot]
                        latest[slot] = (tick, (
                            e + horizontal * math.cos(az),
                            n + horizontal * math.sin(az),
                            u + 1.45 + slope * math.sin(el),
                        ))
                if len(latest) < 2:
                    self.assertIsNone(expected["mean_enu_m"])
                    self.assertIsNone(expected["repeat_3d_m"])
                    self.assertIsNone(expected["horizontal_offset_m"])
                    self.assertFalse(expected["resolved"])
                    self.assertFalse(expected["displaced"])
                    continue
                a, b = latest[0][1], latest[1][1]
                mean = tuple((x + y) / 2 for x, y in zip(a, b))
                repeat = math.dist(a, b)
                horizontal = math.dist(mean[:2], published[:2])
                for observed, target in zip(mean, expected["mean_enu_m"]):
                    self.assertAlmostEqual(observed, target, delta=1e-6)
                self.assertAlmostEqual(repeat, expected["repeat_3d_m"], delta=1e-6)
                self.assertAlmostEqual(horizontal, expected["horizontal_offset_m"], delta=1e-6)
                self.assertEqual(repeat <= 0.08, expected["resolved"])
                self.assertEqual(repeat <= 0.08 and horizontal >= 1.50, expected["displaced"])
                self.assertEqual(tuple(site["published_prism_enu_m"]), published)


if __name__ == "__main__":
    unittest.main()
