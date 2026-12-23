import json, math, re, unittest
from pathlib import Path

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-06-original-field-office-presentation/0.1.0/cases.json").read_text(encoding="utf-8"))

def display(case):
    f, r = case["field"], case["review"]
    starts = list(dict.fromkeys(int(x) // 20 * 20 for x in r["missing_offsets_m"])) if r and r["failed"] else []
    return {"field_args": [f[k] for k in ("aboard", "protected", "skipped_no_pose", "skipped_no_capacity")],
            "report_args": [r[k] for k in ("portals", "covered", "total", "fraction", "density", "worst", "relative")] if r else None,
            "revisit_ranges": [[x,x+20] for x in starts],
            "feedback": ("city.tunnel.portal_rework" if r["portals"] < 2 else "city.tunnel.road_rework") if r and r["failed"] else None}

def metres(number):
    return f"{number:.3f}" if number is not None and math.isfinite(number) else "—"

class OriginalTunnelPresentation(unittest.TestCase):
    def test_bilingual_original_templates(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "prepared_display_arguments_and_original_cues_not_review_or_settlement")
        self.assertEqual([c["source_line"] for c in FIXTURE["cues"]], [2000,2003,2012,2015,2018,2021,2024])
        formats={"city.lidar.capture_status":["{0}","{1}","{2}","{3}"],"city.tunnel.report":["{0}","{1}","{2}","{3:P1}","{4:F1}","{5}","{6}"],"city.tunnel.gaps":["{0}"]}
        for c in FIXTURE["cues"]:
            self.assertEqual(set(c["text"]), {"en-US","pt-BR"})
            for text in c["text"].values():
                self.assertEqual(re.findall(r"\{[^}]+\}",text),formats.get(c["id"],[]))

    def test_six_display_cases(self):
        self.assertEqual(len(FIXTURE["cases"]),6)
        for c in FIXTURE["cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(display(c),c["expected"])
                if c["review"]:
                    r=c["review"]
                    self.assertTrue(0 <= r["covered"] <= r["total"] and 0 <= r["portals"] <= 2)
                    self.assertAlmostEqual(r["fraction"],r["covered"]/r["total"])
                    self.assertEqual(len(r["missing_offsets_m"]),r["total"]-r["covered"])
                    self.assertTrue(all(0 <= x < 200 for x in r["missing_offsets_m"]))

    def test_pending_not_review_and_gap_grouping(self):
        rows=FIXTURE["cases"]
        self.assertIsNone(display(rows[0])["report_args"])
        self.assertEqual(display(rows[1])["feedback"],"city.tunnel.portal_rework")
        self.assertEqual(display(rows[3])["revisit_ranges"],[[40,60],[60,80],[180,200]])
        self.assertEqual(display(rows[3])["feedback"],"city.tunnel.road_rework")
        self.assertEqual(display(rows[4])["revisit_ranges"],[])
        self.assertEqual(display(rows[4])["feedback"],"city.tunnel.road_rework")

    def test_missing_error_not_zero_or_approval(self):
        self.assertEqual(metres(None),"—")
        self.assertEqual(metres(float("inf")),"—")
        self.assertEqual(metres(.201),"0.201")
        good=display(FIXTURE["cases"][-1])
        self.assertIsNone(good["feedback"])
        self.assertNotIn("passed",good)
        self.assertNotIn("payout",good)
