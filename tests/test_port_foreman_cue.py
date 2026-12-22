import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PortForemanCueTest(unittest.TestCase):
    def test_exact_original_dialogue_with_no_command_fields(self):
        data = json.loads(
            (ROOT / "fixtures/port-foreman-cue/0.1.0/cue.json").read_text(encoding="utf-8")
        )
        self.assertEqual(data, {
            "version": "0.1.0",
            "scope": "read_only_port_foreshadowing",
            "source": {
                "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
                "catalog": "src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs",
            },
            "cue": {
                "id": "npc_mestre_bastos_dock",
                "program_id": "npc_port",
                "speaker_id": "mestre_bastos",
                "text": {
                    "en-US": "If the Cement Cartel blocks the yard, switch to Calm City or return once heat cools off.",
                    "pt-BR": "Se o pessoal do Cimento fechar o pátio, acione a rota calma ou volte depois do alerta.",
                },
            },
        })
