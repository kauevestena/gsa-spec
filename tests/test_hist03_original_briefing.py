"""Pin the original Accessible sidewalk localization without creating a campaign trigger."""
import json
from pathlib import Path
import unittest


class OriginalAccessibleSidewalkBriefing(unittest.TestCase):
    def test_card_preserves_both_original_messages(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-03-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-03", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Accessible sidewalk",
                "summary": "Measure 8 sidewalk width and curb segments by bicycle using supplied local control planes; unlocks the scooter.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Calçada Acessível",
                "summary": "Medir 8 segmentos de largura e degrau de calçada de bicicleta usando planos de controle locais fornecidos; libera a motoneta.",
            },
        })
        self.assertIn(f"../{relative}", (root / "specs/progression.md").read_text(encoding="utf-8"))
        print("GSA_SPEC_HIST03_ORIGINAL_BRIEFING_PASS 2")
