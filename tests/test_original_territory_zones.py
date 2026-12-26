import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/original-territory-zones/0.1.0/catalog.json"


class OriginalTerritoryZones(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_original_rectangles_and_region_ids(self):
        self.assertEqual(self.catalog["scope"], "original_region_filtered_zone_membership_only")
        self.assertEqual(self.catalog["source"], {
            "revision": "1f7aa32c804eb4b7e59c6071059f27b480e4560a7b",
            "blob": "5541f92d766a5f6a7485dcb22b16a40527af2a10",
            "path": "src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs",
            "catalog": "FactionCatalog.DefaultTerritoryZones",
            "lookup": "FactionCatalog.FindZonesContaining",
        })
        self.assertEqual(self.catalog["bounds_order"], ["min_east","min_north","max_east","max_north"])
        expected = [
            ("zone_old_center_ring","old_center","mapa_velho",[500320,7400320,500820,7400820]),
            ("zone_old_center_marco","old_center","marco_torto",[500040,7400420,500300,7400820]),
            ("zone_port_cimento","port","cimento",[500040,7401040,500480,7401520]),
            ("zone_port_mapafacil","port","mapafacil",[500500,7401040,500980,7401960]),
            ("zone_waterfront_terra_plana","waterfront","terra_plana",[501040,7400040,501500,7400500]),
            ("zone_waterfront_marco","waterfront","marco_torto",[501520,7400120,501960,7400920]),
            ("zone_hills_cimento","hills","cimento",[501050,7401050,501500,7401500]),
            ("zone_hills_terra_plana","hills","terra_plana",[501520,7401050,501960,7401900]),
            ("zone_serra_cimento","serra","cimento",[501050,7401050,501480,7401480]),
            ("zone_serra_terra_plana","serra","terra_plana",[501520,7401050,501960,7401520]),
            ("zone_serra_divisas_marco","serra","marco_torto",[501280,7401540,501940,7401940]),
            ("zone_serra_tunnel_mafia","serra","mapa_velho",[501020,7401680,501260,7401960]),
            ("zone_serra_ridge_mapafacil","serra","mapafacil",[501020,7401490,501270,7401670]),
        ]
        self.assertEqual([(z["zone_id"], z["region_id"], z["faction_id"], z["bounds_enu_m"])
                          for z in self.catalog["zones"]], expected)
        self.assertIn("original-territory-zones/0.1.0/catalog.json",
                      (ROOT / "specs/gameplay.md").read_text(encoding="utf-8"))

    def test_region_filter_and_inclusive_edges(self):
        def contains(region, east, north):
            return [z["zone_id"] for z in self.catalog["zones"]
                    if z["region_id"] == region
                    and z["bounds_enu_m"][0] <= east <= z["bounds_enu_m"][2]
                    and z["bounds_enu_m"][1] <= north <= z["bounds_enu_m"][3]]
        probes = self.catalog["probes"]
        self.assertEqual(len(probes),17)
        for p in probes:
            self.assertEqual(contains(p["region_id"],p["east_m"],p["north_m"]),p["zone_ids"])
        for z in self.catalog["zones"]:
            a,b,c,d = z["bounds_enu_m"]
            zone,region = z["zone_id"],z["region_id"]
            for e,n in [(a,b),(a,d),(c,b),(c,d)]:
                self.assertIn(zone,contains(region,e,n))
            for e,n in [(a-.01,b),(c+.01,d),(a,b-.01),(c,d+.01)]:
                self.assertNotIn(zone,contains(region,e,n))
        self.assertNotEqual(contains("hills",501100,7401100),contains("serra",501100,7401100))
        self.assertEqual(contains("serra",501490,7401490),[])
        self.assertEqual(contains("unknown",501100,7401100),[])
