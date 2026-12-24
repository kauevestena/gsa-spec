import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-zupt-sequence/0.1.0/cases.json"


class OriginalZuptSequenceTest(unittest.TestCase):
    def test_pinned_source_and_no_mission_gate(self):
        data = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["detector_blob"], "a1588ced2bce8b69172292bd9436647ae5a01c56")
        self.assertEqual(data["source"]["imu_blob"], "a327e9613f5d6d77c60d5238cca6cb792d0cf718")
        self.assertEqual(data["source"]["tests_blob"], "dd9f0443adc6ef49dcbfeccdeda3e886adadeb14")
        self.assertEqual(data["constants"], {"gravity_m_s2": 9.80665, "duration_s": 2,
            "duration_tolerance_s": 1e-9, "speed_limit_m_s": .05,
            "gyro_limit_rad_s": .01, "force_delta_limit_m_s2": .1, "velocity_sigma_m_s": .01})

    def test_prepared_sequences(self):
        data = json.loads(CASES.read_text(encoding="utf-8"))
        c = data["constants"]
        self.assertEqual(len(data["scenarios"]), 12)
        self.assertEqual(len({case["id"] for case in data["scenarios"]}), 12)
        for case in data["scenarios"]:
            duration = 0.
            for step in case["steps"]:
                with self.subTest(case=case["id"], step=step):
                    self.assertGreater(step["dt_s"], 0.)
                    self.assertGreaterEqual(step["count"], 1)
                    self.assertEqual(len(step["gyro_rad_s"]), 3)
                    self.assertEqual(len(step["specific_force_m_s2"]), 3)
                    for _ in range(step["count"]):
                        observed = (
                            abs(step["dmi_m_s"]) < c["speed_limit_m_s"]
                            and math.sqrt(sum(x*x for x in step["gyro_rad_s"])) < c["gyro_limit_rad_s"]
                            and abs(math.sqrt(sum(x*x for x in step["specific_force_m_s2"]))
                                    - c["gravity_m_s2"]) < c["force_delta_limit_m_s2"])
                        duration = duration + step["dt_s"] if observed else 0.
                        triggered = observed and duration + c["duration_tolerance_s"] >= c["duration_s"]
                    self.assertEqual(triggered, step["expected"]["triggered"])
                    self.assertAlmostEqual(duration, step["expected"]["duration_s"], places=9)
