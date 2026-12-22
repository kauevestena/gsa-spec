"""Pin the original finale's localization without creating a campaign trigger."""
import json
from pathlib import Path
import unittest


class OriginalFinaleBriefing(unittest.TestCase):
    def test_card_preserves_both_original_messages(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-11-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-11", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "The Great Survey",
                "summary": "Survey arterial corridors across all 4 regions of São Datum using the Engineering MMS Van.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "O Grande Levantamento",
                "summary": "Cubra os corredores viários nas 4 regiões de São Datum com a Van MMS de Engenharia.",
            },
        })
        self.assertIn(f"../{relative}", (root / "specs/progression.md").read_text(encoding="utf-8"))
        print("GSA_SPEC_HIST11_ORIGINAL_BRIEFING_PASS 2")
