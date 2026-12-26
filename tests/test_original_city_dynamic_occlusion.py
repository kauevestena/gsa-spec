import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-city-dynamic-occlusion/0.1.0/cases.json"


def ray_box(origin, direction, center, size, parallel_epsilon):
    lo, hi = 0.0, math.inf
    for o, d, c, s in zip(origin, direction, center, size):
        low, high = c-s/2, c+s/2
        if abs(d) < parallel_epsilon:
            if not low <= o <= high:
                return None
            continue
        a, b = sorted(((low-o)/d, (high-o)/d))
        lo, hi = max(lo, a), min(hi, b)
        if lo > hi:
            return None
    return lo


def dynamic_occluded(case, rules):
    origin = case["origin_enu_m"]
    delta = [b-a for a, b in zip(origin, case["endpoint_enu_m"])]
    length = math.sqrt(sum(d*d for d in delta))
    if length <= rules["min_ray_length_m"]:
        return False
    direction = [d/length for d in delta]
    volumes = [(p, rules["commerce_car_size_enu_m"], rules["commerce_car_center_height_m"])
               for p in case["commerce_car_positions_enu_m"]]
    if case["active_marathon_center_enu_m"] is not None:
        volumes.append((case["active_marathon_center_enu_m"], rules["marathon_size_enu_m"],
                        rules["marathon_center_height_m"]))
    for position, size, height in volumes:
        center = [position[0], position[1], position[2]+height]
        hit = ray_box(origin, direction, center, size, rules["parallel_unit_direction_epsilon"])
        if hit is not None and rules["strict_start_margin_m"] < hit < length-rules["strict_endpoint_margin_m"]:
            return True
    return False


class OriginalCityDynamicOcclusionTest(unittest.TestCase):
    def test_source_pin(self):
        data = json.loads(CASES.read_text())
        self.assertEqual(data["scope"], "original_city_dynamic_aabb_prepared_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(data["source"]["adapter"]["blob"], "6ef3d9ba2f79de51e7251a9f55fafad3563c73f2")
        self.assertEqual(data["source"]["ray_box"]["blob"], "2ab490d49625c645aa7c3e0a3e42d9f53468df3a")
        self.assertEqual(data["rules"], dict(
            min_ray_length_m=.0001, strict_start_margin_m=.1, strict_endpoint_margin_m=.1,
            parallel_unit_direction_epsilon=1e-12, commerce_car_size_enu_m=[4,1.9,1.55],
            commerce_car_center_height_m=.8, marathon_size_enu_m=[3.2,3.2,1.8],
            marathon_center_height_m=.9))

    def test_prepared_dynamic_boxes(self):
        data = json.loads(CASES.read_text())
        blocked = []
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                result = dynamic_occluded(case, data["rules"])
                self.assertEqual(result, case["expected_occluded"])
                if result:
                    blocked.append(case["id"])
        self.assertEqual(len(data["cases"]), 16)
        self.assertEqual(blocked, ["car_middle", "parallel_inside_car_width", "start_11cm",
                                  "endpoint_11cm", "through_car_top", "active_marathon",
                                  "second_car_blocks", "diagonal_car"])
