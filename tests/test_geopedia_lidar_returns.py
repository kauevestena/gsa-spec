import hashlib
import json
from pathlib import Path
import unittest


class LidarReturnsGeopediaTest(unittest.TestCase):
    def test_original_article_and_its_scope(self):
        root = Path(__file__).resolve().parents[1]
        path = root / "fixtures/geopedia-lidar-returns/0.1.0/catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.lidar_returns")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        article = json.dumps(data["article"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(article.encode()).hexdigest(), "b137a4c6ea69ce7872cf8b827cae6a1ee782b50d53aadd015497f17d1aff3c81")

    def test_teaching_example_leaves_energy_for_the_third_surface(self):
        root = Path(__file__).resolve().parents[1]
        path = root / "fixtures/geopedia-lidar-returns/0.1.0/catalog.json"
        demo = json.loads(path.read_text(encoding="utf-8"))["teaching_example"]
        self.assertEqual(demo["scope"], "synthetic_zero_noise_pulse")
        self.assertEqual(demo["accepted_ranges_m"], [4, 7, 11])
        self.assertEqual(demo["maximum_trace_steps"], 3)
        self.assertEqual(demo["minimum_residual_energy"], 0.1)
        self.assertEqual(demo["vegetation_transmission"], 0.4)
        self.assertEqual(len(demo["residual_energy_after_vegetation"]), 2)
        for n, residual in enumerate(demo["residual_energy_after_vegetation"], start=1):
            self.assertAlmostEqual(residual, demo["vegetation_transmission"] ** n)
            self.assertGreater(residual, demo["minimum_residual_energy"])
