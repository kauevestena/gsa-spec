"""The original HIST-11 Office conjunction on prepared sector evidence."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-11-sector-delivery/0.1.0"


def review(sector_order, protected_batches, quality):
    uploaded = {b["sector_id"] for b in protected_batches if b["lidar_slice_count"] > 0}
    evaluations = {r["id"]: r for r in quality}
    uploaded_ids = [key for key in sector_order if key in uploaded]
    passed_ids = [key for key in uploaded_ids
                  if evaluations[key]["cloud_pass"] and evaluations[key]["pavement_pass"]]
    return {"passed": len(passed_ids) == len(sector_order),
            "uploaded_ids": uploaded_ids, "passed_ids": passed_ids}


class FinaleSectorDelivery(unittest.TestCase):
    def test_original_sector_gate(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        frozen = deepcopy(inputs)
        results = {}
        for case in inputs["cases"]:
            key = case["id"]
            self.assertNotIn(key, results)
            results[key] = review(inputs["sector_order"], case["protected_batches"], case["quality"])
        self.assertEqual(inputs, frozen)
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(results, expected["reviews"])

    def test_equal_batch_counts_are_not_equal_sector_coverage(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        sufficient, missing = inputs["cases"][:2]
        self.assertEqual(len(sufficient["protected_batches"]), len(missing["protected_batches"]))
        for case, should_pass in ((sufficient, True), (missing, False)):
            result = review(inputs["sector_order"], case["protected_batches"], case["quality"])
            self.assertIs(result["passed"], should_pass)
