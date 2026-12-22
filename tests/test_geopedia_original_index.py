import collections
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INDEX = json.loads((ROOT / "fixtures/geopedia-original-index/0.1.0/catalog.json").read_text(encoding="utf-8"))


def has_title_pair(node, pair):
    if isinstance(node, dict):
        if node == pair:
            return True
        # Time synchronization stores the same bilingual heading in
        # locale-first rather than field-first order.
        if all(isinstance(node.get(locale), dict) and node[locale].get("title") == title
               for locale, title in pair.items()):
            return True
        return any(has_title_pair(value, pair) for value in node.values())
    if isinstance(node, list):
        return any(has_title_pair(value, pair) for value in node)
    return False


class OriginalGeopediaIndexTest(unittest.TestCase):
    def test_source_catalog_has_three_separate_surfaces(self):
        self.assertEqual(INDEX["scope"], "read_only_source_crosswalk_not_port_implementation")
        self.assertEqual(INDEX["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        entries = INDEX["entries"]
        self.assertEqual(len({entry["concept"] for entry in entries}), 30)
        self.assertEqual([entry["concept"] for entry in entries[:2]], ["coverage", "gnss_dgnss"])
        self.assertEqual(entries[-1]["concept"], "territory_attention")
        self.assertEqual(collections.Counter(entry["status"] for entry in entries), {
            "original_text_archived": 21,
            "related_collectible_not_article": 8,
            "held_pending_grid_choice": 1,
        })

    def test_archive_links_and_collectible_ids_preserve_bilingual_headings(self):
        for entry in INDEX["entries"]:
            with self.subTest(concept=entry["concept"]):
                titles = entry["original_title"]
                self.assertEqual(set(titles), {"en-US", "pt-BR"})
                self.assertTrue(all(len(title.strip()) > 0 for title in titles.values()))
                if entry["status"] == "held_pending_grid_choice":
                    self.assertEqual(set(entry), {"concept", "original_title", "status"})
                    self.assertEqual(entry["concept"], "lidar_density")
                    continue
                catalog = json.loads((ROOT / entry["catalog"]).read_text(encoding="utf-8"))
                if entry["status"] == "original_text_archived":
                    self.assertTrue(has_title_pair(catalog, titles))
                else:
                    self.assertIn(entry["catalog"].split("/")[1], {"survey-landmark-catalog", "projection-card-catalog"})
                    records = catalog.get("cards") or catalog["landmarks"]
                    matching = [record for record in records if record["id"] == entry["related_id"]]
                    self.assertEqual(len(matching), 1)
                    self.assertNotEqual(matching[0].get("title") or matching[0].get("name"), titles)
