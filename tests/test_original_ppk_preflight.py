import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-ppk-preflight/0.1.0/cases.json"


class OriginalPpkPreflightTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text())
        self.assertEqual(self.data["scope"], "original_core_ppk_preflight_and_prepared_sigma_reference")
        self.assertEqual(self.data["source"]["revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")

    def test_preflight_diagnostics(self):
        self.assertEqual(self.data["constants"], {
            "max_staleness_s": 2, "max_baseline_m": 10000,
            "minimum_available_openness": .1, "phase_base_sigma_m": .03,
            "code_base_sigma_m": .35, "decorrelation_m_per_km": .005,
            "sigma_openness_floor": .5,
        })
        self.assertEqual(self.data["interpolation_scope"], "explicit_per_epoch_availability_not_an_interpolator")
        ids = set()
        for c in self.data["cases"]:
            with self.subTest(case=c["id"]):
                self.assertNotIn(c["id"], ids)
                ids.add(c["id"])
                samples = c["base_samples_s"]
                available = []
                valid = []
                if not samples:
                    code = "PPK_BASE_LOG_MISSING"
                else:
                    self.assertEqual(samples, sorted(samples))
                    available = [r for r in c["rover_epochs"] if
                                 r["live_solution_kind"] != "Unavailable" and r["openness"] >= .1]
                    if not available:
                        code = "PPK_NO_AVAILABLE_ROVER_EPOCHS"
                    else:
                        valid = [r for r in available if r["interpolation_available"] and
                                 (r["baseline_m"] < 0 or r["baseline_m"] <= 10000)]
                        first = min(r["timestamp_s"] for r in available)
                        last = max(r["timestamp_s"] for r in available)
                        code = ("PPK_BASE_WINDOW_INCOMPATIBLE" if not valid or
                                samples[0] > first + 2 or samples[-1] < last - 2
                                else "PPK_RTS_COMPLETED")
                ok = code == "PPK_RTS_COMPLETED"
                self.assertEqual(c["expected"], {
                    "diagnostic_code": code, "succeeded": ok,
                    "differential_base_applied": ok,
                    "live_trajectory_retained_on_failure": not ok,
                    "available_epochs_before_preflight": len(available),
                    "valid_base_matches_before_preflight": len(valid),
                })
        self.assertEqual(len(ids), 14)

    def test_prepared_uncertainty(self):
        ids = set()
        for c in self.data["sigma_cases"]:
            with self.subTest(case=c["id"]):
                self.assertNotIn(c["id"], ids)
                ids.add(c["id"])
                phase = c["profile_id"] in {"gnss_rtk_fix", "gnss_rtk_float", "gnss_ppk"}
                sigma = ((.03 if phase else .35) + .005 * max(0, c["baseline_m"]) / 1000) / max(.5, c["openness"])
                self.assertAlmostEqual(sigma, c["expected_sigma_m"], places=10)
        self.assertEqual(len(ids), 6)
        self.assertIn("original-ppk-preflight/0.1.0/cases.json",
                      (ROOT / "specs/original-ppk-preflight.md").read_text())
