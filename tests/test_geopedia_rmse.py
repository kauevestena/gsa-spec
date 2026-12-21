import json
import math
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-rmse/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalRmseReferenceTest(unittest.TestCase):
    def test_bilingual_archive_is_reference_only(self):
        self.assertEqual(CATALOG["id"], "geopedia.rmse")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(set(CATALOG["article"]), {"title", "example", "unit_effect", "model_limit"})
        for values in CATALOG["article"].values():
            self.assertEqual(set(values), {"en-US", "pt-BR"})
            self.assertTrue(all(text.strip() for text in values.values()))

    def test_independent_3d_distances_and_insufficient_matches(self):
        example = CATALOG["teaching_example"]
        self.assertEqual(example["minimum_matches"], 3)
        self.assertEqual([row["id"] for row in example["cases"]], [
            "three-axis-distances", "shared-up-bias", "fit-targets-not-checks"
        ])
        for row in example["cases"]:
            with self.subTest(case=row["id"]):
                independent = row["independent_errors_enu_m"]
                if len(independent) < example["minimum_matches"]:
                    self.assertEqual(len(independent) + len(row["fit_only_errors_enu_m"]), 3)
                    self.assertIsNone(row["absolute_rmse_m"])
                    continue
                self.assertTrue(all(len(point) == 3 for point in independent))
                squared = [sum(x * x for x in point) for point in independent]
                result = math.sqrt(sum(squared) / len(independent))
                self.assertAlmostEqual(result, row["absolute_rmse_m"], places=9)
                if row["id"] == "three-axis-distances":
                    self.assertGreater(result, sum(math.sqrt(v) for v in squared) / len(squared))
                else:
                    self.assertTrue(all(math.dist(independent[0], v) == 0.0 for v in independent))
