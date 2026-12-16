"""Reproduce the original HIST-10 Office delivery gates on prepared evidence."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-10-works-delivery/0.1.0"


def review(side_order, case):
    triples = zip(side_order, case["covered"], case["total"], strict=True)
    gaps = [side for side, covered, total in triples if 10 * covered < 9 * total]
    cloud_pass = case["base_cloud_passed"] and not gaps
    field_pass = case["qualifying_field_uploads"] > 0
    format_pass = case["protected_batches"] > 0 and case["eligible_points"] > 0
    return {
        "cloud_passed": cloud_pass,
        "field_upload_passed": field_pass,
        "format_valid": format_pass,
        "delivery_passed": cloud_pass and field_pass and format_pass,
        "short_sides": gaps,
    }


class PortWorksDelivery(unittest.TestCase):
    def test_matches_original_gate_cases_without_altering_inputs(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        unmodified = deepcopy(inputs)
        result = {}
        for case in inputs["cases"]:
            self.assertNotIn(case["id"], result)
            result[case["id"]] = review(inputs["side_order"], case)
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs, unmodified)
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(result, expected["reviews"])

    def test_same_global_cell_count_can_mask_a_missing_side(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        uniform, unequal = inputs["cases"][:2]
        self.assertEqual(sum(uniform["covered"]), sum(unequal["covered"]))
        self.assertEqual(sum(uniform["total"]), sum(unequal["total"]))
        self.assertTrue(review(inputs["side_order"], uniform)["delivery_passed"])
        self.assertEqual(review(inputs["side_order"], unequal)["short_sides"], ["south"])
        self.assertFalse(review(inputs["side_order"], unequal)["delivery_passed"])
