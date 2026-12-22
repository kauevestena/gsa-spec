"""Check that the original elapsed receipt deadline never follows the lane clock."""
import json
from pathlib import Path
import unittest


class OriginalBusDeliveryClock(unittest.TestCase):
    def test_original_bus_delivery_clock(self):
        base = Path(__file__).resolve().parents[1] / "fixtures"
        case = json.loads((base / "hist-05-delivery-clock/0.1.0/cases.json").read_text(encoding="utf-8"))
        lane = json.loads((base / "hist-05-lane-window/0.1.0/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(case["mission"], lane["mission"])
        self.assertEqual(case["original_revision"], lane["original_revision"])
        accept, due, expires = (case[x] for x in ("accepted_calendar_seconds", "due_after_seconds", "expires_after_seconds"))
        self.assertEqual((accept, due, expires), (22 * 3600, 30 * 3600, 36 * 3600))
        self.assertEqual({r["id"]: r["calendar_seconds"] for r in case["cases"]}, {
            "accept-day-one-22": accept, "day-two-10": 86400 + 36000, "day-two-16": 86400 + 57600,
            "due-day-three-04": accept + due, "one-second-late": accept + due + 1,
            "expiry-at-reopening": accept + expires, "one-second-after-expiry": accept + expires + 1,
        })
        self.assertEqual(len(case["cases"]), 7)
        for row in case["cases"]:
            with self.subTest(case=row["id"]):
                now = row["calendar_seconds"]
                clock = now % lane["day_seconds"]
                self.assertIs(lane["opens_at_second"] <= clock < lane["closes_at_second"], row["lane_open"])
                elapsed = now - accept
                delivery = "expired" if elapsed > expires else ("late" if elapsed > due else "on_time")
                self.assertEqual(delivery, row["delivery_clock"])
        print("GSA_SPEC_HIST05_ORIGINAL_DELIVERY_CLOCK_PASS 7")
