import json
import math
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-complementary-attitude-gate/0.1.0/cases.json"


class OriginalComplementaryAttitudeGateTest(unittest.TestCase):
    def test_pinned_constants(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "a327e9613f5d6d77c60d5238cca6cb792d0cf718")
        self.assertEqual(d["constants"], {"time_constant_s": 2, "gravity_m_s2": 9.80665,
            "gravity_delta_limit_m_s2": .1, "force_norm_floor_m_s2": .001, "forward_horizontal_floor": 1e-6})

    def test_prepared_eligibility_and_circular_increment(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        c = d["constants"]
        self.assertEqual(len(d["cases"]), 11)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 11)
        for r in d["cases"]:
            with self.subTest(case=r["id"]):
                e = r["expected"]
                self.assertGreater(r["dt_s"], 0)
                gain = 1-math.exp(-r["dt_s"]/c["time_constant_s"])
                self.assertAlmostEqual(gain, e["gain"], places=11)
                force = r["observed_specific_force_norm_m_s2"]
                gravity = (r["stationary_flag"] and force > c["force_norm_floor_m_s2"]
                    and abs(force-c["gravity_m_s2"]) < c["gravity_delta_limit_m_s2"])
                yaw = (r["observed_heading_deg"] is not None
                    and r["prepared_forward_horiz_len"] > c["forward_horizontal_floor"])
                self.assertEqual(gravity, e["gravity_eligible"])
                self.assertEqual(yaw, e["yaw_eligible"])
                if yaw:
                    self.assertIsNotNone(r["prepared_estimated_yaw_deg"])
                    error = (r["observed_heading_deg"]-r["prepared_estimated_yaw_deg"]+180)%360-180
                    self.assertAlmostEqual(error, e["wrapped_yaw_error_deg"], places=12)
                    self.assertAlmostEqual(gain*error, e["prepared_yaw_correction_deg"], places=10)
                else:
                    self.assertIsNone(e["wrapped_yaw_error_deg"])
                    self.assertIsNone(e["prepared_yaw_correction_deg"])
