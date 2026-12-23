import json
import unittest
from pathlib import Path

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-02-original-photo-custody/0.1.0/cases.json").read_text())


def selected(case):
    active = set(case["office_batch_ids"])
    ids = list(dict.fromkeys(sample for batch in case["batches"] if batch["id"] in active for sample in batch["samples"]))
    return {"selected":ids,"feedback":None if ids else "city.office.upload_first"}


class OriginalDrainageCustody(unittest.TestCase):
    def test_pinned_scope(self):
        self.assertEqual(FIXTURE["source_revision"],"bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"],"protected_photo_selection_not_quality_or_settlement")

    def test_six_protected_selection_witnesses(self):
        self.assertEqual(len(FIXTURE["cases"]),6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(selected(case),case["expected"])
                self.assertTrue(set(selected(case)["selected"]).isdisjoint(case["pending"]))

    def test_pending_new_view_not_implicitly_uploaded(self):
        old,new=FIXTURE["cases"][1:3]
        self.assertEqual(selected(old)["selected"],["A-01"])
        self.assertEqual(selected(new)["selected"],["A-01","B-01"])
        copy=json.loads(json.dumps(old))
        copy["pending"].append("B-12")
        self.assertEqual(selected(copy),selected(old))

    def test_duplicate_not_extra_and_no_settlement(self):
        self.assertEqual(selected(FIXTURE["cases"][3])["selected"],["A-01","A-02"])
        for key in ("passed","payout"):
            self.assertNotIn(key,selected(FIXTURE["cases"][-1]))
