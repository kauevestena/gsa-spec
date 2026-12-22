import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class GimbalinaVoiceTest(unittest.TestCase):
    def test_exact_bilingual_mascot_subtitle(self):
        data = json.loads(
            (ROOT / "fixtures/gimbalina-voice/0.1.0/cue.json").read_text(encoding="utf-8")
        )
        self.assertEqual(data, {
            "version": "0.1.0",
            "scope": "read_only_mascot_subtitle",
            "source": {
                "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
                "catalog": "src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs",
            },
            "cue": {
                "id": "npc_gimbalina_calm_cluck",
                "program_id": "npc_gimbalina",
                "speaker_id": "gimbalina",
                "text": {
                    "en-US": "Steady cluck! Gimbalina stabilized the gimbal and settled optical jitter.",
                    "pt-BR": "Cocoricó estável! Gimbalina alinhou o cardã e zerou o tremor da câmera.",
                },
            },
        })
