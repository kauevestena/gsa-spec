import json
import math
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-common-gnss-error/0.1.0/cases.json"


class OriginalCommonGnssErrorTest(unittest.TestCase):
    def test_original_source(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "5d275a4e9cd280b0a300bde5f1c49b17080d9552")
        self.assertEqual(d["source"]["tests_blob"], "e4aaed4f8755b10fb890606228ca045cbdf5ed0d")
        self.assertEqual(len(d["sequences"]), 2)

    def test_prepared_process_with_no_hidden_draws(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        for seq in d["sequences"]:
            sigma, tau = seq["sigma_m"], seq["tau_s"]
            self.assertGreaterEqual(sigma, 0)
            self.assertGreater(tau, 0)
            previous = None
            time = None
            for row in seq["steps"]:
                with self.subTest(sequence=seq["id"], time=row["time_s"]):
                    t, e = row["time_s"], row["expected"]
                    if time is not None and t < time:
                        self.assertFalse(e["accepted"])
                        self.assertIsNone(row["prepared_standard_normals"])
                        self.assertIsNone(e["common_enu_m"])
                        self.assertEqual(e["draw_count"], 0)
                        continue
                    self.assertTrue(e["accepted"])
                    if time == t:
                        alpha, innovation = 1., 0.
                    elif time is None:
                        alpha, innovation = None, sigma
                    else:
                        alpha = math.exp(-(t-time)/tau)
                        innovation = sigma*math.sqrt(max(0,1-alpha*alpha))
                    draws = row["prepared_standard_normals"]
                    if innovation == 0:
                        self.assertIsNone(draws)
                        delta = [0.,0.,0.]
                        self.assertEqual(e["draw_count"], 0)
                    else:
                        self.assertEqual(len(draws), 3)
                        delta = [innovation*z for z in draws]
                        self.assertEqual(e["draw_count"], 3)
                    result = delta if alpha is None else [alpha*x+y for x,y in zip(previous, delta)]
                    if alpha is None:
                        self.assertIsNone(e["alpha"])
                    else:
                        self.assertAlmostEqual(alpha, e["alpha"], places=11)
                    self.assertAlmostEqual(innovation, e["innovation_sigma_m"], places=11)
                    for x,y in zip(result,e["common_enu_m"]):
                        self.assertAlmostEqual(x,y,places=11)
                    previous,time=result,t
