"""Keep the original HIST-05 locale presentation separate from runtime rules."""
import json
from pathlib import Path
import unittest


class OriginalBusBriefing(unittest.TestCase):
    def test_card_preserves_both_original_messages(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-briefing/0.1.0/card.json"
        card = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-05", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Bus Corridor 360°",
                "summary": "Map the Waterfront & Port transit corridor (360° off-peak window 10:00–16:00) to unlock the Kombi.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Corredor de Ônibus 360°",
                "summary": "Mapeie o corredor da Orla e Porto em 360° fora do pico (10h–16h) para liberar a Kombi.",
            },
        })
        print("GSA_SPEC_HIST05_ORIGINAL_BRIEFING_PASS 2")
