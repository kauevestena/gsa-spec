import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/fleet-cosmetic-catalog/0.1.0/catalog.json"


class FleetCosmeticCatalogTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_exact_original_rows_are_not_live_economy_or_science(self):
        expected = [
            ("paint_geodetic_yellow", "paint", 0, "yellow"),
            ("paint_cobalt_fleet", "paint", 60, "cobalt"),
            ("paint_terracotta_stripe", "paint", 90, "terracotta"),
            ("sticker_compass_rose", "sticker", 0, "compass"),
            ("sticker_gnss_badge", "sticker", 40, "gnss"),
            ("sticker_chicken_mascot", "sticker", 75, "gimbalina"),
            ("horn_standard", "horn", 0, "beep"),
            ("horn_cackle", "horn", 45, "cackle"),
            ("horn_air_chime", "horn", 70, "chime"),
        ]
        self.assertEqual(set(self.catalog), {"version", "original_revision", "defaults", "entries"})
        self.assertEqual(self.catalog["version"], "0.1.0")
        self.assertEqual(self.catalog["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        rows = self.catalog["entries"]
        self.assertEqual([
            (row["id"], row["kind"], row["reference_price_coords"], row["visual_tag"])
            for row in rows
        ], expected)
        for row in rows:
            self.assertEqual(set(row), {"id", "kind", "title_key", "reference_price_coords", "visual_tag"})
            local_id = row["id"].removeprefix(row["kind"] + "_")
            self.assertEqual(row["title_key"], f"cosmetic.{row['kind']}.{local_id}")

    def test_only_the_default_in_each_slot_is_free(self):
        rows = self.catalog["entries"]
        defaults = self.catalog["defaults"]
        self.assertEqual(set(defaults), {"paint", "sticker", "horn"})
        self.assertEqual(len({row["id"] for row in rows}), 9)
        self.assertEqual(defaults, {
            row["kind"]: row["id"] for row in rows if row["reference_price_coords"] == 0
        })
        for kind in defaults:
            group = [row for row in rows if row["kind"] == kind]
            self.assertEqual(len(group), 3)
            self.assertEqual(sum(row["reference_price_coords"] == 0 for row in group), 1)
