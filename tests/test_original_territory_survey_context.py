import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-territory-survey-context/0.1.0/catalog.json"
ZONES = ROOT / "fixtures/original-territory-zones/0.1.0/catalog.json"

class OriginalTerritorySurveyContext(unittest.TestCase):
    def test_exact_source_context(self):
        context = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(context["scope"], "original_territory_survey_context_reference_only")
        self.assertEqual(context["source"], {
            "revision": "1f7aa32c804eb4b7e59c6071059f27b480e4560a",
            "blob": "5541f92d766a5f6a7485dcb22b16a40527af2a10",
            "path": "src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs",
            "catalog": "FactionCatalog.DefaultTerritoryZones",
        })
        self.assertEqual(context["components"], ["east_m", "north_m", "up_m"])
        zones = json.loads(ZONES.read_text(encoding="utf-8"))["zones"]
        self.assertEqual([z["zone_id"] for z in context["zones"]], [z["zone_id"] for z in zones])
        expected = {
            "zone_old_center_ring": (["marco_old_ring_01"], [0,0,0]),
            "zone_old_center_marco": (["marco_zero_estacao","marco_pracaprata_02"], [0,0,0]),
            "zone_port_cimento": (["marco_doca_04"], [0,0,0]),
            "zone_port_mapafacil": ([], [0,0,0]),
            "zone_waterfront_terra_plana": ([], [18,-14,4.5]),
            "zone_waterfront_marco": (["marco_orla_maregrafo"], [0,0,0]),
            "zone_hills_cimento": (["marco_serra_oeste"], [0,0,0]),
            "zone_hills_terra_plana": ([], [-22,16,6]),
            "zone_serra_cimento": (["survey_control_serra_foothill"], [0,0,0]),
            "zone_serra_terra_plana": ([], [-22,16,6]),
            "zone_serra_divisas_marco": (["survey_control_serra_summit", *[f"serra_divisa_marco_{i:02d}" for i in range(1,7)]], [0,0,0]),
            "zone_serra_tunnel_mafia": ([], [0,0,0]),
            "zone_serra_ridge_mapafacil": ([], [0,0,0]),
        }
        self.assertEqual({z["zone_id"]: (z["benchmark_ids"], z["synthetic_gnss_offset_enu_m"]) for z in context["zones"]}, expected)
        self.assertEqual(sum(len(z["benchmark_ids"]) for z in context["zones"]), 14)
        self.assertEqual(sum(any(z["synthetic_gnss_offset_enu_m"]) for z in context["zones"]), 3)
        self.assertIn("original-territory-survey-context/0.1.0/catalog.json", (ROOT/"specs/gameplay.md").read_text(encoding="utf-8"))
