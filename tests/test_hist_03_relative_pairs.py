import json
from math import hypot, sqrt
from pathlib import Path
import unittest


def relative_measure(points, pair):
    a, b = points[pair["from"]], points[pair["to"]]
    delta = [y - x for x, y in zip(a, b)]
    if pair["measure"] == "horizontal_distance":
        return hypot(*delta[:2])
    if pair["measure"] == "height_difference":
        return delta[2]
    raise ValueError(pair["measure"])


class Hist03RelativePairs(unittest.TestCase):
    def test_original_width_and_signed_height_metric(self):
        f = Path(__file__).resolve().parents[1] / "fixtures/hist-03-relative-pairs/cases.json"
        data = json.loads(f.read_text(encoding="utf-8"))
        self.assertEqual(data["contract_id"], "contract_hist_03")
        self.assertEqual(data["relative_rmse_limit_m"], 0.2)
        self.assertEqual(data["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        pairs, ref = data["pairs"], data["reference_enu_m"]
        self.assertEqual([(p["from"], p["to"], p["measure"]) for p in pairs],
                         [("curb", "back", "horizontal_distance"), ("foot", "curb", "height_difference")])
        self.assertEqual([p["reference_m"] for p in pairs], [2.5, 0.15])
        self.assertEqual([c["id"] for c in data["cases"]],
                         ["common_shift", "at_threshold", "curb_height_reversed",
                          "one_missing_endpoint", "no_complete_pair"])
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                estimate = case["measured_enu_m"]
                errs = []
                for pair in pairs:
                    nominal = relative_measure(ref, pair)
                    self.assertAlmostEqual(nominal, pair["reference_m"])
                    if pair["from"] in estimate and pair["to"] in estimate:
                        errs.append(relative_measure(estimate, pair) - nominal)
                expected = case["expected"]
                self.assertEqual(len(errs), expected["evaluated_pairs"])
                if not errs:
                    self.assertIsNone(expected["relative_rmse_m"])
                    self.assertEqual(expected["state"], "insufficient_data")
                    continue
                value = sqrt(sum(e * e for e in errs) / len(errs))
                self.assertAlmostEqual(value, expected["relative_rmse_m"])
                passed = value <= data["relative_rmse_limit_m"] + 1e-12
                self.assertEqual("passed" if passed else "failed", expected["state"])
