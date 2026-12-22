import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class OriginalBicycleDog(unittest.TestCase):
    def test_original_distance_clock_and_suppression(self):
        data = json.loads((ROOT / "fixtures/original-bicycle-dog/0.1.0/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_bicycle_dog_tracker_not_a_mission_gate")
        self.assertEqual(data["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len({case["id"] for case in data["cases"]}), 10)
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                distance, mode, calm = case["start"]
                stage = "no_offer" if mode != "bicycle" or calm else ("warning" if distance <= 30 else "out_of_range")
                elapsed = 0
                trace = [[stage, elapsed]]
                for key, *args in case["steps"]:
                    if key == "reload":
                        stage, elapsed = json.loads(json.dumps([stage, elapsed]))
                    elif stage in ("warning", "following"):
                        if key == "step":
                            elapsed += args[0]
                            if args[1] > 40:
                                stage = "out_of_range"
                            elif elapsed >= 10:
                                stage = "timeout"
                            elif elapsed >= 2:
                                stage = "following"
                        elif key in ("treat", "dismount", "calm"):
                            stage = {"treat": "pacified_by_treat", "dismount": "no_bicycle",
                                     "calm": "suppressed_by_calm"}[key]
                        else:
                            self.fail(f"Unknown action: {key}")
                    trace.append([stage, elapsed])
                self.assertEqual(len(trace), len(case["expect"]))
                for actual, expected in zip(trace, case["expect"]):
                    self.assertEqual(actual[0], expected[0])
                    self.assertAlmostEqual(actual[1], expected[1], places=12)
