import json
import math
from pathlib import Path
import unittest


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def close_attempt(before, entry, platform, outcome, seconds):
    """Model the original finished-attempt decision, not disk or save I/O."""
    best = before.copy()
    finished = outcome == "finished"
    improved = finished and seconds < best.get(platform, math.inf)
    if improved:
        best[platform] = seconds
    return {
        "best": best,
        "new_best": improved,
        "reward_coords": 100 if finished and entry == "city" else 0,
    }


class ParkSprintRecordsTest(unittest.TestCase):
    def test_prepared_record_and_reward_cases(self):
        fixture = json.loads((FIXTURES / "park-sprint-records/0.1.0/cases.json").read_text())
        controls = json.loads((FIXTURES / "park-sprint-controls/0.1.0/cases.json").read_text())
        self.assertEqual(fixture["suite"], "park-sprint-records/0.1.0")
        self.assertEqual(fixture["source_revision"], controls["source_revision"])
        cases = {case["id"]: case for case in fixture["cases"]}
        self.assertEqual(len(cases), 7)
        runs = {trace["id"]: trace["outcome"] for trace in controls["traces"]}
        self.assertEqual(cases["quick-start-record-does-not-pay"]["seconds"],
                         runs["binary-steering-completes-slalom"]["seconds"])
        self.assertEqual(cases["in-world-gate-miss-does-not-pay"]["seconds"],
                         runs["hold-throttle-misses-first-slalom-gate"]["seconds"])
        for name, case in cases.items():
            with self.subTest(name):
                self.assertIn(case["entry"], {"quick_start", "city"})
                self.assertIn(case["platform"], {"bicycle", "handcart"})
                if case["entry"] == "quick_start":
                    self.assertEqual(case["platform"], "bicycle")
                self.assertTrue(math.isfinite(case["seconds"]) and case["seconds"] > 0)
                self.assertEqual(close_attempt(case["before"], case["entry"],
                                               case["platform"], case["outcome"],
                                               case["seconds"]), case["expected"])
