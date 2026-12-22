"""Preserve the chosen HIST-09 title and survey subtitle as distinct labels."""
import json
from pathlib import Path
import unittest


class OriginalSerraBriefing(unittest.TestCase):
    def test_both_original_briefings_keep_the_shared_survey_subtitles(self):
        root = Path(__file__).resolve().parents[1]
        relative = "fixtures/hist-09-original-briefing/0.1.0/card.json"
        card = json.loads((root / relative).read_text(encoding="utf-8"))
        self.assertEqual(set(card), {"version", "mission", "scope", "original_revision", "locales"})
        self.assertEqual(
            (card["version"], card["mission"], card["scope"], card["original_revision"]),
            ("0.1.0", "HIST-09", "original_localized_briefing_only", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"),
        )
        self.assertEqual(card["locales"], {
            "en-US": {
                "source": "game/localization/en_US.po",
                "title": "Grilleiros in the Rearview",
                "survey_subtitle": "Serra Boundary Survey",
                "summary": "Detect displaced boundary monuments across Serra while handling rival territory attention.",
            },
            "pt-BR": {
                "source": "game/localization/pt_BR.po",
                "title": "Grileiros no Retrovisor",
                "survey_subtitle": "Levantamento de limites na Serra",
                "summary": "Identifique marcos deslocados na Serra sob pressão das facções.",
            },
        })
        source = (root / "specs/progression.md").read_text(encoding="utf-8")
        self.assertIn(f"../{relative}", source)
        for row in card["locales"].values():
            self.assertNotEqual(row["title"], row["survey_subtitle"])
            self.assertIn(f"**{row['survey_subtitle']}**", source)
        print("GSA_SPEC_HIST09_ORIGINAL_BRIEFING_PASS 2")
