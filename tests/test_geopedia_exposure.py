import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_fixture(path):
    return json.loads((ROOT / "fixtures" / path).read_text(encoding="utf-8"))


CATALOG = read_fixture("geopedia-exposure/0.1.0/catalog.json")


class OriginalExposureReferenceTest(unittest.TestCase):
    def test_original_bilingual_read_only_source(self):
        self.assertEqual(CATALOG["id"], "geopedia.exposure_blur")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["source"]["locale_lines"], [410, 420])
        self.assertEqual(set(CATALOG["article"]), {"title", "example", "unit_effect", "model_limit"})
        for translations in CATALOG["article"].values():
            self.assertEqual(set(translations), {"en-US", "pt-BR"})
            self.assertTrue(all(value.strip() for value in translations.values()))

    def test_numeric_example_uses_existing_facade_fixture(self):
        sample = CATALOG["teaching_example"]
        self.assertEqual(sample["scope"], "shared_facade_translational_blur_excerpt")
        self.assertEqual(sample["fixture"], "mms-facade/0.3.0")
        inputs = read_fixture("mms-facade/0.3.0/inputs.json")
        expected = read_fixture("mms-facade/0.3.0/expected.json")
        doc = (ROOT / "specs/facade-conformance.md").read_text(encoding="utf-8")
        self.assertIsNotNone(re.search(r"fx = fy = 160 px", doc))
        self.assertIn("1/125 s exposure", doc)
        self.assertIn("motion blur (≤ 2 px)", doc)
        self.assertEqual((sample["fx_px"], sample["exposure_s"], sample["blur_cap_px"]), (160, 1/125, 2))
        target = inputs["scene"][sample["target"]]
        by_probe = {row.get("probe"): row for row in inputs["steps"] if "probe" in row}
        for case in sample["cases"]:
            shot = by_probe[case["probe"]]
            depth = target[1] - shot["origin_m"][1]
            self.assertEqual(depth, sample["forward_range_m"])
            self.assertEqual(shot["velocity_mps"], [case["eastward_mps"], 0, 0])
            blur = sample["fx_px"] / depth * abs(case["eastward_mps"]) * sample["exposure_s"]
            self.assertAlmostEqual(blur, case["expected_blur_px"])
            self.assertEqual(blur <= sample["blur_cap_px"], case["passes_blur_gate"])
            self.assertEqual("motion_blur" not in expected[case["probe"]]["outcomes"], case["passes_blur_gate"])
