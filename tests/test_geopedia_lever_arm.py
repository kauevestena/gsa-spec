import hashlib
import json
import math
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class GeopediaLeverArmTest(unittest.TestCase):
    def test_bilingual_original_article_and_rotated_teaching_vector(self):
        path = ROOT / "fixtures/geopedia-lever-arm/0.1.0/catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.lever_arm")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        article = json.dumps(data["article"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(article.encode()).hexdigest(), "283e6ad955c84819d9608186288f253f755ac57670bb0013f73f544f219780a8")
        example = data["teaching_example"]
        self.assertEqual(example["scope"], "synthetic_body_vector_not_calibration_target")
        x, y, z = example["estimated_minus_physical_body_m"]
        self.assertEqual((x, y, z), (0.1, 0, 0))
        self.assertEqual([case["map_yaw_degrees"] for case in example["cases"]], [0, 90])
        for case in example["cases"]:
            a = math.radians(case["map_yaw_degrees"])
            rotated = (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z)
            for expected, v in zip(case["offset_enu_m"], rotated, strict=True):
                self.assertAlmostEqual(expected, v, places=12)
            self.assertAlmostEqual(math.hypot(*rotated), 0.1, places=12)
