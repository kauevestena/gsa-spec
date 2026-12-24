import json
import math
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-wheel-dmi-observation/0.1.0/cases.json"


class OriginalWheelDmiObservationTest(unittest.TestCase):
    def test_source_and_constants(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "a1588ced2bce8b69172292bd9436647ae5a01c56")
        self.assertEqual(d["constants"], {"rate_hz": 20, "nominal_dt_s": .05,
            "base_sigma_m_s": .02, "nominal_initial_scale_error": .005,
            "max_wet_slip_fraction": .2, "wet_longitudinal_variance_multiplier": 25})

    def test_signed_observation_and_reported_uncertainty(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        c = d["constants"]
        self.assertEqual(len(d["cases"]), 11)
        self.assertEqual(len({row["id"] for row in d["cases"]}), 11)
        for row in d["cases"]:
            with self.subTest(case=row["id"]):
                self.assertGreaterEqual(row["requested_slip_fraction"], 0)
                wet = row["wet_road"]
                lock = row["wet_lockup"]
                self.assertFalse(lock and not wet)
                slip = min(c["max_wet_slip_fraction"], row["requested_slip_fraction"]) if wet else 0
                reading = 0 if lock else (
                    row["prepared_true_speed_m_s"] * (1 + row["prepared_scale_error"]) * (1-slip)
                    + c["base_sigma_m_s"] * row["prepared_standard_normal_draw"])
                sigma = c["base_sigma_m_s"] * math.sqrt(c["wet_longitudinal_variance_multiplier"] if wet else 1)
                expected = row["expected"]
                self.assertAlmostEqual(reading, expected["measured_speed_m_s"], places=12)
                self.assertAlmostEqual(sigma, expected["longitudinal_sigma_m_s"], places=12)
                self.assertAlmostEqual(sigma*sigma, expected["longitudinal_variance_m2_s2"], places=12)
                self.assertEqual(expected["nominal_scale_factor"], 1)
                self.assertEqual(expected["wet_variance_inflated"], wet)
