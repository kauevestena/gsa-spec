"""Waterfront range cutoff precedes the shared pending recorder's decision."""
import json
import unittest
from pathlib import Path

from test_hist_07_viaduct_buffer import evaluate


def evaluate_trace(initial, rows):
    pending, slices, protected, remaining_units = initial
    skipped = 0
    result = []
    for tick, ranges, calibration, autonomy, fled in rows:
        in_range = [value for value in ranges if 0 < value <= 6.0]
        outcome, pending, slices, charged, rejected = evaluate(
            pending, slices, protected, len(in_range), remaining_units, autonomy, fled
        )
        remaining_units -= charged
        skipped += rejected
        appended = outcome == "append"
        ids = list(range(tick * 1024, tick * 1024 + len(in_range))) if appended else []
        result.append([outcome, pending, slices, charged, skipped, ids, calibration if appended else None])
    return result


class RainPendingTrace(unittest.TestCase):
    def test_measured_cutoff_then_shared_capacity(self):
        fixture = Path(__file__).resolve().parents[1] / "fixtures/hist-08-original-pending-trace/0.1.0"
        inputs = json.loads((fixture / "inputs.json").read_text())
        expected = json.loads((fixture / "expected.json").read_text())
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(inputs["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        for case, trace in inputs["traces"].items():
            with self.subTest(trace=case):
                self.assertEqual(evaluate_trace(trace["initial"], trace["slices"]), expected["traces"][case])
