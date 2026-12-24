import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RadioSoundtrackContract(unittest.TestCase):
    def test_shared_selection_and_playback_policy(self):
        case = json.loads((ROOT / "fixtures/radio-soundtrack/0.1.0/cases.json").read_text())
        source = json.loads((ROOT / "fixtures/original-radio-locales/0.1.0/catalog.json").read_text())
        keys = [source["off_label"]["key"]] + [s["label"]["key"] for s in source["stations"]]
        self.assertEqual(keys, [s["key"] for s in case["stations"]])
        self.assertEqual([s["selection"] for s in case["stations"]], list(range(4)))
        self.assertEqual(case["default_music_volume"], 45)
        for row in case["selection_cases"]:
            self.assertEqual((row["from"] + 1) % len(keys), row["to"])
        for row in case["playback_cases"]:
            self.assertTrue(0 <= row["music_volume"] <= 100)
            self.assertEqual(
                row["station"] != 0 and row["music_volume"] > 0 and row["authorized_local_track"],
                row["playback_allowed"],
            )
        self.assertEqual(case["tracks"], [], "No unverified recordings are shipped by this contract")
        self.assertEqual(set(case["required_track_fields"]), {
            "track_id", "station_key", "relative_path", "title", "creator",
            "rights_basis", "provenance", "sha256", "duration_s",
        })
        self.assertIn("mission_progress", case["unchanged"])
        self.assertIn("sfx_volume", case["unchanged"])


if __name__ == "__main__":
    unittest.main()
