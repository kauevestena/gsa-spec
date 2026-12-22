"""Pin the original Commerce Street localized card without adding a campaign trigger."""
import json
from pathlib import Path
import unittest


class OriginalCommerceStreetBriefing(unittest.TestCase):
    def test_card_preserves_both_original_messages(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-01-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-01", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Commerce Street facades",
                "summary": "Capture all 20 commerce street facades with the handcart, offload atomically, apply privacy masks, fix QC rework, and deliver."
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Fachadas da Rua do Comércio",
                "summary": "Capturar todas as 20 fachadas da Rua do Comércio com o carrinho, descarregar em segurança, aplicar máscaras de privacidade, corrigir no CQ e entregar."
            }
        })
        self.assertIn(f"../{relative}", (root / "specs/progression.md").read_text(encoding="utf-8"))
        print("GSA_SPEC_HIST01_ORIGINAL_BRIEFING_PASS 2")
