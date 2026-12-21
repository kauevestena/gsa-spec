import hashlib
import json
import math
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class GeopediaBoresightTest(unittest.TestCase):
    def test_original_article_and_prepared_normal_examples(self):
        path = ROOT / "fixtures/geopedia-boresight/0.1.0/catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.boresight")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        article = json.dumps(data["article"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(article.encode()).hexdigest(), "101cc743dc5dadb4fbebc85e73f59d617ef480163af2fd3a5fcbe87c63f52992")
        fixture = data["teaching_example"]
        self.assertEqual(fixture["scope"], "synthetic_normal_coverage_only_not_calibration")
        self.assertAlmostEqual(
            fixture["target_range_m"] * math.sin(fixture["rotation_rad"]),
            fixture["lateral_offset_m"], places=12,
        )
        self.assertEqual([case["id"] for case in fixture["normal_sets"]],
                         ["span-enu", "three-different-vertical-planes"])
        for case in fixture["normal_sets"]:
            normals = case["normals_enu"]
            self.assertEqual(len(normals), 3)
            for i, normal in enumerate(normals):
                self.assertAlmostEqual(math.hypot(*normal), 1.0, places=12)
                for other in normals[:i]:
                    self.assertLess(abs(sum(a * b for a, b in zip(normal, other, strict=True))), 0.99)
            a, b, c = [
                [sum(n[row] * n[col] for n in normals) / len(normals) for col in range(3)]
                for row in range(3)
            ]
            det = (a[0] * (b[1] * c[2] - b[2] * c[1])
                   - a[1] * (b[0] * c[2] - b[2] * c[0])
                   + a[2] * (b[0] * c[1] - b[1] * c[0]))
            self.assertAlmostEqual(det, case["expected_determinant"], places=12)
        self.assertGreater(fixture["normal_sets"][0]["expected_determinant"], 0.0)
        self.assertEqual(fixture["normal_sets"][1]["expected_determinant"], 0.0)
