"""Original optional municipal pavement commission, not HIST-11."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures"
FIXTURE = ROOT / "proc-pavimento-handoff/0.1.0/cases.json"


class OriginalPavementHandoff(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_original_identity_routes_quotes_and_clocks(self):
        d = self.d
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["scope"], "original_optional_single_sector_reference_not_progression")
        self.assertEqual(d["title"], {"en-US": "Municipal pavement profile",
                                      "pt-BR": "Perfil municipal de pavimento"})
        self.assertEqual((d["template_id"], d["client_id"], d["product"], d["platform_level"],
                          d["required_capabilities"], d["starter_compatible"]),
                         ("PROC-PAVIMENTO", "city_hall", "pavement_profile", 6,
                          ["lidar", "camera"], False))
        self.assertEqual((d["required_features"], d["story_prerequisites"], d["story_unlocks"]), ([], [], []))
        self.assertEqual((d["base_xp"], d["client_reputation"]), (240, 3))
        routes = ["old_center", "port", "waterfront", "serra"]
        sectors = json.loads((ROOT / "hist-11-sector-geometry/0.1.0/expected.json").read_text())["sectors"]
        for i, r in enumerate(d["routes"]):
            region = routes[i]
            self.assertEqual(r, {"region": region, "variant": f"pavimento_{region}_corridor",
                                 "area": f"pavement_corridor_{region}",
                                 "surface_id": ["old_center_ring_surface", "port_tunnel_mouth_surface",
                                                "waterfront_promenade_surface", "serra_works_surface"][i],
                                 "route_estimate_seconds": [900, 1050, 1100, 1350][i],
                                 "storage_units": [160, 180, 180, 210][i],
                                 "city_sector": f"final_sector_{region}"})
            self.assertIn(r["city_sector"], sectors)
            due = max(18000, r["route_estimate_seconds"] * 5)
            city_due = max(due, 28800)
            self.assertEqual(d["clock"], dict(generator_due_after=due,
                                             generator_expires_after=due + 7200,
                                             city_due_after=city_due, city_expires_after=city_due + 14400))
        self.assertEqual(len(d["offers"]), 6)
        for r in d["offers"]:
            seed = r["seed"]
            self.assertEqual(r["region"], r["region_override"] or routes[seed % 4])
            self.assertEqual(r["base_coords"], 9200 + 150 * (seed % 5))
            self.assertEqual(r["calm"], r["force_calm"] or seed % 3 == 0)

    def test_board_transfer_and_prepared_office_are_distinct(self):
        routes = [r["region"] for r in self.d["routes"]]
        self.assertEqual(len(self.d["board"]), 4)
        for r in self.d["board"]:
            self.assertEqual(r["offered_regions"], [region for region in routes if region in r["unlocked_regions"]]
                             if r["mounted_owned"] and r["mounted_level"] >= 6 else [])
        self.assertEqual(len(self.d["upload_cases"]), 7)
        for r in self.d["upload_cases"]:
            self.assertEqual(r["allowed"], r["distance_to_pad_m"] <= 5 and abs(r["speed_mps"]) <= .5
                             and r["correct_sector"] and r["mode"] == "van")
        self.assertEqual(len(self.d["office_cases"]), 5)
        for r in self.d["office_cases"]:
            self.assertEqual(r["approved"], r["pending_returns"] == 0 and r["selected_uploaded_slices"] > 0
                             and r["prepared_cloud_pass"] and r["prepared_pavement_pass"])
