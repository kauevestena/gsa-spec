import json
import math
import re
from pathlib import Path
import unittest

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-02-original-field-office-presentation/0.1.0/cases.json").read_text(encoding="utf-8"))
FEEDBACK = {"cq.failure.all_required_features": "city.office.need_parallax",
            "cq.failure.valid_image_fraction": "city.office.invalid_photos",
            "cq.failure.absolute_rmse": "city.office.measurement_rework",
            "cq.failure.relative_rmse": "city.office.measurement_rework",
            "cq.failure.insufficient_checkpoints": "city.office.measurement_rework"}


def display(case):
    f, o, w = (case[k] for k in ("field", "office", "forecast"))
    return {"field_args": [f["found"], f["total"], f["pending_photos"]],
            "office_args": [o[k] for k in ("matched", "total", "valid_photos", "reviewed_photos")] if o else None,
            "rmse_args": [o["absolute_rmse_m"], o["limit_m"]] if o and o["absolute_rmse_m"] is not None else None,
            "feedback": FEEDBACK.get(o["primary_failure"]) if o else None,
            "forecast_minutes": None if w["is_raining"] else math.ceil(max(0, (w["accepted_at_s"] + 10800 - w["now_s"]) / 60))}


class OriginalDrainagePresentation(unittest.TestCase):
    def test_pinned_bilingual_cues(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "prepared_display_arguments_and_original_cues_not_review_or_settlement")
        self.assertEqual([c["source_line"] for c in FIXTURE["cues"]], [1940,1946,1976,1913,1916,1925,1928,1886,1931,1934,1874])
        formats = {"city.story.capture_status": ["{0}", "{1}", "{2}"],
                   "city.office.survey_review": ["{0}", "{1}", "{2}", "{3}"],
                   "city.office.rmse_absolute": ["{0:F3}", "{1:F2}"],
                   "city.office.rain_forecast": ["{0}"]}
        for cue in FIXTURE["cues"]:
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
            for text in cue["text"].values():
                self.assertEqual(re.findall(r"\{[^}]+\}", text), formats.get(cue["id"], []))

    def test_six_prepared_display_cases(self):
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(display(case), case["expected"])
                f, o = case["field"], case["office"]
                self.assertTrue(0 <= f["found"] <= f["total"] == 12)
                if o:
                    self.assertTrue(0 <= o["matched"] <= o["total"] == 12)
                    self.assertTrue(0 <= o["valid_photos"] <= o["reviewed_photos"] <= f["protected_photos"])

    def test_device_count_not_protected_and_no_parallax(self):
        pending, uploaded = FIXTURE["cases"][:2]
        self.assertEqual(display(pending)["field_args"], [12,12,12])
        self.assertEqual(display(uploaded)["field_args"], [12,12,0])
        self.assertEqual(display(uploaded)["office_args"], [0,12,12,12])
        self.assertEqual(display(uploaded)["feedback"], "city.office.need_parallax")

    def test_forecast_rounding_and_no_derived_approval(self):
        case = json.loads(json.dumps(FIXTURE["cases"][-1]))
        self.assertEqual(display(case)["forecast_minutes"], 1)
        case["forecast"]["now_s"] += 1
        self.assertEqual(display(case)["forecast_minutes"], 0)
        case["forecast"]["is_raining"] = True
        self.assertIsNone(display(case)["forecast_minutes"])
        good = display(FIXTURE["cases"][4])
        self.assertIsNone(good["feedback"])
        self.assertNotIn("passed", good)
        self.assertNotIn("payout", good)
