import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-campaign-commissioners/0.1.0/catalog.json"


class OriginalCampaignCommissionersTest(unittest.TestCase):
    def test_original_city_clients_and_lead_speakers(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        expected = [
            ("HIST-01", 1, "city_hall", "dona_clara"),
            ("HIST-02", 1, "city_hall", "eng_arnaldo"),
            ("HIST-03", 1, "university", "inspetora_bia"),
            ("HIST-04", 1, "city_hall", "eng_arnaldo"),
            ("HIST-05", 2, "city_hall", "mestre_bastos"),
            ("HIST-06", 2, "university", "dona_clara"),
            ("HIST-07", 2, "university", "eng_arnaldo"),
            ("HIST-08", 2, "city_hall", "inspetora_bia"),
            ("HIST-09", 2, "city_hall", "mestre_bastos"),
            ("HIST-10", 3, "city_hall", "dona_clara"),
            ("HIST-11", 3, "city_hall", "eng_arnaldo"),
        ]
        actual = [(r["mission_id"], r["act"], r["client_id"], r["proposal_speaker_id"]) for r in data["missions"]]
        self.assertEqual(actual, expected)
        self.assertEqual(sum(r["client_id"] == "city_hall" for r in data["missions"]), 8)

    def test_five_beat_roles_do_not_define_reward_or_location(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_playable_city_commissioner_and_authored_speaker_reference_only")
        self.assertEqual(set(data), {"version", "scope", "source", "missions"})
        for row in data["missions"]:
            self.assertEqual(set(row), {"mission_id", "act", "client_id", "proposal_speaker_id",
                                        "preparation_speaker_id", "technical_discovery_speaker_id",
                                        "correction_speaker_id", "delivery_speaker_id"})
            self.assertEqual(row["proposal_speaker_id"], row["delivery_speaker_id"])
            self.assertEqual(row["preparation_speaker_id"], "dona_clara")
            self.assertEqual(row["technical_discovery_speaker_id"], "eng_arnaldo")
            self.assertEqual(row["correction_speaker_id"], "inspetora_bia")
            self.assertNotEqual(row["client_id"], row["proposal_speaker_id"])
        self.assertIn("original-campaign-commissioners/0.1.0/catalog.json", (ROOT / "specs/progression.md").read_text())
