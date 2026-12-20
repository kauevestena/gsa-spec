import json
from pathlib import Path
import unittest


class FinaleCalendarWindowTest(unittest.TestCase):
    def test_original_accepted_calendar_window(self):
        root = Path(__file__).resolve().parents[1] / "fixtures/hist-11-calendar-window/0.1.0"
        data = json.loads((root / "inputs.json").read_text())
        expected = json.loads((root / "expected.json").read_text())
        self.assertEqual(data["suite"], expected["suite"])
        self.assertEqual(data["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["mission"], "HIST-11")
        self.assertEqual(data["clock"], "in_game_calendar_seconds")
        self.assertEqual(
            (data["recommended_elapsed_s"], data["expiry_elapsed_s"],
             data["penalty_per_late_hour"], data["penalty_cap"]),
            (24 * 3600, 30 * 3600, 0.05, 0.5),
        )
        seen = []
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                seen.append(case["id"])
                elapsed = case["office_s"] - case["accepted_s"]
                self.assertGreaterEqual(elapsed, 0)
                due, expiry = data["recommended_elapsed_s"], data["expiry_elapsed_s"]
                window = "expired" if elapsed > expiry else "late" if elapsed > due else "on_time"
                result = expected["cases"][case["id"]]
                self.assertEqual(window, result["window"])
                if window == "expired":
                    self.assertIsNone(result["late_coords_fraction"])
                else:
                    late_hours = max(0, elapsed - due) / 3600
                    fraction = min(data["penalty_cap"], data["penalty_per_late_hour"] * late_hours)
                    self.assertAlmostEqual(fraction, result["late_coords_fraction"], places=12)
        self.assertCountEqual(seen, expected["cases"])
        self.assertEqual(len(seen), 8)
