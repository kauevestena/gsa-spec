import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-city-camera-occlusion/0.1.0/cases.json"


class OriginalCityCameraOcclusionTest(unittest.TestCase):
    def test_source_pin(self):
        data = json.loads(CASES.read_text())
        self.assertEqual(data["scope"], "original_city_callback_prepared_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(data["source"]["implementation_blob"], "5e888a02d18e9a2795c3b68ca8f1baaa5a8c238a")
        self.assertEqual(data["rules"], {"near_zero_squared_m2": 1e-8, "endpoint_margin_m": .01})

    def test_ordered_original_callback(self):
        data = json.loads(CASES.read_text())
        blocked = []
        for c in data["cases"]:
            with self.subTest(case=c["id"]):
                length, hit = c["ray_length_m"], c["hit_distance_m"]
                if c["commerce_car_blocks"] and not c["city_save_smoke"]:
                    actual = True
                elif length * length < data["rules"]["near_zero_squared_m2"]:
                    actual = False
                elif hit is None or c["hit_is_requested_target"]:
                    actual = False
                else:
                    actual = hit < length - data["rules"]["endpoint_margin_m"]
                self.assertEqual(actual, c["expected_occluded"])
                if actual:
                    blocked.append(c["id"])
        self.assertEqual(len(data["cases"]), 10)
        self.assertEqual(blocked, ["commerce_first", "unrelated_11mm_before",
                                   "non_target_near_origin", "target_with_commerce"])
