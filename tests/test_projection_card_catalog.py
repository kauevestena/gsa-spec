import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CATALOG = "fixtures/projection-card-catalog/0.1.0/catalog.json"
ORIGINAL = "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"
FIELDS = ("title", "application", "distortion")
LANGUAGES = {"en-US", "pt-BR"}


class ProjectionCardCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / CATALOG).read_text(encoding="utf-8"))

    def test_original_six_cards_in_catalog_order(self):
        self.assertEqual(set(self.catalog), {"schema_version", "scope", "source", "cards"})
        self.assertEqual(self.catalog["schema_version"], "0.1.0")
        self.assertEqual(self.catalog["scope"], "projection_card_reference_text")
        self.assertEqual(self.catalog["source"]["original_revision"], ORIGINAL)
        self.assertEqual([row["id"] for row in self.catalog["cards"]], [
            "card_mercator", "card_robinson", "card_gall_peters",
            "card_utm", "card_lambert", "card_stereographic",
        ])

    def test_each_card_has_bilingual_reference_text_only(self):
        for row in self.catalog["cards"]:
            with self.subTest(card=row["id"]):
                self.assertEqual(set(row), {"id", *FIELDS})
                for field in FIELDS:
                    self.assertEqual(set(row[field]), LANGUAGES)
                    for value in row[field].values():
                        self.assertTrue(isinstance(value, str) and value.strip() == value and value)

    def test_spec_links_fixture_and_excludes_gameplay(self):
        text = (ROOT / "specs/gameplay.md").read_text(encoding="utf-8")
        section = text.split("### Projection cards", 1)[1].split("\n##", 1)[0]
        self.assertIn("../" + CATALOG, section)
        self.assertIn(ORIGINAL, section)
        self.assertIn("does not define locations, unlocks, rewards", section)
        self.assertIn("local metric ENU", section)
