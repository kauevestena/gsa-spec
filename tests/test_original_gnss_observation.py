import json
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-gnss-observation/0.1.0/cases.json"


class OriginalGnssObservationTest(unittest.TestCase):
    def test_pinned_profile_and_source(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["simulator_blob"], "1f2a84999c300791c37a78dac015f6d88119363a")
        self.assertEqual(d["source"]["profile_blob"], "95e5240399a5d2bb70da7b6899684b911fd3c289")
        self.assertEqual(d["source"]["environment_blob"], "2055d186f8618c9796f06a5cc9be35d371b1b1d6")
        self.assertEqual(d["profiles_m"], {"gnss_cellphone": 3, "gnss_navigation": 1.5,
            "gnss_dgnss": .5, "gnss_rtk_float": .15, "gnss_rtk_fix": .03})

    def test_available_attempt_and_absent_evidence(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(len(d["cases"]), 10)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 10)
        for r in d["cases"]:
            with self.subTest(case=r["id"]):
                self.assertGreaterEqual(r["openness"], 0)
                self.assertLessEqual(r["openness"], 1)
                self.assertEqual(r["prepared_local_multipath_enu_m"][2], 0)
                dop = r["dop_override"] if r["dop_override"] is not None else 1 + 4*(1-r["openness"])
                self.assertGreaterEqual(dop, 1)
                e = r["expected"]
                self.assertAlmostEqual(dop, e["dop"], places=12)
                if not r["signal_available"] or r["openness"] < .1:
                    self.assertEqual(e["kind"], "unavailable")
                    self.assertIsNone(e["independent_sigma_m"])
                    self.assertIsNone(e["measured_enu_m"])
                    self.assertIsNone(r["prepared_independent_normal_draws"])
                    self.assertEqual(e["draws_consumed"], 0)
                    continue
                sigma = d["profiles_m"][r["profile"]]*dop
                self.assertEqual(e["kind"], "autonomous")
                self.assertAlmostEqual(sigma, e["independent_sigma_m"], places=12)
                p, common, local, noise = (r["prepared_truth_enu_m"], r["prepared_common_error_enu_m"],
                    r["prepared_local_multipath_enu_m"], r["prepared_independent_normal_draws"])
                self.assertEqual(len(p), 3)
                self.assertEqual(len(common), 3)
                self.assertEqual(len(local), 3)
                self.assertEqual(len(noise), 3)
                for i in range(3):
                    self.assertAlmostEqual(p[i]+common[i]+local[i]+sigma*noise[i], e["measured_enu_m"][i], places=12)
                self.assertEqual(e["draws_consumed"], 3)
