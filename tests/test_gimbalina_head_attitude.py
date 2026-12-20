import json
import math
from pathlib import Path
import unittest


def clamp(value, lo, hi):
    return min(max(value, lo), hi)


class GimbalinaHeadAttitudeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "fixtures/gimbalina-head-attitude/0.1.0/cases.json"
        cls.fixture = json.loads(path.read_text())

    def test_head_compensation_and_stress_phase_are_not_body_angle(self):
        self.assertEqual(self.fixture["suite"], "gimbalina-head-attitude/0.1.0")
        self.assertEqual(self.fixture["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.fixture["angles"], "radians")
        limit = math.radians(45)
        for case in self.fixture["attitude"]:
            with self.subTest(case=case["id"]):
                amp = math.radians(5) * max(0, (case["stress"] - 60) / 40)
                phase = (case["phase"] + math.tau * 4.5 * case["dt_s"]) % math.tau
                pitch, roll = case["body"]
                result = (
                    pitch - clamp(pitch, -limit, limit) + amp * math.sin(phase),
                    roll - clamp(roll, -limit, limit) + 0.7 * amp * math.cos(phase),
                )
                for measured, reference in zip(result, case["residual"]):
                    self.assertAlmostEqual(measured, reference, places=11)
                self.assertEqual(max(map(abs, result)) <= math.radians(5), case["steady"])

    def test_sprinting_bicycle_turn_and_regular_roll_are_separate(self):
        for case in self.fixture["bank"]:
            with self.subTest(case=case["id"]):
                roll = clamp(case["steer"] * abs(case["speed"]) * 0.03, -0.14, 0.14)
                if case["mode"] == "bicycle" and case["riding"]:
                    yaw_rate = math.remainder(case["heading"] - case["old_heading"], math.tau) / case["dt_s"]
                    target = math.atan(case["speed"] * yaw_rate / 9.80665)
                    old = case["old_bank"]
                    roll = old + (target - old) * -math.expm1(-case["dt_s"] / 0.085)
                self.assertAlmostEqual(roll, case["expected_roll"], places=11)
