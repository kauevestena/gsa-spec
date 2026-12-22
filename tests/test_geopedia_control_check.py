import json
import math
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-control-check/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalControlCheckReferenceTest(unittest.TestCase):
    def test_original_bilingual_archive_is_not_a_gate(self):
        self.assertEqual(CATALOG["id"], "geopedia.control_vs_check")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [422, 432])
        fields = CATALOG["article"]
        self.assertEqual(set(fields), {"title", "example", "unit_effect", "model_limit"})
        for translations in fields.values():
            self.assertEqual(set(translations), {"en-US", "pt-BR"})
            self.assertTrue(all(value.strip() for value in translations.values()))

    def test_reusing_a_checkpoint_cannot_improve_independent_error(self):
        example = CATALOG["teaching_example"]
        self.assertEqual(example["scope"], "synthetic_east_only_control_checkpoint_provenance")
        control = example["control"]
        fit = control["reference_e_m"] - control["observed_e_m"]
        self.assertAlmostEqual(fit, example["fitted_translation_e_m"])
        points = example["checkpoints"]
        ids = [point["id"] for point in points]
        self.assertEqual(len(set(ids)), 3)
        self.assertNotIn(control["id"], ids)
        errors = [p["observed_e_m"] + fit - p["reference_e_m"] for p in points]
        for actual, expected in zip(errors, example["independent_residuals_e_m"], strict=True):
            self.assertAlmostEqual(actual, expected)
        before = math.sqrt(sum(e * e for e in errors) / len(errors))
        self.assertAlmostEqual(before, example["independent_rmse_m"])
        reused = ids.index(example["misused_checkpoint_id"])
        misleading = math.sqrt(sum(e * e for i, e in enumerate(errors) if i != reused) / len(errors))
        self.assertAlmostEqual(misleading, example["misleading_in_sample_rmse_m"])
        self.assertLess(misleading, before)
        self.assertEqual(len(ids) - 1, example["remaining_independent_count"])
        self.assertEqual(example["remaining_independent_count"], 2)
        self.assertIsNone(example["independent_rmse_after_reuse_m"])
