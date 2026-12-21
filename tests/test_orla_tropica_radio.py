import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/orla-tropica-radio/0.1.0/catalog.json"
ORIGINAL_SHA256 = "149db45dbfdefaf8b4d85ea85362ed6cca8d8c8f545e32d3202266c7049b5925"


class OrlaTropicaRadioTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_preserves_original_station_speaker_voices_and_order(self):
        self.assertEqual(self.data["version"], "0.1.0")
        self.assertEqual(self.data["scope"], "read_only_transcripts")
        self.assertEqual(self.data["source"], {
            "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
            "catalog": "src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs",
        })
        self.assertEqual((self.data["station_id"], self.data["speaker_id"]),
                         ("radio_orla_tropica", "dj_sol"))
        self.assertEqual(self.data["station"], {
            "en-US": "Tropica Waterfront FM", "pt-BR": "Orla Trópica FM"
        })
        programs = self.data["programs"]
        self.assertEqual([row["id"] for row in programs], [
            "radio_orla_01_morning_breeze", "radio_orla_02_rain_alert", "radio_orla_03_sunset_session"
        ])
        lines = "\n".join(row["transcript"][locale] for row in programs for locale in ("en-US", "pt-BR"))
        self.assertEqual(hashlib.sha256(lines.encode("utf-8")).hexdigest(), ORIGINAL_SHA256)

    def test_archive_note_and_no_mission_or_playback_data(self):
        self.assertEqual(set(self.data), {"version", "source", "scope", "station_id",
                                         "speaker_id", "station", "archive_note", "programs"})
        note = self.data["archive_note"]
        self.assertEqual(set(note), {"en-US", "pt-BR"})
        self.assertIn("not live weather, audio", note["en-US"])
        self.assertIn("Não é previsão ao vivo, áudio", note["pt-BR"])
        for row in self.data["programs"]:
            self.assertEqual(set(row), {"id", "heading", "transcript"})
            for field in ("heading", "transcript"):
                self.assertEqual(set(row[field]), {"en-US", "pt-BR"})
                self.assertTrue(all(isinstance(x, str) and x.strip() == x and len(x) > 5
                                    for x in row[field].values()))
