import json
import math
from pathlib import Path
import unittest


class Hist02DeliveryBoundaries(unittest.TestCase):
    def test_cases(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/hist-02-delivery-qc/cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        required = {f"manhole_{i:02d}" for i in range(1, 13)}
        self.assertEqual(len(fixture["cases"]), 10)
        self.assertEqual(len({case["id"] for case in fixture["cases"]}), 10)
        for case in fixture["cases"]:
            with self.subTest(case=case["id"]):
                data = fixture["base_input"] | case["input"]
                failures = []
                if len(required.intersection(data["resolved_ids"])) / len(required) < 0.9:
                    failures.append("feature_completeness")
                images = data["usable_images"]
                if not images or sum(images) / len(images) < 0.8:
                    failures.append("valid_image_fraction")
                residuals = data["check_residuals_enu_m"]
                for vector in residuals:
                    self.assertEqual(len(vector), 3)
                    self.assertTrue(all(math.isfinite(value) for value in vector))
                if len(residuals) < 3:
                    failures.append("insufficient_checkpoints")
                else:
                    rmse = math.sqrt(sum(sum(v * v for v in vec) for vec in residuals) / len(residuals))
                    if rmse > 2.0 + 1e-12:
                        failures.append("absolute_rmse")
                if not data["privacy_redacted"]:
                    failures.append("privacy_redacted")
                if not data["format_valid"]:
                    failures.append("format_valid")
                self.assertEqual(failures, case["expected_failures"])
