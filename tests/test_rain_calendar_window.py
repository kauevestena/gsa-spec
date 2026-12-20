import json
from pathlib import Path
import unittest


class RainCalendarWindowTest(unittest.TestCase):
    def test_night_window_from_original_acceptance(self):
        p = Path(__file__).resolve().parents[1] / "fixtures/hist-08-calendar-window/0.1.0/cases.json"
        f = json.loads(p.read_text())
        self.assertEqual(f["suite"], "hist-08-calendar-window/0.1.0")
        self.assertEqual(f["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(f["clock"], "in_game_calendar_seconds")
        accepted, due, expires = f["accepted_s"], f["recommended_elapsed_s"], f["expiry_elapsed_s"]
        self.assertEqual((accepted, due, expires), (21 * 3600, 6 * 3600, 450 * 60))
        self.assertEqual(len(f["cases"]), 5)
        for case in f["cases"]:
            with self.subTest(case=case["id"]):
                elapsed = case["office_s"] - accepted
                self.assertEqual(elapsed, case["elapsed_s"])
                window = "expired" if elapsed > expires else "late" if elapsed > due else "on_time"
                self.assertEqual(window, case["window"])
                if window == "expired":
                    self.assertIsNone(case["late_coords_fraction"])
                else:
                    factor = min(0.5, max(0, elapsed - due) * 0.05 / 3600)
                    self.assertAlmostEqual(factor, case["late_coords_fraction"], places=12)
