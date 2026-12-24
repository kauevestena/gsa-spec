import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-dgnss-rover-gates/0.1.0/cases.json"


class OriginalDgnssRoverGatesTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text())
        self.assertEqual(self.data["source"]["revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.data["scope"], "original_core_postprocessed_dgnss_rover_gate_reference")

    def test_fallback_order_and_horizontal_sigma(self):
        self.assertEqual(self.data["constants"], {
            "default_max_baseline_m": 10000, "spatial_decorrelation_m_per_km": .02,
            "default_max_staleness_s": 2,
        })
        self.assertEqual(self.data["base_interpolation_available_scope"], "explicit_prepared_input_not_an_interpolation_algorithm")
        mark = self.data["prepared_mark"]
        ids = set()
        for c in self.data["cases"]:
            with self.subTest(case=c["id"]):
                self.assertNotIn(c["id"], ids)
                ids.add(c["id"])
                baseline = sigma = 0.
                reason = None
                if not c["rover_available"] or not c["rover_position_present"]:
                    reason = "gnss.dgnss.rover_unavailable"
                else:
                    dx, dy, _ = c["measured_offset_from_known_base_enu"]
                    baseline = math.hypot(dx, dy)
                    sigma = .02 * baseline / 1000
                    if not mark["window_start_s"] <= c["timestamp_s"] <= mark["window_end_s"]:
                        reason = "gnss.dgnss.outside_operating_window"
                    elif not c["base_interpolation_available"]:
                        reason = "gnss.dgnss.base_unavailable"
                    elif baseline > 10000:
                        reason = "gnss.dgnss.excessive_baseline_decorrelation"
                expected = c["expected"]
                self.assertAlmostEqual(baseline, expected["baseline_m"], places=8)
                self.assertAlmostEqual(sigma, expected["residual_sigma_m"], places=10)
                self.assertEqual(reason, expected["fallback_reason_key"])
                self.assertEqual(reason is None, expected["differential_applied"])
                self.assertEqual(reason is not None, expected["original_observation_retained"])
        self.assertEqual(len(ids), 12)

    def test_zero_horizontal_additive_correction(self):
        a = self.data["zero_horizontal_correction"]
        b = self.data["prepared_mark"]["known_enu"]
        self.assertEqual(a["measured_rover_enu"][:2], b[:2])
        self.assertEqual(a["residual_sigma_m"], 0)
        for measured, correction, expected in zip(a["measured_rover_enu"],
                a["base_correction_enu"], a["expected_corrected_enu"]):
            self.assertAlmostEqual(measured + correction, expected, places=8)
        m = self.data["mark_identity_mismatch"]
        self.assertNotEqual(m["spec_mark_id"], m["log_mark_id"])
        self.assertEqual(m["expected"], "ArgumentException_before_rover_availability")
        self.assertIn("original-dgnss-rover-gates/0.1.0/cases.json",
                      (ROOT / "specs/original-dgnss-rover-gates.md").read_text())
