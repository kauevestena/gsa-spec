"""Pin both original drainage briefing strings, independently of the rain and delivery clocks."""
import json
from pathlib import Path
import unittest


class OriginalDrainageBriefing(unittest.TestCase):
    def test_card_preserves_both_original_locales(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-02-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-02", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Lost storm drains",
                "summary": "Inventory 12 storm drains on the handcart before announced rain degrades image quality; unlocks the bicycle purchase.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Bueiros Perdidos",
                "summary": "Inventariar 12 bocas de lobo com o carrinho antes que a chuva anunciada degrade a qualidade das imagens; libera a compra da bicicleta.",
            },
        })
        self.assertIn(f"../{relative}", (root / "specs/progression.md").read_text(encoding="utf-8"))
        print("GSA_SPEC_HIST02_ORIGINAL_BRIEFING_PASS 2")
