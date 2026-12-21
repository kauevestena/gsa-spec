import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class GeopediaImuInsTest(unittest.TestCase):
    def test_bilingual_archive_and_uncorrected_yaw_example(self):
        path = ROOT / "fixtures/geopedia-imu-ins/0.1.0/catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.imu_ins")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        archive = json.dumps(data["article"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(archive.encode()).hexdigest(), "ec9e03c9ac0fa9b316153dfc1cdc5e7f1171b900b4dcf6a7fad2656fbe984846")
        example = data["teaching_example"]
        self.assertEqual(example["scope"], "synthetic_yaw_bias_not_solver_or_mission_gate")
        self.assertEqual(example["gyro_bias_rad_s"], 0.01)
        self.assertEqual([case["elapsed_s"] for case in example["cases"]], [0, 5, 10])
        for case in example["cases"]:
            self.assertAlmostEqual(case["yaw_error_rad"], case["elapsed_s"] * example["gyro_bias_rad_s"], places=12)
