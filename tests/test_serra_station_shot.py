"""Verify the original HIST-09 single-shot reduction independently of the pair review."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-09-station-shot/0.1.0"


def reduce_station_shot(mark, stations, shot):
    index, tick, time = shot["station_index"], shot["physics_tick"], shot["timestamp_s"]
    slope, azimuth, elevation = (shot[k] for k in ("slope_m", "azimuth_rad", "elevation_rad"))
    if (shot["monument_id"] != mark or index not in (0, 1) or tick <= 0
            or not math.isfinite(time) or time < 0 or not 0 < slope <= 30
            or not -math.pi <= azimuth <= math.pi or not -math.pi / 2 <= elevation <= math.pi / 2):
        return None
    east, north, up = stations[index]
    horizontal = slope * math.cos(elevation)
    return [east + horizontal * math.cos(azimuth),
            north + horizontal * math.sin(azimuth),
            up + 1.45 + slope * math.sin(elevation)]


class SerraStationShot(unittest.TestCase):
    def test_original_station_shot_vectors(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf8"))
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf8"))
        self.assertEqual(inputs["suite"], "hist-09-station-shot/0.1.0")
        self.assertEqual(inputs["suite"], expected["suite"])
        cases = inputs["cases"]
        self.assertEqual(len(cases), 14)
        self.assertEqual({c["id"] for c in cases}, set(expected["point_enu_m"]))
        for case in cases:
            with self.subTest(case=case["id"]):
                reading = inputs["defaults"] | case["shot"]
                actual = reduce_station_shot(inputs["site_id"], inputs["station_ground_enu_m"], reading)
                reference = expected["point_enu_m"][case["id"]]
                if reference is None:
                    self.assertIsNone(actual)
                else:
                    self.assertEqual(len(actual), 3)
                    for got, want in zip(actual, reference):
                        self.assertLessEqual(abs(got - want), 1e-6)
