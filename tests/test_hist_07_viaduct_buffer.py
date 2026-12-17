"""Pending LiDAR charges and boundaries from the original city recorder."""
import json
import unittest
from pathlib import Path


def evaluate(pending, slices, protected, incoming, remaining_units, autonomy, fled):
    if incoming == 0:
        return ["empty", pending, slices, 0, 0]
    total = pending + incoming
    additional = (total + 999) // 1000 - (pending + 999) // 1000
    if (
        slices >= 48000
        or total > 48000
        or total + protected > 160000
        or autonomy <= 0
        or fled
        or additional > remaining_units
    ):
        return ["capacity", pending, slices, 0, 1]
    return ["append", total, slices + 1, additional, 0]


class ViaductPendingBuffer(unittest.TestCase):
    def test_pending_storage_witnesses(self):
        fixture = (
            Path(__file__).resolve().parents[1]
            / "fixtures" / "hist-07-viaduct-buffer" / "0.1.0"
        )
        inputs = json.loads((fixture / "inputs.json").read_text())
        expected = json.loads((fixture / "expected.json").read_text())
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(
            {case: evaluate(*row) for case, row in inputs["cases"].items()},
            expected["cases"],
        )
