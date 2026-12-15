from decimal import Decimal
import json
from pathlib import Path
import unittest

EXAMPLE = (Path(__file__).resolve().parents[1]
           / "fixtures/hist-01-control-lesson/0.1.0/example.json")


class Hist01ControlLessonTests(unittest.TestCase):
    def test_fit_is_fixed_before_held_out_reference_reveal(self):
        example = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        controls = example["controls"]
        self.assertEqual([(pt["id"], pt["published_reference"]) for pt in controls],
                         [("control_old_center_01", "500010.00"),
                          ("control_old_center_02", "500230.00")])
        offsets = [Decimal(pt["published_reference"]) - Decimal(pt["synthetic_reading"])
                   for pt in controls]
        correction = sum(offsets) / len(offsets)
        self.assertEqual(correction, Decimal(example["expected_control_translation"]))
        reading = Decimal(example["synthetic_check_reading"])
        predicted = reading + correction
        self.assertEqual(predicted, Decimal(example["expected_check_prediction"]))
        residuals = []
        for reveal in example["withheld_variants"]:
            reference = Decimal(reveal["synthetic_reference"])
            residual = predicted - reference
            self.assertEqual(residual, Decimal(reveal["expected_signed_residual"]))
            residuals.append(residual)
            # Unlike the controls-only fit, adding this check would change the offset.
            self.assertNotEqual((sum(offsets) + reference - reading) / (len(offsets) + 1),
                                correction)
        self.assertEqual(residuals, [Decimal("-0.35"), Decimal("0.35")])
