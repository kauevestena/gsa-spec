import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class TestTrackCueTest(unittest.TestCase):
    def test_original_arnaldo_return_pass_dialogue(self):
        data = json.loads(
            (ROOT / "fixtures/original-test-track-cue/0.1.0/cue.json").read_text(encoding="utf-8")
        )
        self.assertEqual(data, {
            "version": "0.1.0",
            "scope": "read_only_test_track_dialogue",
            "source": {
                "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
                "catalog": "src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs",
            },
            "cue": {
                "id": "act_test_track_drift",
                "program_id": "activity_test_track",
                "speaker_id": "eng_arnaldo",
                "text": {
                    "en-US": "Test track: perform a reversed return pass to resolve the lever-arm offset.",
                    "pt-BR": "Pista de testes: faça a passada de retorno invertida para fechar o vetor de braço.",
                },
            },
        })
