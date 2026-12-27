import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-city-camera-environment/0.1.0/cases.json"


class OriginalCityCameraEnvironmentTest(unittest.TestCase):
    def test_pinned_sources(self):
        data = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "babe171a62490d7e338d924fbfa574ca68148340")
        self.assertEqual(data["source"]["city_blob"], "5e888a02d18e9a2795c3b68ca8f1baaa5a8c238a")
        self.assertEqual(data["source"]["weather_blob"], "b8ddd7fa7604b714db91495254523856f0dbb151")
        self.assertEqual(data["source"]["quality_blob"], "c640507953599f75001fc6b872a81d23f2bc0f90")
        self.assertEqual(data["source"]["panorama_blob"], "f296589ffaec0a80a5a64ecbe48c593b2e480bf1")
        self.assertEqual(data["source"]["bus_capture_blob"], "a0730053e03841fadd3fe33bf56fc6a6042f24d2")
        self.assertEqual(data["source"]["profile_blob"], "f784bedfdaca081644c11ba1ccf0de1f366a9b63")
        self.assertEqual(data["constants"], dict(default_sun_angle_radians=math.pi/3,
            default_base_clipping_fraction=.02, default_base_obstruction_fraction=0,
            rain_stopped_fraction=.12, rain_fraction_per_mps=.04, rain_fraction_cap=.4,
            max_lens_obstruction_fraction=.2))

    def test_original_city_shutter_obstruction(self):
        data = json.loads(CASES.read_text(encoding="utf-8"))
        failed = []
        for row in data["cases"]:
            with self.subTest(case=row["id"]):
                self.assertTrue(0 <= row["rain_intensity"] <= 1)
                self.assertTrue(0 <= row["persistent_obstruction_fraction"] <= 1)
                rain = row["rain_intensity"] * min(.4, .12 + .04 * abs(row["speed_mps"])) if row["is_raining"] else 0
                effective = min(1, max(0, row["persistent_obstruction_fraction"]) + rain)
                actual = dict(is_night=row["is_night"], sun_angle_radians=math.pi/3,
                    base_clipping_fraction=.02, base_obstruction_fraction=0,
                    transient_rain_obstruction_fraction=rain, effective_obstruction_fraction=effective,
                    lens_obstruction_exceeded=effective > .2)
                expected = row["expected"]
                self.assertEqual(set(actual), set(expected))
                for key, value in actual.items():
                    if isinstance(value, bool):
                        self.assertIs(expected[key], value)
                    else:
                        self.assertAlmostEqual(expected[key], value, places=12)
                if actual["lens_obstruction_exceeded"]:
                    failed.append(row["id"])
        self.assertEqual(len(data["cases"]), 14)
        self.assertEqual(failed, ["dry_paint_moving", "full_rain_just_over",
            "full_rain_cap_exact", "full_rain_cap_reverse", "weather_plus_paint", "total_clamp"])


if __name__ == "__main__":
    unittest.main()
