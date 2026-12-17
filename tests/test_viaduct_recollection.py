"""Prepared HIST-07 cloud failures report original west-relative recollection spans."""

import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-07-viaduct-recollection/0.1.0"


class ViaductRecollection(unittest.TestCase):
    def test_sections_from_protected_grid(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual([c["id"] for c in inputs["cases"]], list(expected["cases"]))
        raster_order = [(east, north) for north in range(2) for east in range(50)]

        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                sparse = {tuple(index) for index in case["sparse_cell_indices"]}
                self.assertEqual(len(sparse), len(case["sparse_cell_indices"]))
                self.assertTrue(sparse.issubset(raster_order))
                covered = len(raster_order) - len(sparse)
                returns = case["eligible_distinct_returns"]
                mean = returns / 400
                self.assertGreaterEqual(returns, covered * 20)
                cloud = covered >= 90 and mean >= 5 and case["panel_checks_passed"]
                sections = {}
                if not cloud:
                    for east, north in raster_order:
                        if (east, north) in sparse:
                            start = (2 * east // 20) * 20
                            sections.setdefault(start, [start, start + 20])
                self.assertEqual({
                    "covered_cells": covered,
                    "mean_density": mean,
                    "cloud_passed": cloud,
                    "sections_m": list(sections.values()),
                }, expected["cases"][case["id"]])
