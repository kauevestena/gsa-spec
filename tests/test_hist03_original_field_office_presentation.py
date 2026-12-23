import json
import re
import unittest
from pathlib import Path

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-03-original-field-office-presentation/0.1.0/cases.json").read_text(encoding="utf-8"))
FEEDBACK = {"cq.failure.all_required_features": "city.office.need_parallax",
            "cq.failure.relative_rmse": "city.office.measurement_rework",
            "cq.failure.valid_image_fraction": "city.office.invalid_photos"}


def display(case):
    f, o = case["field"], case["office"]
    return {"field_args": [f["found"], 8, f["pending"]],
            "office_args": [o["matched"], 8, o["valid"], o["reviewed"]] if o else None,
            "control_adjusted_args": [o["adjusted"]] if o and o["adjusted"] > 0 else None,
            "relative_rmse_args": [o["relative_rmse"], o["limit"]] if o and o["relative_rmse"] is not None else None,
            "selected_section_args": o["sections"] if o else [],
            "feedback": FEEDBACK.get(o["reason"]) if o else None}


class OriginalSidewalkPresentation(unittest.TestCase):
    def test_original_bilingual_templates(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "prepared_display_arguments_and_original_cues_not_review_or_settlement")
        self.assertEqual([c["source_line"] for c in FIXTURE["cues"]], [1943,1946,1973,1913,1919,1922,1925,1928,1964,1886,1874])
        formats = {"city.story.capture_status": ["{0}", "{1}", "{2}"],
                   "city.office.survey_review": ["{0}", "{1}", "{2}", "{3}"],
                   "city.office.rmse_relative": ["{0:F3}", "{1:F2}"],
                   "city.office.sidewalk_measurement": ["{0}", "{1:F2}", "{2:F2}"],
                   "city.office.control_adjusted": ["{0}"]}
        for c in FIXTURE["cues"]:
            self.assertEqual(set(c["text"]), {"en-US", "pt-BR"})
            for text in c["text"].values():
                self.assertEqual(re.findall(r"\{[^}]+\}", text), formats.get(c["id"], []))
        controls = FIXTURE["cues"][2]["text"]
        self.assertIn("Only the blue marks", controls["en-US"])
        self.assertIn("Apenas os marcos azuis", controls["pt-BR"])

    def test_six_display_cases(self):
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(display(case), case["expected"])
                f, o = case["field"], case["office"]
                self.assertTrue(0 <= f["found"] <= 8)
                if o:
                    self.assertTrue(0 <= o["adjusted"] <= o["valid"] <= o["reviewed"] <= f["protected"])
                    self.assertTrue(len(o["sections"]) <= o["matched"] <= 8)

    def test_control_count_not_image_count_or_inventory(self):
        row = display(FIXTURE["cases"][1])
        self.assertEqual(row["field_args"], [8,8,0])
        self.assertEqual(row["office_args"], [4,8,16,16])
        self.assertEqual(row["control_adjusted_args"], [8])
        self.assertIsNone(row["relative_rmse_args"])
        self.assertEqual(len(row["selected_section_args"]), 2)
        empty = display(FIXTURE["cases"][4])
        self.assertIsNone(empty["control_adjusted_args"])
        self.assertEqual(empty["selected_section_args"], [])

    def test_display_not_approval(self):
        bad = display(FIXTURE["cases"][2])
        self.assertEqual(bad["relative_rmse_args"], [.201,.2])
        self.assertEqual(bad["feedback"], "city.office.measurement_rework")
        good = display(FIXTURE["cases"][-1])
        self.assertIsNone(good["feedback"])
        self.assertNotIn("passed", good)
        self.assertNotIn("payout", good)
