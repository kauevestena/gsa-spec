"""Numerical witnesses for the original sign spacing metric, not mission delivery."""

import json
import math
import unittest
from pathlib import Path


class OriginalSignSpacingTest(unittest.TestCase):
    def test_ordered_three_dimensional_reference(self):
        root = Path(__file__).resolve().parents[1]
        fixture = json.loads((root / "fixtures/hist-04-original-spacing/0.1.0/cases.json").read_text())
        self.assertEqual((fixture["suite"], fixture["mission"], fixture["source_metric"], fixture["limit_m"]),
                         ("hist-04-original-spacing/0.1.0", "HIST-04", "distance_3d", 0.15))
        ids = [f"sign_{i:02d}" for i in range(1, 13)]
        self.assertEqual(fixture["ordered_pairs"], [list(pair) for pair in zip(ids, ids[1:])])
        refs = fixture["synthetic_reference_m"]
        self.assertEqual(refs, {name: [i * 10, 0, 0] for i, name in enumerate(ids)})
        self.assertEqual(len(fixture["cases"]), 6)
        for case in fixture["cases"]:
            with self.subTest(case=case["id"]):
                estimates = {name: [i * case["east_step_m"], 0, case["alternating_up_m"][i % 2]]
                             for i, name in enumerate(ids) if name in case["include"]}
                errors = [math.dist(estimates[a], estimates[b]) - math.dist(refs[a], refs[b])
                          for a, b in fixture["ordered_pairs"] if a in estimates and b in estimates]
                self.assertEqual(len(errors), case["pairs"])
                observed = math.sqrt(sum(e * e for e in errors) / len(errors)) if errors else None
                if observed is None:
                    self.assertIsNone(case["expected_rmse_m"])
                else:
                    self.assertAlmostEqual(observed, case["expected_rmse_m"], places=11)
                self.assertEqual(observed is not None and observed <= fixture["limit_m"] + 1e-12,
                                 case["passes_metric"])


if __name__ == "__main__":
    unittest.main()
