import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class OriginalFieldDispatchTest(unittest.TestCase):
    def test_exact_bilingual_source_and_distinct_activities(self):
        path = ROOT / "fixtures/original-field-dispatch/0.1.0/catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(set(data), {"version", "scope", "source", "cues"})
        self.assertEqual((data["version"], data["scope"]), ("0.1.0", "read_only_field_dispatch"))
        self.assertEqual(data["source"], {
            "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
            "catalog": "src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs",
            "lines": [667, 671],
        })
        self.assertEqual(data["cues"], [
            {
                "id": "act_timetrial_dispatch",
                "program_id": "activity_time_trial",
                "speaker_id": "radio_dispatch",
                "text": {
                    "en-US": "Clock running: keep a steady capture pace without sacrificing frame overlap.",
                    "pt-BR": "Cronômetro ativo: mantenha velocidade segura de captura sem perder sobreposição.",
                },
            },
            {
                "id": "act_landmark_occupy",
                "program_id": "activity_landmark",
                "speaker_id": "dona_clara",
                "text": {
                    "en-US": "Hold position for five seconds over the brass cap to log the landmark in Geopedia.",
                    "pt-BR": "Permaneça imóvel por cinco segundos sobre o pino para registrar o marco na Geopédia.",
                },
            },
        ])
