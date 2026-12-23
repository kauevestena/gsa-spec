import json
import unittest
from pathlib import Path

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "fixtures/hist-04-original-protected-input/0.1.0/cases.json").read_text())


def reference(case, photos):
    active = set(case["active_batches"])
    selected = sorted({sid for batch in case["batches"] if batch["id"] in active for sid in batch["samples"]})
    valid = [sid for sid in selected if photos[sid]["valid"]]
    if case["prune"] and valid:
        selected = valid
    wanted = {f"sign_{i:02d}" for i in range(1, 13)}
    return {
        "selected": selected,
        "valid_images": sum(photos[sid]["valid"] for sid in selected),
        "image_count": len(selected),
        "reconstruction_inputs": [sid for sid in selected if photos[sid]["valid"] and wanted.intersection(photos[sid]["targets"])],
        "feedback": None if selected else "city.office.upload_first",
    }


class OriginalSignsProtectedInput(unittest.TestCase):
    def test_original_scope(self):
        self.assertEqual(FIXTURE["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(FIXTURE["scope"], "protected_selection_full_selected_image_fraction_and_requested_target_input_not_reconstruction_or_settlement")
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["id"]):
                result = reference(case, FIXTURE["photos"])
                self.assertEqual(result, case["expected"])
                self.assertTrue(set(result["selected"]).isdisjoint(case["pending"]))
                self.assertTrue(set(result["reconstruction_inputs"]) <= set(result["selected"]))
                self.assertNotIn("approved", result)

    def test_quality_fraction_does_not_use_only_sign_bearing_images(self):
        selected = reference(FIXTURE["cases"][1], FIXTURE["photos"])
        self.assertEqual((selected["valid_images"], selected["image_count"]), (2, 4))
        self.assertEqual(selected["reconstruction_inputs"], ["a"])
        pruned = reference(FIXTURE["cases"][2], FIXTURE["photos"])
        self.assertEqual((pruned["valid_images"], pruned["image_count"]), (2, 2))
        self.assertEqual(pruned["reconstruction_inputs"], ["a"])
