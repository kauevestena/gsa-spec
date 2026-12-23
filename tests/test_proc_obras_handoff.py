"""Pinned original generator-to-city handoff; no density or physics override."""
import json
from pathlib import Path
import unittest
from test_proc_calcadas_offers import _order_key

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-obras-handoff/0.1.0/cases.json"


class OriginalWorksHandoff(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_named_offer_and_city_replaces_template_requirements(self):
        self.assertEqual(self.d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.d["title"], {"en-US": "Serra earthworks point cloud",
                                          "pt-BR": "Nuvem de terraplenagem na Serra"})
        self.assertEqual((self.d["client_id"], self.d["product"], self.d["required_capabilities"]),
                         ("construction_corp", "point_cloud", ["lidar", "imu", "dmi"]))
        rows = self.d["offers"]
        self.assertEqual([r["seed"] for r in rows], [0, 1, 11, 12, 32, 33, 34, 2001])
        ids = [f"serra_slope_cut_{i:02}" for i in range(1, 5)] + [f"serra_ground_plane_{i:02}" for i in range(1, 3)]
        for r in rows:
            seed = r["seed"]
            wall = seed % 2
            variant = "obras_retaining_wall" if wall else "obras_slope_earthworks"
            count = 3 + (seed // 11) % 4
            selected = sorted(ids[i] for i in sorted(range(6), key=lambda i:
                              (_order_key(seed, i), ids[i]))[:count])
            self.assertEqual(r, {"seed": seed, "id": f"proc_obras_{variant}_{seed}",
                "variant": variant, "generator_area": "serra_retaining_corridor" if wall else "serra_earthworks_cut",
                "generator_feature_ids": selected, "city_area": "serra_earthworks_cut", "city_feature_ids": [],
                "minimum_platform_level": 5, "storage_units": 150 if wall else 120,
                "route_estimate_seconds": 2100 if wall else 1800, "base_coords": 7000+120*count,
                "base_xp": 175+15*count, "client_reputation": 2})

    def test_upload_and_office_gates_remain_separate(self):
        for r in self.d["upload_cases"]:
            with self.subTest(case=r["id"]):
                self.assertEqual(r["allowed"], r["distance_to_pad_m"] <= 5 and abs(r["speed_mps"]) <= .5
                                 and r["correct_sector"] and r["platform_level"] >= 5)
        for r in self.d["office_cases"]:
            with self.subTest(case=r["id"]):
                self.assertEqual(r["approved"], r["pending_returns"] == 0
                                 and r["selected_calibrated_slices"] > 0 and r["accepted_points"] > 0
                                 and r["prepared_cloud_pass"])


if __name__ == "__main__":
    unittest.main()
