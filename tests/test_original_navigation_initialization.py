import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class OriginalNavigationInitialization(unittest.TestCase):
    def test_measured_heading_and_two_fixes_initialize_without_rtk(self):
        path = ROOT / "fixtures/original-navigation-initialization/0.1.0/cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(fixture["scope"], "original_city_navigation_initialization_not_shared_rtk_or_mission")
        self.assertEqual(fixture["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(fixture["earlier_fix_age_limit_ms"], 1000)
        cases = fixture["cases"]
        self.assertEqual([row["id"] for row in cases], [
            "one-fix-is-not-velocity",
            "fresh-fixes-without-current-heading",
            "one-second-earlier-fix-is-eligible",
            "older-than-one-second-is-not-eligible",
        ])
        self.assertEqual([row["status"] for row in cases],
                         ["waiting_velocity", "waiting_heading", "running", "waiting_velocity"])
        self.assertEqual([row["earlier_fix"]["time_ms"] if row["earlier_fix"] else None for row in cases],
                         [None, 200, 200, 190])
        self.assertEqual([row["heading_time_ms"] for row in cases], [1200, None, 1200, 1200])
        for row in cases:
            with self.subTest(case=row["id"]):
                current = row["current_fix"]
                self.assertEqual(current, {"time_ms": 1200, "enu_m": [103, 201, 5]})
                prior = row["earlier_fix"]
                if prior is not None:
                    self.assertEqual(prior["enu_m"], [100, 200, 5])
                dt = current["time_ms"] - prior["time_ms"] if prior else 0
                if row["heading_time_ms"] != current["time_ms"]:
                    status, velocity = "waiting_heading", None
                elif not 0 < dt <= fixture["earlier_fix_age_limit_ms"]:
                    status, velocity = "waiting_velocity", None
                else:
                    status = "running"
                    velocity = [1000 * (now - old) / dt for now, old in zip(current["enu_m"], prior["enu_m"])]
                self.assertEqual((status, velocity), (row["status"], row["velocity_enu_mps"]))
        self.assertEqual(cases[2]["velocity_enu_mps"], [3, 1, 0])
