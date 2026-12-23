import json
import re
import unittest
from pathlib import Path

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-04-original-field-office-presentation/0.1.0/cases.json").read_text(encoding="utf-8"))
FEEDBACK = {"cq.failure.all_required_features": "city.office.need_parallax",
            "cq.failure.relative_rmse": "city.office.measurement_rework",
            "cq.failure.valid_image_fraction": "city.office.invalid_photos",
            "cq.failure.privacy_redacted": "city.office.review_privacy"}


def display(case):
    f, o = case["field"], case["office"]
    return {"field_args": [f["found"], 12, f["pending"]],
            "office_args": [o["matched"], 12, o["valid"], o["reviewed"]] if o else None,
            "feedback": FEEDBACK.get(o["primary"]) if o else None}


class OriginalSignsPresentation(unittest.TestCase):
    def test_cues(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "prepared_display_arguments_and_original_cues_not_spacing_fit_review_or_settlement")
        self.assertEqual([c["source_line"] for c in FIXTURE["cues"]], [1952,1946,1976,1913,1925,1928,1886,1874,1880])
        formats = {"city.story.capture_status": ["{0}", "{1}", "{2}"],
                   "city.office.survey_review": ["{0}", "{1}", "{2}", "{3}"]}
        for c in FIXTURE["cues"]:
            self.assertEqual(set(c["text"]), {"en-US", "pt-BR"})
            for text in c["text"].values():
                self.assertEqual(re.findall(r"\{[^}]+\}", text), formats.get(c["id"], []))
        self.assertNotIn("city.office.rmse_relative", [c["id"] for c in FIXTURE["cues"]])

    def test_prepared_display_cases(self):
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(display(case), case["expected"])
                self.assertNotIn("approved", display(case))
                f, o = case["field"], case["office"]
                self.assertTrue(0 <= f["found"] <= 12)
                if o:
                    self.assertTrue(0 <= o["valid"] <= o["reviewed"] <= f["protected"])
                    self.assertTrue(0 <= o["matched"] <= 12)
        self.assertEqual(display(FIXTURE["cases"][1])["office_args"],
                         display(FIXTURE["cases"][2])["office_args"])
