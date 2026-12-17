"""Original local upload geometry, distinct from custody and recording."""
import json
import unittest
from math import dist
from pathlib import Path


class ViaductFieldPads(unittest.TestCase):
    def test_local_pad_membership(self):
        fixture = (
            Path(__file__).resolve().parents[1]
            / "fixtures" / "hist-07-viaduct-pads" / "0.1.0"
        )
        inputs = json.loads((fixture / "inputs.json").read_text())
        expected = json.loads((fixture / "expected.json").read_text())
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(
            inputs["pad_centers_enu_m"],
            {"west": [500620, 7401200, 100], "east": [500740, 7401200, 100]},
        )
        actual = {}
        for label, point in inputs["cases"].items():
            pads = [
                pad for pad, center in inputs["pad_centers_enu_m"].items()
                if dist(point, center) <= 8
            ]
            self.assertLessEqual(len(pads), 1, label)
            actual[label] = next(iter(pads), None)
        self.assertEqual(actual, expected["eligible_pad"])
