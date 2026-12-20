"""Original Office review boundary; no field, format transport, or payout simulation."""
import json
from pathlib import Path
import unittest

PACKAGE = Path(__file__).resolve().parents[1] / "fixtures/hist-08-original-office-closeout/0.1.0"


def review(case):
    batches = case["protected_batches"]
    raw = case["eligible_raw_returns"]
    selected = case["filter_selected"]
    if not batches:
        return dict(report_available=False, format_valid=None, passed=False,
                    removed_by_recipe=None, next="city.office.requires_lidar")
    valid = raw > 0
    passed = case["cloud_pass"] and selected and valid
    feedback = "city.rain_survey.cloud_rework" if selected else "city.rain_survey.apply_filter"
    return dict(report_available=True, format_valid=valid, passed=passed,
                removed_by_recipe=raw - case["retained_after_recipe"],
                next="settlement_eligible" if passed else feedback)


class OriginalRainOfficeCloseout(unittest.TestCase):
    def test_batch_filter_cloud_and_format_are_separate(self):
        inputs = json.loads((PACKAGE / "inputs.json").read_text())
        expected = json.loads((PACKAGE / "expected.json").read_text())
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(inputs["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len(inputs["cases"]), 8)
        self.assertEqual({case["id"] for case in inputs["cases"]}, expected["reports"].keys())
        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                self.assertTrue(0 <= case["inside_pavement"] <= case["retained_after_recipe"]
                                <= case["eligible_raw_returns"])
                if not case["filter_selected"]:
                    self.assertEqual(case["retained_after_recipe"], case["eligible_raw_returns"])
                if case["cloud_pass"]:
                    self.assertGreaterEqual(case["inside_pavement"], 6000)
                self.assertEqual(review(case), expected["reports"][case["id"]])
