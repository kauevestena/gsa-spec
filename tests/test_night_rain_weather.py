import json
from pathlib import Path
import unittest


class NightRainWeatherTest(unittest.TestCase):
    def test_original_start_and_manual_toggle(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/hist-08-rain-weather/0.1.0/cases.json"
        fixture = json.loads(path.read_text())
        self.assertEqual(fixture["suite"], "hist-08-rain-weather/0.1.0")
        self.assertEqual(fixture["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(fixture["clock"], "in_game_calendar_seconds")
        self.assertEqual((fixture["start_hour"], fixture["forced_intensity"],
                          fixture["toggle_intensity_when_wet"]), (21, 0.8, 0.75))

        day_seconds = 86400
        start = fixture["start_hour"] * 3600
        self.assertEqual(len(fixture["acceptance"]), 4)
        for case in fixture["acceptance"]:
            with self.subTest(case=case["id"]):
                before = case["before_s"]
                accepted = before + (start - before % day_seconds) % day_seconds
                self.assertEqual(accepted, case["accepted_s"])
                self.assertEqual(accepted % day_seconds, start)
                self.assertLess(accepted - before, day_seconds)

        self.assertEqual(len(fixture["manual_weather"]), 5)
        for case in fixture["manual_weather"]:
            with self.subTest(case=case["id"]):
                active_after_advancing = case["active"] and case["now_s"] <= case["expiry_s"]
                locked = case["mission"] == "HIST-08" and active_after_advancing
                raining = case["was_raining"] if locked else not case["was_raining"]
                intensity = case["old_intensity"] if locked else (
                    fixture["toggle_intensity_when_wet"] if raining else 0.0
                )
                self.assertEqual((locked, raining, intensity),
                                 (case["locked"], case["raining"], case["intensity"]))
