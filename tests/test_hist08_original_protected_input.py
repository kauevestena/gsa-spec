"""Original selection and preserved source order, with no trust decisions on payload bytes."""
import json
from pathlib import Path
import unittest

PACKAGE = Path(__file__).resolve().parents[1] / "fixtures/hist-08-original-protected-input/0.1.0"


def selection(case, entries):
    contract = case["contract"]
    if contract is None:
        return dict(batch_ids=[], returns=[])
    receipts = set(case["receipt_ids"])
    accepted = sorted((row for row in entries if row["id"] in receipts
                       and row["contract"] == contract and row["stage"] == "protected"
                       and row["committed"] and row["slices"]),
                      key=lambda row: (row["registered_at_s"], row["id"]))
    return dict(batch_ids=[row["id"] for row in accepted],
                returns=[[sample, source] for source, row in enumerate(accepted)
                         for capture in row["slices"] if capture["corridor"] == "waterfront_rain_avenue"
                         and not capture["rack_needs_calibration"] for sample in capture["sample_ids"]])


class OriginalRainProtectedInput(unittest.TestCase):
    def test_frozen_protected_batches_and_pass_order(self):
        inputs = json.loads((PACKAGE / "inputs.json").read_text())
        out = json.loads((PACKAGE / "expected.json").read_text())
        self.assertEqual(inputs["suite"], out["suite"])
        self.assertEqual(inputs["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len(inputs["cases"]), 6)
        self.assertEqual({c["id"] for c in inputs["cases"]}, out["results"].keys())
        untouched = json.dumps(inputs)
        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(selection(case, inputs["artifacts"]), out["results"][case["id"]])
                self.assertEqual(selection(case, list(reversed(inputs["artifacts"]))), out["results"][case["id"]])
        self.assertEqual(json.dumps(inputs), untouched)
