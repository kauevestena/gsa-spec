import json
import unittest
from pathlib import Path

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-03-original-protected-adjusted-input/0.1.0/cases.json").read_text())

def reference(case, photos):
    batches = set(case["active_batches"])
    selected = sorted({sid for b in case["batches"] if b["id"] in batches for sid in b["samples"]})
    wanted = {f"sidewalk_seg_{i:02d}_{name}" for i in range(1, 9) for name in ("curb", "back", "foot")}
    adjusted = [sid for sid in selected if photos[sid]["valid"] and photos[sid]["adjusted_pose"]
                and wanted.intersection(photos[sid]["targets"])]
    return {"selected": selected, "adjusted": adjusted, "adjusted_photo_count": len(adjusted),
            "feedback": None if selected else "city.office.upload_first"}

class OriginalSidewalkProtectedInput(unittest.TestCase):
    def test_original_scope(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "protected_selection_and_adjusted_photo_count_not_reconstruction_or_settlement")
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                result = reference(case, FIXTURE["photos"])
                self.assertEqual(result, case["expected"])
                self.assertTrue(set(result["selected"]).isdisjoint(case["pending"]))
                self.assertTrue(set(result["adjusted"]) <= set(result["selected"]))
                self.assertNotIn("approved", result)

    def test_pending_opposite_view_not_adjusted(self):
        first, both = FIXTURE["cases"][1:3]
        self.assertEqual(reference(first, FIXTURE["photos"])["adjusted_photo_count"], 1)
        self.assertEqual(reference(both, FIXTURE["photos"])["adjusted_photo_count"], 2)
