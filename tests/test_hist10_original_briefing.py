"""Pin the original Ghost Construction localization without creating a campaign trigger."""
import json
from pathlib import Path
import unittest


class OriginalGhostConstructionBriefing(unittest.TestCase):
    def test_card_preserves_both_original_messages(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-10-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-10", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Ghost Construction",
                "summary": "Map the clandestine perimeter under faction pressure to unlock the Engineering MMS Van.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Obra Fantasma",
                "summary": "Mapeie o perímetro clandestino para desbloquear a Van MMS de Engenharia.",
            },
        })
        self.assertIn(f"../{relative}", (root / "specs/progression.md").read_text(encoding="utf-8"))
        print("GSA_SPEC_HIST10_ORIGINAL_BRIEFING_PASS 2")
