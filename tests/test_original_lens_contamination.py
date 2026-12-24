import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-lens-contamination/0.1.0/cases.json"


class OriginalLensContaminationTest(unittest.TestCase):
    def test_pinned_sources(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "22f827f1b8f83a20c715a4a4cd17d71c3cb36148")
        self.assertEqual(d["source"]["tests_blob"], "8e5f059fcc2688d2553f766f4b9b13d2bb0057f5")
        self.assertEqual(d["constants"], dict(rain_obstruction_per_second_at_full_intensity=.08,
                                              required_stopped_seconds=3,
                                              max_stopped_speed_exclusive_mps=.1,
                                              cleaning_time_epsilon_s=1e-9))

    def test_original_prepared_contamination_traces(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        count = 0
        for seq in d["sequences"]:
            obstruction, elapsed = seq["initial_obstruction"], 0
            for step in seq["steps"]:
                with self.subTest(sequence=seq["id"], step=count):
                    count += 1
                    cleaned = None
                    op = step["operation"]
                    if op == "rain":
                        if step["dt_s"] > 0 and step["rain_intensity"] > 0:
                            elapsed = 0
                            obstruction = min(1, obstruction + .08 * step["rain_intensity"] * step["dt_s"])
                    elif op == "splatter":
                        elapsed = 0
                        obstruction = min(1, obstruction + step["obstruction_delta"])
                    elif op == "clean":
                        if abs(step["speed_mps"]) >= .1:
                            elapsed = 0
                            cleaned = False
                        else:
                            elapsed += step["dt_s"]
                            cleaned = elapsed + 1e-9 >= 3
                            if cleaned:
                                obstruction, elapsed = 0, 3
                    else:
                        self.fail("unexpected operation")
                    e = step["expected"]
                    self.assertAlmostEqual(obstruction, e["obstruction"], places=12)
                    self.assertAlmostEqual(elapsed, e["accumulated_cleaning_s"], places=12)
                    self.assertIs(cleaned, e["cleaned"])
                    self.assertTrue(0 <= obstruction <= 1 and 0 <= elapsed <= 3)
        self.assertEqual(len(d["sequences"]), 5)
        self.assertEqual(count, 24)
