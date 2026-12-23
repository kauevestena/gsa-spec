import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-campaign-cutscenes/0.1.0/catalog.json"


class OriginalCampaignCutscenesTest(unittest.TestCase):
    def test_exact_original_cutscene_recording_metadata(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["version"], "0.1.0")
        self.assertEqual(data["scope"], "original_cutscene_recording_metadata_not_live_completion")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        expected_seconds = [30, 35, 35, 45, 50, 50, 55, 60, 65, 70, 90]
        expected_acts = [1] * 4 + [2] * 5 + [3] * 2
        self.assertEqual(len(data["missions"]), 11)
        for n, (row, act, seconds) in enumerate(zip(data["missions"], expected_acts, expected_seconds), 1):
            mid = f"HIST-{n:02}"
            self.assertEqual(row, {
                "mission_id": mid,
                "act": act,
                "id": f"cut_hist_{n:02}",
                "program_id": mid,
                "speaker_id": "narrator",
                "skippable": True,
                "fallback_seconds": seconds,
                "text": {
                    "en-US": f"Chapter {mid} cutscene: technical transition unlocking approved equipment and districts.",
                    "pt-BR": f"Cena do capítulo {mid}: transição técnica e liberação de equipamentos e setores.",
                },
            })

    def test_archive_does_not_authorize_live_progression(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(set(data), {"version", "scope", "source", "missions"})
        self.assertEqual(len({row["id"] for row in data["missions"]}), 11)
        for row in data["missions"]:
            self.assertEqual(set(row), {"mission_id", "act", "id", "program_id", "speaker_id", "skippable", "fallback_seconds", "text"})
