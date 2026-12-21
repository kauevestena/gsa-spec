import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "fixtures/geodesy-fm-original/0.1.0/catalog.json"


class GeodesyFmOriginalTest(unittest.TestCase):
    def setUp(self):
        self.archive = json.loads(ARCHIVE.read_text(encoding="utf-8"))

    def test_pinned_authored_lines_and_credits(self):
        data = self.archive
        self.assertEqual(data["version"], "0.1.0")
        self.assertEqual(data["source"], {
            "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
            "catalog": "src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs",
            "first_line": 673,
            "last_line": 675,
        })
        self.assertEqual(data["station"], {"en-US": "Geodesy FM", "pt-BR": "Geodésia FM"})
        self.assertEqual(data["host"], {"en-US": "Professor Helena", "pt-BR": "Professora Helena"})
        self.assertEqual([cue["id"] for cue in data["cues"]], [
            "radio_geo_01_rtk_multipath", "radio_geo_02_lever_arm", "radio_geo_03_imu_zupt",
        ])
        self.assertEqual({(row["program_id"], row["speaker_id"]) for row in data["cues"]},
                         {("radio_geodesia_fm", "host_prof_helena")})
        text = json.dumps(data["cues"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(),
                         "5cb07853254173e7027318977c658cd6df740130d67470d76caeb31a8f46340f")

    def test_transcript_remains_read_only_and_keeps_the_stationary_note(self):
        data = self.archive
        self.assertEqual(set(data), {"version", "source", "scope", "station", "host", "cues"})
        self.assertEqual(data["scope"], "read_only_original_technical_broadcast")
        for cue in data["cues"]:
            self.assertEqual(set(cue), {"id", "program_id", "speaker_id", "text"})
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
        gameplay = (ROOT / "specs/gameplay.md").read_text(encoding="utf-8")
        self.assertIn("A traffic signal alone does not prove the vehicle stopped.", gameplay)
        self.assertIn("../fixtures/geodesy-fm-original/0.1.0/catalog.json", gameplay)
