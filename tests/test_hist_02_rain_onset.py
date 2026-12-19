"""Replay the pinned original GSA HIST-02 weather transition."""
from pathlib import Path
import json
import unittest


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-02-rain-onset/cases.json"
THREE_GAME_HOURS = 3 * 3600


def starts_rain(case):
    """Return whether the original scheduled rain starts on this sample."""
    now = case["current_game_seconds"]
    return (
        case["mission"] == "HIST-02"
        and case["active"]
        and not case["already_raining"]
        and now >= case["accepted_game_seconds"] + THREE_GAME_HOURS
        and now <= case["expiry_game_seconds"]
    )


class Hist02RainOnset(unittest.TestCase):
    def test_pinned_weather_boundaries(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["contract"], "hist-02-original-rain-onset")
        self.assertEqual(data["unit"], "elapsed game-calendar seconds")
        self.assertEqual(len({case["id"] for case in data["cases"]}), 11)
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                self.assertIs(starts_rain(case), case["starts_rain"])

    def test_calendar_origin_and_exposure_count_do_not_change_onset(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        for case in data["cases"]:
            shifted = case.copy()
            for field in ["accepted_game_seconds", "expiry_game_seconds", "current_game_seconds"]:
                shifted[field] += 2 * 86400 + 3600
            for count in [0, 1, 2, 24]:
                with self.subTest(case=case["id"], exposures=count):
                    shifted["exposure_count"] = count
                    self.assertIs(starts_rain(shifted), case["starts_rain"])
