"""Prepared controls on the original flat Park Sprint bicycle.

No engine input events, collision, camera, weather change, or career saves are
simulated here. ENU and time follow the original game equations.
"""

import json
import math
from pathlib import Path
import unittest

from test_park_sprint_replay import Run


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
REPLAY = json.loads((FIXTURES / "park-sprint-replay/0.1.0/cases.json").read_text())
DT = 1 / 60
BIKE = (6.0, 6.0, 10.0, 2.8)
MULTIPLIER = 1.9


def step(body, controls, dt, surface_grip):
    """Port of the contact-free, flat branch of LocomotionSimulator.Step."""
    east, north, heading, speed = body
    throttle, brake, steer = controls
    cap, accel, decel, turn = BIKE
    authority = 0.45 + 0.55 * min(1, abs(speed) / 0.5)
    heading = (heading + steer * turn * surface_grip * authority * dt + math.pi) % math.tau - math.pi
    if brake > 0:
        speed = math.copysign(max(0, abs(speed) - decel * MULTIPLIER * surface_grip * brake * dt), speed)
    elif abs(throttle) > 1e-6:
        speed = max(-cap * MULTIPLIER / 2, min(cap * MULTIPLIER,
                    speed + accel * MULTIPLIER * surface_grip * throttle * dt))
    else:
        speed = math.copysign(max(0, abs(speed) - decel * MULTIPLIER * 0.45 * dt), speed)
    return (east + math.cos(heading) * speed * dt, north + math.sin(heading) * speed * dt,
            heading, speed)


def drive_tick(run, body, bank, controls):
    updated = step(body, controls, DT, 1.0)
    speed = updated[3]
    if run.summary["state"] == "riding":
        yaw_rate = math.remainder(updated[2] - body[2], math.tau) / DT
        lean = math.atan(speed * yaw_rate / 9.80665)
        bank += (lean - bank) * -math.expm1(-DT / 0.085)
    else:
        bank = max(-0.14, min(0.14, controls[2] * abs(speed) * 0.03))
    pitch = max(-0.14, min(0.14, (body[3] - speed) * 0.04))
    # This closed, dry control-only fixture starts calm, without encounters.
    residual = tuple(v - max(-math.pi / 4, min(math.pi / 4, v)) for v in (pitch, bank))
    run.step(DT, body[:2], updated[:2], "bicycle", *map(math.degrees, residual))
    return updated, bank


class ParkSprintControlsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((FIXTURES / "park-sprint-controls/0.1.0/cases.json").read_text())

    def test_finite_prepared_control_samples(self):
        self.assertEqual(self.fixture["suite"], "park-sprint-controls/0.1.0")
        self.assertEqual(self.fixture["source_revision"], REPLAY["source_revision"])
        for row in self.fixture["ticks"]:
            with self.subTest(row["id"]):
                result = step(row["initial"], row["controls"], row["dt_s"], row["grip"])
                for actual, expected in zip(result, row["expected"], strict=True):
                    self.assertAlmostEqual(actual, expected, places=10)

    def test_digital_controls_drive_the_existing_swept_scorer(self):
        traces = self.fixture["traces"]
        self.assertEqual({t["outcome"]["state"] for t in traces}, {"finished", "missed_gate"})
        for trace in traces:
            with self.subTest(trace["id"]):
                run = Run(REPLAY)
                body, bank = (REPLAY["grid_east_m"], 0, 0, 0), 0
                gates = []
                tick = 0
                for count, *controls in trace["inputs"]:
                    self.assertGreater(count, 0)
                    self.assertTrue(all(c in [-1, 0, 1] for c in controls))
                    for _ in range(count):
                        if run.summary["state"] not in ("ready", "riding"):
                            self.fail("Control witness continued past the terminal physics tick")
                        old_gate = run.summary["gate"]
                        body, bank = drive_tick(run, body, bank, controls)
                        tick += 1
                        if old_gate != run.summary["gate"]:
                            target = REPLAY["gates"][old_gate]
                            self.assertLessEqual(abs(body[1] - target[1]), 2.2)
                            gates.append(tick)
                self.assertEqual(gates, trace["crossing_ticks"])
                for key, expected in trace["outcome"].items():
                    if key == "seconds":
                        self.assertAlmostEqual(run.summary[key], expected, places=9)
                    else:
                        self.assertEqual(run.summary[key], expected, key)
                for actual, expected in zip(body, trace["end_pose"], strict=True):
                    self.assertAlmostEqual(actual, expected, places=9)
