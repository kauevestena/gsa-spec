"""The optional park generator's sample clock is not its city-board clock."""
from __future__ import annotations

import json
from pathlib import Path
import unittest


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def clock_label(seconds: int) -> list:
    day, second = divmod(seconds, 86400)
    hour, remainder = divmod(second, 3600)
    return [day, f"{hour:02d}:{remainder // 60:02d}"]


class ParkOfferClockExamples(unittest.TestCase):
    def test_original_paths_and_day_rollovers_remain_distinct(self):
        clock = json.loads((FIXTURES / "proc-parque-clock/0.1.0/cases.json").read_text())
        shared = json.loads((FIXTURES / "proc-parque-offers/0.1.0/offers.json").read_text())
        self.assertEqual(clock["source_revision"], shared["source_revision"])
        self.assertEqual(clock["template_id"], shared["template_id"])
        self.assertEqual(clock["units"], "game_seconds")
        self.assertEqual(clock["scope"], "original_park_clock_examples_not_delivery_or_progression")
        self.assertEqual({v["id"]: v["route_estimate_seconds"] for v in clock["variants"]},
                         {"park_calm_inner": 900, "park_calm_perimeter": 1200})
        self.assertEqual({row["variant"] for row in shared["offers"]},
                         {row["id"] for row in clock["variants"]})
        self.assertEqual([c["path"] for c in clock["cases"]],
                         ["standalone_generator", "city_board", "city_board"])
        for variant in clock["variants"]:
            standalone_due = max(7200, variant["route_estimate_seconds"] * 4)
            board_due = max(28800, standalone_due)
            offsets = {"standalone_generator": (standalone_due, standalone_due + 5400),
                       "city_board": (board_due, board_due + 14400)}
            self.assertEqual(offsets["city_board"], (shared["city_board_due_seconds"],
                                                       shared["city_board_expiry_seconds"]))
            for case in clock["cases"]:
                with self.subTest(variant=variant["id"], path=case["path"], accepted=case["accepted"]):
                    due, expiry = offsets[case["path"]]
                    self.assertEqual((case["due_after"], case["expires_after"]), (due, expiry))
                    self.assertEqual((case["due_at"], case["expires_at"]),
                                     (case["accepted"] + due, case["accepted"] + expiry))
                    self.assertEqual(case["due_day_time"], clock_label(case["due_at"]))
                    self.assertEqual(case["expiry_day_time"], clock_label(case["expires_at"]))
        self.assertNotEqual(clock["cases"][0]["due_day_time"], clock["cases"][1]["due_day_time"])
