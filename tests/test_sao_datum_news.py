import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "fixtures/sao-datum-news/0.1.0/catalog.json"


class SaoDatumNewsTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_preserves_pinned_station_speaker_and_original_cue_order(self):
        self.assertEqual(set(self.catalog), {
            "version", "original_revision", "station_id", "speaker_id", "station", "bulletins"
        })
        self.assertEqual(self.catalog["version"], "0.1.0")
        self.assertEqual(self.catalog["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.catalog["station_id"], "radio_sao_datum_news")
        self.assertEqual(self.catalog["speaker_id"], "anchor_lucas")
        self.assertEqual(self.catalog["station"], {
            "en-US": "São Datum News", "pt-BR": "Notícias São Datum"
        })
        self.assertEqual([row["id"] for row in self.catalog["bulletins"]], [
            "radio_news_01_calm_city_act", "radio_news_02_port_benchmarks", "radio_news_03_open_cadastre"
        ])

    def test_transcripts_are_complete_without_state_triggers(self):
        for row in self.catalog["bulletins"]:
            self.assertEqual(set(row), {"id", "headline", "text"})
            for field in ["headline", "text"]:
                self.assertEqual(set(row[field]), {"en-US", "pt-BR"})
                for localized in row[field].values():
                    self.assertIsInstance(localized, str)
                    self.assertEqual(localized, localized.strip())
                    self.assertGreater(len(localized), 12)
        port = self.catalog["bulletins"][1]["text"]
        self.assertIn("does not identify a cause", port["en-US"])
        self.assertIn("não identifica uma causa", port["pt-BR"])
