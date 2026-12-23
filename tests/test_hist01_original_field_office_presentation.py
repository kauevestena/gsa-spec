import json
import re
from pathlib import Path
import unittest

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-01-original-field-office-presentation/0.1.0/cases.json").read_text(encoding="utf-8"))
FEEDBACK = {
    "cq.failure.all_required_features": "city.office.missing_photo_targets",
    "cq.failure.area_coverage": "city.office.coverage_rework",
    "cq.failure.valid_image_fraction": "city.office.invalid_photos",
}


def display(case):
    field = case["field"]
    field_args = [field["matched"], field["total"], 100 * field["covered_cells"] // field["total_cells"],
                  field["pending_photos"] + field["protected_photos"]]
    office = case["office"]
    return {
        "field_args": field_args,
        "office_args": [office[k] for k in ("matched", "total", "valid_photos", "reviewed_photos")] if office else None,
        "coverage_fraction": [office["covered_cells"], office["total_cells"]] if office else None,
        "feedback": FEEDBACK.get(office["primary_failure"]) if office else None,
    }


class OriginalFacadePresentation(unittest.TestCase):
    def test_pinned_bilingual_cues(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "prepared_display_arguments_and_original_cues_not_review_or_settlement")
        self.assertEqual(len(FIXTURE["cues"]), 10)
        self.assertEqual({c["source_line"] for c in FIXTURE["cues"]}, {1949, 2243, 2246, 1970, 1913, 1958, 1967, 1883, 1961, 1886})
        for cue in FIXTURE["cues"]:
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
            expected = {
                "city.story.coverage_status": ["{0}", "{1}", "{2}", "{3}"],
                "city.office.survey_review": ["{0}", "{1}", "{2}", "{3}"],
                "city.office.surface_coverage": ["{0:P0}", "{1:P0}"],
                "city.office.incomplete_surfaces": ["{0}"],
            }.get(cue["id"], [])
            for text in cue["text"].values():
                self.assertEqual(re.findall(r"\{[^}]+\}", text), expected)

    def test_explicit_display_cases(self):
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(display(case), case["expected"])
                s = case["field"]
                self.assertTrue(0 <= s["matched"] <= s["total"] == 20)
                self.assertTrue(0 <= s["covered_cells"] <= s["total_cells"] == 80)
                self.assertTrue(0 <= s["pending_photos"] and 0 <= s["protected_photos"])
                if case["office"]:
                    o = case["office"]
                    self.assertTrue(0 <= o["matched"] <= o["total"] == 20)
                    self.assertTrue(0 <= o["covered_cells"] <= o["total_cells"] == 80)
                    self.assertTrue(0 <= o["valid_photos"] <= o["reviewed_photos"] <= s["protected_photos"])
                    self.assertLessEqual(o["covered_cells"], 4 * o["matched"])
                    self.assertEqual(bool(o["incomplete_surfaces"]), o["covered_cells"] < 72)

    def test_field_counts_and_office_selection_are_independent(self):
        first = FIXTURE["cases"][0]
        self.assertEqual(display(first)["field_args"], [20, 20, 90, 14])
        self.assertEqual(display(first)["office_args"], [19, 20, 8, 10])
        self.assertEqual(display(first)["coverage_fraction"], [71, 80])
        copy = json.loads(json.dumps(first))
        copy["field"]["pending_photos"] += 3
        self.assertEqual(display(copy)["field_args"][-1], 17)
        for k in ("office_args", "coverage_fraction", "feedback"):
            self.assertEqual(display(copy)[k], display(first)[k])

    def test_no_review_or_approval_from_display(self):
        no_review = next(c for c in FIXTURE["cases"] if c["office"] is None)
        self.assertIsNone(display(no_review)["office_args"])
        self.assertIsNone(display(no_review)["feedback"])
        good_display = next(c for c in FIXTURE["cases"] if c["id"] == "all-photographic-check-display-only")
        self.assertIsNone(display(good_display)["feedback"])
        self.assertNotIn("passed", display(good_display))
        self.assertNotIn("payout", display(good_display))


if __name__ == "__main__":
    unittest.main()
