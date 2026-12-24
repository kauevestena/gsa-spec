import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/original-faction-visual-identity/0.1.0/catalog.json"
NAMES = ROOT / "fixtures/sao-datum-faction-catalog/0.1.0/catalog.json"


class OriginalFactionVisualIdentityTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_exact_original_fictional_emblems_and_clues(self):
        source = self.data["source"]
        self.assertEqual(source, {
            "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
            "path": "src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs",
            "catalog": "FactionCatalog.AllFactions",
        })
        expected = [
            ("marco_torto", "sindicato_marco_torto", "#B85D19", "#F4D35E",
             "emblem.marco_torto.bent_pin", ["clue.marco_torto.fresh_mortar", "clue.marco_torto.shifted_brass_cap"],
             ["old_center", "waterfront", "serra"]),
            ("cimento", "cartel_do_cimento", "#4A5759", "#EDAFB8",
             "emblem.cimento.mixer_cone", ["clue.cimento.wet_curb_stamp", "clue.cimento.unlisted_mixer_cone"],
             ["port", "hills", "serra"]),
            ("mapa_velho", "mafia_do_mapa_velho", "#5E503F", "#EAE0D5",
             "emblem.mapa_velho.sepia_scroll", ["clue.mapa_velho.1974_blueprint_scrap", "clue.mapa_velho.padlocked_sauna_barrier"],
             ["old_center", "port", "serra"]),
            ("terra_plana", "sociedade_terra_plana", "#2B2D42", "#8D99AE",
             "emblem.terra_plana.flat_disc", ["clue.terra_plana.leaflet_on_lens", "clue.terra_plana.portable_beacon_hum"],
             ["waterfront", "hills", "serra"]),
            ("mapafacil", "mapafacil_sa", "#1D3557", "#A8DADC",
             "emblem.mapafacil.fast_pin", ["clue.mapafacil.corporate_tire_strip", "clue.mapafacil.underbid_memo"],
             ["old_center", "port", "waterfront", "serra"]),
        ]
        actual = [(r["id"], r["code"], r["emblem"]["primary_hex"], r["emblem"]["secondary_hex"],
                   r["emblem"]["key"], r["narrative_clue_keys"], r["primary_region_ids"]) for r in self.data["factions"]]
        self.assertEqual(actual, expected)

    def test_reference_only_and_exact_existing_bilingual_ids(self):
        self.assertEqual(self.data["scope"], "original_fictional_faction_visual_identity_reference_only")
        self.assertEqual(set(self.data), {"version", "scope", "source", "factions"})
        aliases = json.loads(NAMES.read_text(encoding="utf-8"))
        self.assertEqual([r["id"] for r in self.data["factions"]], [r["id"] for r in aliases["factions"]])
        self.assertNotIn(aliases["neighborhood_permission"]["id"], {r["id"] for r in self.data["factions"]})
        for r in self.data["factions"]:
            self.assertEqual(set(r), {"id", "code", "emblem", "narrative_clue_keys", "primary_region_ids"})
            self.assertEqual(set(r["emblem"]), {"primary_hex", "secondary_hex", "key", "strictly_fictional", "uses_real_world_symbols"})
            self.assertIs(r["emblem"]["strictly_fictional"], True)
            self.assertIs(r["emblem"]["uses_real_world_symbols"], False)
        self.assertEqual(len({r["emblem"]["key"] for r in self.data["factions"]}), 5)
        self.assertIn("original-faction-visual-identity/0.1.0/catalog.json", (ROOT / "specs/gameplay.md").read_text(encoding="utf-8"))
