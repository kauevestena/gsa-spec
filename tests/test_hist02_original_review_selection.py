"""Drainage consumes the same original protected-photo recipe as facade review."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_story_image_fraction import protected_snapshot, reference_review

FIXTURE = json.loads((ROOT / "fixtures/hist-02-original-review-selection/0.1.0/cases.json").read_text())

class OriginalDrainageReviewSelection(unittest.TestCase):
    def test_recipe_witnesses(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len(FIXTURE["cases"]), 5)
        self.assertEqual(sum(len(c["recipes"]) for c in FIXTURE["cases"]), 10)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                snapshot = protected_snapshot(FIXTURE["photos"], case)
                before = copy.deepcopy(snapshot)
                reviews = [reference_review(snapshot, r) for r in case["recipes"]]
                self.assertEqual(reviews, case["expected"])
                self.assertEqual(snapshot, before)
                for review in reviews:
                    self.assertTrue(set(review["selected_photo_ids"]).isdisjoint(case["pending_photo_ids"]))
                    self.assertNotIn("approved", review)
                    self.assertNotIn("payout", review)

    def test_return_to_all_and_pending_exclusion(self):
        case = FIXTURE["cases"][1]
        snapshot = protected_snapshot(FIXTURE["photos"], case)
        all_first, pruned, all_again = [reference_review(snapshot, r) for r in case["recipes"]]
        self.assertEqual(all_first, all_again)
        self.assertFalse(all_first["fraction_passed"])
        self.assertTrue(pruned["fraction_passed"])
        self.assertNotIn("B-01", pruned["selected_photo_ids"])
        self.assertEqual(snapshot["photo_ids"], case["protected_photo_ids"])
