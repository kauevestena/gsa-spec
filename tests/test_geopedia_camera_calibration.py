import hashlib
import json
import math
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "fixtures/geopedia-camera-calibration/0.1.0/catalog.json"


class CameraCalibrationGeopediaTest(unittest.TestCase):
    def test_original_article_is_bilingual_and_pinned(self):
        data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.camera_calibration")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [1454, 1464])
        article = data["article"]
        self.assertEqual(set(article), {"title", "example", "unit_effect", "model_limit"})
        for lines in article.values():
            self.assertEqual(set(lines), {"en-US", "pt-BR"})
        body = json.dumps(article, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
        self.assertEqual(hashlib.sha256(body).hexdigest(), "1ed97ccb895d4698b5330d602e0d44800ec5bda258eaab6b542c67f65900deb5")

    def test_worked_holdout_residuals_use_both_axes_and_no_cancellation(self):
        demo = json.loads(ARCHIVE.read_text(encoding="utf-8"))["prepared_validation"]
        self.assertEqual((demo["minimum_training_poses"], demo["minimum_holdout_poses"]), (3, 1))
        self.assertEqual(demo["maximum_holdout_rmse_px"], 1.5)
        self.assertEqual([c["expected"] for c in demo["cases"]],
                         ["above_limit", "within_limit", "above_limit", "missing_holdout"])
        for c in demo["cases"]:
            with self.subTest(case=c["id"]):
                heldout = c["heldout_residuals_px"]
                if not heldout:
                    self.assertIsNone(c["expected_rmse_px"])
                    self.assertEqual(c["expected"], "missing_holdout")
                    continue
                value = math.sqrt(sum(du**2 + dv**2 for du, dv in heldout) / len(heldout))
                self.assertAlmostEqual(value, c["expected_rmse_px"], places=12)
                verdict = "within_limit" if value <= demo["maximum_holdout_rmse_px"] else "above_limit"
                self.assertEqual(verdict, c["expected"])
