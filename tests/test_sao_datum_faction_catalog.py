import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SaoDatumFactionCatalogTest(unittest.TestCase):
    def test_original_bilingual_inventory_and_shared_roles(self):
        card = json.loads((ROOT / "fixtures/sao-datum-faction-catalog/0.1.0/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(card["scope"], "fictional_faction_catalog_only")
        self.assertEqual(card["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        expected = [
          [
            "marco_torto",
            "Crooked Benchmark Syndicate",
            "Sindicato do Marco Torto"
          ],
          [
            "cimento",
            "Cement Cartel",
            "Cartel do Cimento"
          ],
          [
            "mapa_velho",
            "Old Map Mob",
            "Máfia do Mapa Velho"
          ],
          [
            "terra_plana",
            "Flat Earth Society",
            "Sociedade da Terra Plana"
          ],
          [
            "mapafacil",
            "EasyMap Inc.",
            "MapaFácil S/A"
          ]
        ]
        actual = [[row["id"], row["name"]["en-US"], row["name"]["pt-BR"]] for row in card["factions"]]
        self.assertEqual(actual, expected)
        gameplay = (ROOT / "specs/gameplay.md").read_text(encoding="utf-8")
        for row in card["factions"]:
            with self.subTest(faction=row["id"]):
                self.assertEqual(set(row), {"id", "name", "role"})
                self.assertEqual(set(row["role"]), {"en-US", "pt-BR"})
                self.assertTrue(all(v.strip() for v in row["role"].values()))
                name, role = row["name"], row["role"]
                self.assertIn(f"| {name['en-US']} | {name['pt-BR']} | {role['en-US']} |", gameplay)

    def test_neighborhood_contact_is_not_an_encounter_or_permission_grant(self):
        card = json.loads((ROOT / "fixtures/sao-datum-faction-catalog/0.1.0/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(card["neighborhood_permission"], {
            "id": "neighborhood_association",
            "faction": False,
            "scope": "applicable_contract_and_territory",
        })
        self.assertNotIn(card["neighborhood_permission"]["id"], {row["id"] for row in card["factions"]})
        self.assertEqual(set(card), {"version", "scope", "source", "factions", "neighborhood_permission"})
