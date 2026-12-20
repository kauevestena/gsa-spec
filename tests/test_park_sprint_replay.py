"""Replay the original Park Sprint reducer on prepared, scripted physics steps."""

import json
import math
from pathlib import Path
import unittest


class Run:
    def __init__(self, rules):
        self.rules = rules
        self.summary = dict(state="ready", seconds=0, gate=0, samples=0, stable=0, medal="none")
        self.mode = None

    def step(self, dt, old, end, mode, pitch=0, roll=0, fled=False):
        r, s = self.rules, self.summary
        if s["state"] not in ("ready", "riding"):
            return
        gx, gy = r["gates"][s["gate"]]
        crosses = old[0] < gx <= end[0]
        fraction = (gx - old[0]) / (end[0] - old[0]) if crosses else 0
        inside = crosses and abs(old[1] + (end[1] - old[1]) * fraction - gy) <= r["gate_half_width_m"]
        if s["state"] == "ready":
            if not inside or mode not in r["speed_m_s"] or fled:
                return
            self.mode = mode
            s["state"] = "riding"
            s["gate"] += 1
            dt *= 1 - fraction
        else:
            if mode != self.mode or fled:
                s["state"] = "lost_partner"
                return
            if abs(end[1]) > r["max_north_deviation_m"] or end[0] < r["retreat_limit_east_m"]:
                s["state"] = "left_course"
                return
            if crosses and not inside:
                s["state"] = "missed_gate"
                return
            if inside:
                s["gate"] += 1
                if s["gate"] == len(r["gates"]):
                    dt *= fraction
        s["seconds"] += dt
        if dt > 0:
            s["samples"] += 1
            s["stable"] += max(abs(pitch), abs(roll)) <= r["allowed_head_axis_deg"]
        if s["gate"] != len(r["gates"]):
            return
        if s["stable"] / s["samples"] < r["min_stable_fraction"]:
            s["state"] = "unsteady"
            return
        s["state"] = "finished"
        cap = r["speed_m_s"][mode] * r["course_speed_multiplier"]
        course_distance = r["gates"][-1][0] - r["gates"][0][0]
        s["medal"] = next((
            medal for medal, factor in r["medal_factors"].items()
            if s["seconds"] <= math.ceil(course_distance / cap * factor)
        ), "bronze")


class ParkSprintReplayTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "fixtures/park-sprint-replay/0.1.0/cases.json"
        cls.fixture = json.loads(path.read_text())

    def test_interpolated_crossings_and_gate_position(self):
        f = self.fixture
        self.assertEqual(f["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        trace = f["crossing_trace"]
        run = Run(f)
        for n, step in enumerate(trace["steps"]):
            run.step(*step, trace["mode"])
            if n == 0:
                for key, value in trace["expected_after_first"].items():
                    self.assertEqual(run.summary[key], value, key)
        self.assertEqual(run.summary, trace["expected"])
        run.step(10, [203, -1.4], [210, -1.4], "bicycle", pitch=20)
        self.assertEqual(run.summary, trace["expected"])

    def test_stability_and_platform_medals(self):
        f = self.fixture
        for case in f["uniform_runs"]:
            with self.subTest(case=case["id"]):
                run = Run(f)
                position = f["gates"][0]
                run.step(2, [f["grid_east_m"], 0], position, case["mode"])
                self.assertEqual((run.summary["seconds"], run.summary["samples"]), (0, 0))
                n = 0
                divisions = case["steps_per_leg"]
                for start, end in zip(f["gates"], f["gates"][1:]):
                    for tick in range(1, divisions + 1):
                        next_point = (end if tick == divisions else
                                      [a + (b - a) * tick / divisions for a, b in zip(start, end)])
                        run.step(case["step_s"], position, next_point, case["mode"],
                                 pitch=5.0001 if n < case["unstable_steps"] else 5, roll=-5)
                        position = next_point
                        n += 1
                for key in ("seconds", "stable", "state", "medal"):
                    self.assertEqual(run.summary[key], case[key], key)
                self.assertEqual(run.summary["samples"], n)

    def test_terminations_keep_untimed_step_and_no_medal(self):
        f = self.fixture
        for case in f["after_start"]:
            with self.subTest(case=case["id"]):
                run = Run(f)
                run.step(2, [f["grid_east_m"], 0], [0, 0], "bicycle")
                run.step(0.1, [0, 0], case["to"], case["mode"], fled=case["fled"])
                self.assertEqual(run.summary, dict(state=case["state"], seconds=0, gate=1,
                                                   samples=0, stable=0, medal="none"))
