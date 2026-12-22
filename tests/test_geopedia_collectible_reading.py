import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class GeopediaCollectibleReadingTest(unittest.TestCase):
    def test_original_text_and_crosswalk_remain_distinct(self):
        index = read("fixtures/geopedia-original-index/0.1.0/catalog.json")
        archive = read("fixtures/geopedia-collectible-reading/0.1.0/catalog.json")
        self.assertEqual(archive["scope"], "original_read_only_articles_not_collectible_awards")
        for key, value in index["source"].items():
            self.assertEqual(archive["source"][key], value)
        linked = [
            e for e in index["entries"] if e["status"] == "related_collectible_not_article"
        ]
        self.assertEqual(len(archive["entries"]), 8)
        for item, link in zip(archive["entries"], linked, strict=True):
            with self.subTest(concept=item["concept"]):
                self.assertEqual(item["concept"], link["concept"])
                self.assertEqual(item["original_entry_id"], "geopedia_" + link["concept"])
                self.assertEqual(item["related_collectible_id"], link["related_id"])
                self.assertEqual(item["article"]["title"], link["original_title"])
                self.assertEqual(set(item["article"]), {"title", "example", "unit_effect", "model_limit"})
                for localized in item["article"].values():
                    self.assertEqual(set(localized), {"en-US", "pt-BR"})
                    self.assertTrue(all(isinstance(text, str) and text.strip() for text in localized.values()))

    def test_original_fields_match_the_two_pinned_locales(self):
        archive = read("fixtures/geopedia-collectible-reading/0.1.0/catalog.json")
        original = json.dumps(archive["entries"], ensure_ascii=False, separators=(",", ":"), sort_keys=True)
        self.assertEqual(
            hashlib.sha256(original.encode("utf-8")).hexdigest(),
            "7edd94896a7050fca1e76bb0adf1f1e951ae37f7d000823a35b65d3862fb2fb2",
        )

    def test_landmark_description_agrees_with_existing_occupation_hold(self):
        archive = read("fixtures/geopedia-collectible-reading/0.1.0/catalog.json")
        occupation = read("fixtures/survey-landmark-occupation/0.1.0/cases.json")
        zero = archive["entries"][0]
        clock = archive["entries"][1]
        self.assertEqual(
            occupation["rules"]["active_entries"][zero["related_collectible_id"]], zero["original_entry_id"]
        )
        self.assertEqual(
            occupation["rules"]["active_entries"][clock["related_collectible_id"]], clock["original_entry_id"]
        )
        seconds = int(occupation["rules"]["minimum_hold_s"])
        self.assertIn(f"{seconds}-second", zero["article"]["unit_effect"]["en-US"])
        self.assertIn(f"{seconds} segundos", zero["article"]["unit_effect"]["pt-BR"])
