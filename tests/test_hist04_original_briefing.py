"""Pin the original Avenue Traffic Signs localization without creating a campaign trigger."""
import json
from pathlib import Path
import unittest


class OriginalAvenueTrafficSignsBriefing(unittest.TestCase):
    def test_card_preserves_both_original_messages(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-04-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-04", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Avenue Traffic Signs",
                "summary": "Inventory 12 avenue traffic signs by scooter using local control targets; closes Act 1 and unlocks the car, Port, and Waterfront.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Placas da Avenida",
                "summary": "Inventariar 12 placas da avenida de motoneta usando controle local; conclui o Ato 1 e libera carro, Porto e Orla.",
            },
        })
        self.assertIn(f"../{relative}", (root / "specs/progression.md").read_text(encoding="utf-8"))
        print("GSA_SPEC_HIST04_ORIGINAL_BRIEFING_PASS 2")
