"""Check the didactic range/angle witness without changing frozen gates."""
import json
import math
from pathlib import Path
import unittest

from test_hist05_stop_ray_range import reconstruct

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/hist-05-pair-range-lesson/0.1.0/cases.json"


def ray(shot, *, perturbed=True):
    r = shot["range_m"]
    a = math.radians(shot["bearing_deg"])
    e = math.radians(shot["pointing_perturbation_deg"]) if perturbed else 0
    return {"origin": [r * math.sin(a), -r * math.cos(a), 0],
            "direction": [-math.sin(a + e), math.cos(a + e), 0]}


class Hist05PairRangeLesson(unittest.TestCase):
    def test_synthetic_lesson_distinguishes_eligibility_and_accuracy(self):
        case = json.loads(FIXTURE.read_text())
        self.assertEqual(case["scope"], "synthetic_held_out_target_pair_comparison_not_mission_gate_or_pair_ranking")
        self.assertEqual(case["minimum_acute_angle_deg"], 5)
        self.assertEqual(case["maximum_forward_ray_distance_m"], 250)
        truth = case["truth_enu_m"]
        shots = {shot["id"]: shot for shot in case["shots"]}
        self.assertEqual(len(shots), 3)
        self.assertTrue(all(abs(shot["pointing_perturbation_deg"]) == 0.1 for shot in shots.values()))
        seen = set()
        for pair in case["pairs"]:
            with self.subTest(pair=pair["ids"]):
                a, b = (shots[i] for i in pair["ids"])
                key = tuple(pair["ids"])
                self.assertNotIn(key, seen)
                seen.add(key)
                ideal = reconstruct([ray(a, perturbed=False), ray(b, perturbed=False)], 250)
                self.assertLess(math.dist(ideal["enu_m"], truth), 1e-9)
                rays = [ray(a), ray(b)]
                result = reconstruct(rays, 250)
                reverse = reconstruct(rays[::-1], 250)
                self.assertNotIn("reason", result)
                self.assertNotIn("reason", reverse)
                angle = math.degrees(math.acos(abs(sum(x*y for x,y in zip(rays[0]["direction"], rays[1]["direction"])))))
                self.assertAlmostEqual(angle, pair["acute_angle_deg"], places=9)
                self.assertGreaterEqual(angle, 5)
                for estimated, expected in zip(result["enu_m"], pair["estimated_enu_m"]):
                    self.assertAlmostEqual(estimated, expected, places=9)
                self.assertLess(math.dist(result["enu_m"], reverse["enu_m"]), 1e-9)
                self.assertAlmostEqual(result["ray_separation_m"], 0, places=9)
                error = math.dist(result["enu_m"], truth)
                self.assertAlmostEqual(error, pair["held_out_error_m"], places=9)
        self.assertEqual(seen, {("A", "B"), ("A", "C"), ("B", "C")})
        widest = max(case["pairs"], key=lambda p: p["acute_angle_deg"])
        narrowest = min(case["pairs"], key=lambda p: p["acute_angle_deg"])
        self.assertGreater(widest["held_out_error_m"], 2 * narrowest["held_out_error_m"])
