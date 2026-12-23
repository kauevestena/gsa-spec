"""Original optional tunnel generator and city board support; no new tunnel gate."""
import json
from pathlib import Path
import unittest
from test_proc_calcadas_offers import _order_key

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-tunel-handoff/0.1.0/cases.json"

class OriginalTunnelHandoff(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_original_seed_witnesses_and_city_handoff(self):
        d = self.data
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["title"], {"en-US": "Port tunnel section scan",
                                      "pt-BR": "Varredura de seção do túnel"})
        self.assertEqual((d["client_id"], d["region_id"], d["product"], d["required_capabilities"]),
                         ("university", "port", "point_cloud", ["lidar", "imu", "dmi"]))
        self.assertEqual(d["city_requirements_reference"], "PortTunnelQuality.Requirements")
        self.assertEqual([r["seed"] for r in d["offers"]], [0, 1, 11, 12, 32, 33, 34, 2001])
        ids = [f"tunnel_lining_rib_{i:02}" for i in range(1, 7)]
        for r in d["offers"]:
            with self.subTest(seed=r["seed"]):
                seed = r["seed"]
                serra = seed % 2 == 1
                variant = "tunel_serra_gallery" if serra else "tunel_port_mouth_200m"
                area = "serra_tunnel_section" if serra else "port_tunnel_section"
                n = 3 + (seed // 11) % 4
                selected = sorted(ids[i] for i in sorted(range(6), key=lambda i:
                                  (_order_key(seed, i), ids[i]))[:n])
                self.assertEqual(r, {
                    "seed": seed, "id": f"proc_tunel_{variant}_{seed}", "variant": variant,
                    "generator_area": area, "generator_feature_ids": selected,
                    "city_area": area, "city_feature_ids": [], "minimum_platform_level": 4,
                    "storage_units": 110 if serra else 90,
                    "route_estimate_seconds": 1700 if serra else 1400,
                    "base_coords": 4000+120*n, "base_xp": 175+15*n, "client_reputation": 2,
                    "calm": True, "city_due_seconds": 28800, "city_expiry_seconds": 43200,
                    "city_lidar_route_supported": area == "port_tunnel_section",
                })

    def test_board_lists_unsupported_witness_but_disables_accept(self):
        by_seed = {r["seed"]: r for r in self.data["offers"]}
        for r in self.data["board_cases"]:
            with self.subTest(case=r):
                offer = by_seed[r["seed"]]
                listed = r["port_unlocked"] and r["level4_platform_available"]
                enabled = listed and offer["city_lidar_route_supported"]
                self.assertEqual((r["listed"], r["accept_enabled"]), (listed, enabled))

if __name__ == "__main__":
    unittest.main()
