"""Teaching witness for original optional sign inventory; no world placement."""
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures/proc-placas-offers/0.1.0"
DATA = json.loads((ROOT / "relative-pairs.json").read_text(encoding="utf-8"))
OFFERS = json.loads((ROOT / "offers.json").read_text(encoding="utf-8"))


class OriginalSignRelativePairs(unittest.TestCase):
    def test_scope_and_order(self):
        self.assertEqual(DATA["source_revision"], OFFERS["source_revision"])
        self.assertIn("fictional coordinates", DATA["scope"])
        offer = next(o for o in OFFERS["offers"] if o["seed"] == DATA["offer_seed"])
        self.assertEqual(DATA["assigned_ids"], offer["target_ids"])
        self.assertEqual(DATA["assigned_ids"], ["sign_02", "sign_04", "sign_05"])
        self.assertEqual(DATA["relative_rmse_limit_m"], OFFERS["city_review"]["relative_rmse_max_m"])
        self.assertEqual(OFFERS["city_review"]["measure"], "3D distance")
        self.assertEqual(set(DATA["reference_enu_m"]), set(DATA["assigned_ids"]))

    def test_recalculate_each_adjacent_pair_and_metric(self):
        ids = DATA["assigned_ids"]
        ref = DATA["reference_enu_m"]
        for case in DATA["cases"]:
            with self.subTest(case=case["id"]):
                est = case["measured_enu_m"]
                expected = case["expected"]
                pairs = [(a, b) for a, b in zip(ids, ids[1:]) if a in est and b in est]
                self.assertEqual([(p["first"], p["second"]) for p in expected["pairs"]], pairs)
                self.assertEqual(expected["evaluated_pairs"], len(pairs))
                self.assertEqual(expected["all_assigned_present"], set(ids) <= set(est))
                errors_3d, errors_2d = [], []
                for (a, b), row in zip(pairs, expected["pairs"]):
                    d3 = math.dist(est[a], est[b])
                    d2 = math.dist(est[a][:2], est[b][:2])
                    self.assertAlmostEqual(d3, row["distance_3d_m"], places=12)
                    self.assertAlmostEqual(d2, row["horizontal_m"], places=12)
                    errors_3d.append((d3-math.dist(ref[a], ref[b]))**2)
                    errors_2d.append((d2-math.dist(ref[a][:2], ref[b][:2]))**2)
                if not pairs:
                    self.assertIsNone(expected["relative_rmse_m"])
                    self.assertIsNone(expected["horizontal_diagnostic_rmse_m"])
                    self.assertEqual(expected["relative_status"], "insufficient_data")
                    self.assertFalse(expected["review_pass_if_other_gates_pass"])
                    continue
                rmse = math.sqrt(sum(errors_3d)/len(pairs))
                horizontal = math.sqrt(sum(errors_2d)/len(pairs))
                self.assertAlmostEqual(rmse, expected["relative_rmse_m"], places=12)
                self.assertAlmostEqual(horizontal, expected["horizontal_diagnostic_rmse_m"], places=12)
                passed = rmse <= DATA["relative_rmse_limit_m"] + 1e-12
                self.assertEqual(expected["relative_status"], "passed" if passed else "failed")
                self.assertEqual(expected["review_pass_if_other_gates_pass"], passed and set(ids) <= set(est))

    def test_diagnostic_distinctions(self):
        c = {case["id"]:case["expected"] for case in DATA["cases"]}
        self.assertEqual(len(c), 6)
        self.assertEqual(c["common_shift"]["relative_rmse_m"], 0)
        self.assertTrue(c["common_shift"]["review_pass_if_other_gates_pass"])
        self.assertEqual(c["height_only"]["horizontal_diagnostic_rmse_m"], 0)
        self.assertGreater(c["height_only"]["relative_rmse_m"], .15)
        self.assertEqual(c["missing_middle"]["evaluated_pairs"], 0)
        self.assertEqual(c["missing_end"]["evaluated_pairs"], 1)
        self.assertEqual(c["missing_end"]["relative_rmse_m"], 0)
        self.assertFalse(c["missing_end"]["review_pass_if_other_gates_pass"])
        self.assertTrue(c["below_limit"]["review_pass_if_other_gates_pass"])
        self.assertFalse(c["above_limit"]["review_pass_if_other_gates_pass"])


if __name__ == "__main__":
    unittest.main()
