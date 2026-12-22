"""Witness the original travel and shutter rules without changing a runtime."""
import json
from pathlib import Path
import unittest


class OriginalBusLaneWindow(unittest.TestCase):
    def test_original_lane_and_shutter_are_separate(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/hist-05-lane-window/0.1.0/cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual((fixture["mission"], fixture["version"]), ("HIST-05", "0.1.0"))
        self.assertEqual(
            (fixture["day_seconds"], fixture["opens_at_second"], fixture["closes_at_second"]),
            (86400, 36000, 57600),
        )
        self.assertEqual(set(c["id"] for c in fixture["cases"]), {
            "before-opening", "at-opening", "before-closing", "at-closing-new-entry",
            "at-closing-exit", "at-closing-stay", "sandbox-after-hours",
            "sandbox-inside-after-hours", "open-outside-lane", "closed-unrelated-road",
            "second-day-opening", "second-day-closing",
        })
        self.assertEqual(len(fixture["cases"]), 12)
        by_id = {case["id"]: case for case in fixture["cases"]}
        for name, seconds in {
            "before-opening": 35999, "at-opening": 36000,
            "before-closing": 57599, "at-closing-new-entry": 57600,
            "at-closing-exit": 57600, "at-closing-stay": 57600,
            "sandbox-after-hours": 57600, "sandbox-inside-after-hours": 57600,
            "second-day-opening": 122400, "second-day-closing": 144000,
        }.items():
            self.assertEqual(by_id[name]["calendar_seconds"], seconds, name)
        for case in fixture["cases"]:
            with self.subTest(case=case["id"]):
                seconds = case["calendar_seconds"] % fixture["day_seconds"]
                is_open = fixture["opens_at_second"] <= seconds < fixture["closes_at_second"]
                self.assertIs(is_open, case["open"])
                closed_entry = not is_open and not case["inside"] and case["candidate_inside"]
                self.assertIs(case["sandbox"] or not closed_entry, case["entry_allowed"])
                if not is_open:
                    result = "window_closed"
                elif not case["inside"]:
                    result = "outside_lane"
                else:
                    result = "place_and_time_pass"
                self.assertEqual(result, case["capture_here"])
        print("GSA_SPEC_HIST05_LANE_WINDOW_PASS 12")
