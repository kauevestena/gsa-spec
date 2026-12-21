import hashlib
import json
from pathlib import Path
import unittest


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/campaign-mentor-voices/0.1.0/catalog.json"


class CampaignMentorVoicesTest(unittest.TestCase):
    def test_exact_bilingual_content_and_speakers(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["version"], "0.1.0")
        self.assertEqual(data["scope"], "read_only_campaign_cues")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual([(row["id"], row["speaker_id"]) for row in data["cues"]], [
            ("npc_dona_clara_office_greeting", "dona_clara"),
            ("npc_eng_arnaldo_workshop", "eng_arnaldo"),
            ("npc_inspetora_bia_qc", "inspetora_bia"),
        ])
        encoded = json.dumps(data["cues"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(encoded.encode()).hexdigest(), "f909aa8e64fd3e2c9e2bf78760ab05903f4183aa097dfabb3ec5bdb08ca5963a")

    def test_reference_contains_no_advancement_actions(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(set(data), {"version", "source", "scope", "cues"})
        for cue in data["cues"]:
            self.assertEqual(set(cue), {"id", "program_id", "speaker_id", "text"})
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
