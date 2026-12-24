import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-heading-observation/0.1.0/cases.json"


def wrap(angle):
    wrapped = math.fmod(angle, 2*math.pi)
    if wrapped >= math.pi:
        wrapped -= 2*math.pi
    if wrapped < -math.pi:
        wrapped += 2*math.pi
    return wrapped


class OriginalHeadingObservationTest(unittest.TestCase):
    def test_source_and_profiles(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "56d8869c85c1d3ed4771246a639577d233743e0c")
        self.assertEqual(d["profiles_deg"], {"0": 3, "1": 2, "2": 1})

    def test_wrapped_measurement_and_missing_observation(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(len(d["cases"]), 9)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 9)
        for r in d["cases"]:
            with self.subTest(case=r["id"]):
                e = r["expected"]
                self.assertEqual(e["available"], r["reliable"])
                if not r["reliable"]:
                    self.assertIsNone(r["prepared_standard_normal_draw"])
                    self.assertIsNone(e["measured_deg"])
                    self.assertIsNone(e["sigma_deg"])
                    self.assertEqual(e["draws_consumed"], 0)
                    continue
                sigma = d["profiles_deg"][str(r["level"])]
                angle = wrap(wrap(math.radians(r["prepared_true_heading_deg"]))
                             + math.radians(sigma)*r["prepared_standard_normal_draw"])
                self.assertAlmostEqual(math.degrees(angle), e["measured_deg"], places=6)
                self.assertGreaterEqual(angle, -math.pi)
                self.assertLess(angle, math.pi)
                self.assertEqual(e["sigma_deg"], sigma)
                self.assertEqual(e["draws_consumed"], 1)

    def test_missing_attempt_advances_sequence_without_draw(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))["sequence"]
        seq = d["initial_sequence"]
        draws = 0
        attempted = []
        for reliable in d["reliable"]:
            attempted.append(seq)
            seq += 1
            if reliable:
                draws += 1
        self.assertEqual(attempted, d["expected_sequence"])
        self.assertEqual(draws, d["expected_independent_draws"])
