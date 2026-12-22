import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(relative):
    return json.loads((ROOT / "fixtures" / relative).read_text(encoding="utf-8"))


CATALOG = read("geopedia-field-coverage/0.1.0/catalog.json")


class OriginalFieldCoverageReferenceTest(unittest.TestCase):
    def test_original_fields_are_bilingual_and_read_only(self):
        self.assertEqual(CATALOG["id"], "geopedia.coverage")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [374, 384])
        for values in CATALOG["article"].values():
            self.assertEqual(set(values), {"en-US", "pt-BR"})
            self.assertTrue(all(value.strip() for value in values.values()))
        self.assertEqual(set(CATALOG["article"]), {"title", "example", "unit_effect", "model_limit"})

    def test_match_existing_image_evidence_example_without_equating_gates(self):
        lesson = CATALOG["teaching_example"]
        self.assertEqual(lesson["scope"], "existing_HIST01_accepted_image_evidence_only")
        self.assertEqual(lesson["fixture"], "hist-01-image-coverage/0.1.0")
        expected = read(lesson["fixture"] + "/expected.json")[lesson["probe"]]
        inputs = read(lesson["fixture"] + "/inputs.json")
        self.assertEqual(lesson["required_support_cells"], len(inputs["allowed_cell_ids"]))
        self.assertEqual(lesson["required_facades"], len(inputs["required_facade_ids"]))
        self.assertEqual(lesson["covered_cells"], expected["covered_cell_count"])
        self.assertAlmostEqual(lesson["covered_m2"], expected["covered_area_m2"])
        self.assertAlmostEqual(lesson["covered_m2"] / lesson["required_support_m2"], lesson["coverage_fraction"])
        self.assertAlmostEqual(expected["coverage_fraction"], lesson["coverage_fraction"])
        self.assertEqual(lesson["observed_facades"], expected["observed_facade_count"])
        self.assertEqual(lesson["missing_ids"], expected["missing_facade_ids"])
        self.assertEqual(lesson["area_gate"], 0.90)
        self.assertTrue(expected["coverage_passed"] and lesson["area_check_passes"])
        self.assertFalse(expected["all_facades_passed"] or lesson["facade_inventory_passes"])
