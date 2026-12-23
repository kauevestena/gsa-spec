import json, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = json.loads((ROOT / "fixtures/hist-07-original-office-presentation/0.1.0/cases.json").read_text(encoding="utf-8"))
VALID = "cq.viaduct_height_reference_valid"

def display(case):
    r=case["review"]
    starts=list(dict.fromkeys(int(x)//20*20 for x in r["missing_offsets_m"])) if r and not r["cloud_passed"] else []
    return {"report_args":[r[k] for k in ("covered","total","fraction","density","worst","relative","height_reason")] if r else None,
            "revisit_ranges":[[x,x+20] for x in starts],
            "feedback":("city.viaduct.cloud_rework" if not r["cloud_passed"] else None if r["height_reason"]==VALID else r["height_reason"]) if r else None}

class OriginalViaductOfficePresentation(unittest.TestCase):
    def test_pinned_templates_and_controls(self):
        self.assertEqual(FIXTURE["source_revision"],"bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"],"prepared_office_display_and_original_cues_not_review_or_settlement")
        self.assertEqual(FIXTURE["published_controls"],json.loads((ROOT/"fixtures/hist-07-height-form/0.1.0/inputs.json").read_text())["published_controls"])
        self.assertEqual([c["source_line"] for c in FIXTURE["cues"]],[2030,2033,2036,2039,2042,2045,2048,2051,2054,2057,2060])
        formats={"city.viaduct.control":["{0}","{1:F3}","{2:F3}"],"city.viaduct.report":["{0}","{1}","{2:P1}","{3:F1}","{4}","{5}","{6}"],"city.viaduct.gaps":["{0}"]}
        for c in FIXTURE["cues"]:
            self.assertEqual(set(c["text"]),{"en-US","pt-BR"})
            for text in c["text"].values():
                self.assertEqual(re.findall(r"\{[^}]+\}",text),formats.get(c["id"],[]))
            self.assertNotEqual(c["id"],"city.viaduct.field_brief")

    def test_prepared_report_displays(self):
        self.assertEqual(len(FIXTURE["cases"]),7)
        for c in FIXTURE["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(display(c),c["expected"])
                r=c["review"]
                if r:
                    self.assertAlmostEqual(r["covered"]/r["total"],r["fraction"])
                    self.assertEqual(len(r["missing_offsets_m"]),r["total"]-r["covered"])

    def test_cloud_and_height_reason_independent(self):
        rows=FIXTURE["cases"]
        self.assertEqual(display(rows[2])["feedback"],"cq.error.vertical_reference_h_and_orthometric_H_swapped")
        self.assertEqual(display(rows[4])["report_args"][-1],VALID)
        self.assertEqual(display(rows[4])["feedback"],"city.viaduct.cloud_rework")
        self.assertEqual(display(rows[4])["revisit_ranges"],[[0,20],[20,40],[80,100]])
        self.assertEqual(display(rows[5])["feedback"],"city.viaduct.cloud_rework")
        self.assertEqual(display(rows[5])["revisit_ranges"],[])
        self.assertIsNone(display(rows[5])["report_args"][5])

    def test_report_not_settlement(self):
        self.assertIsNone(display(FIXTURE["cases"][0])["report_args"])
        good=display(FIXTURE["cases"][-1])
        self.assertIsNone(good["feedback"])
        self.assertNotIn("passed",good)
        self.assertNotIn("payout",good)
