"""Prepared original-domain cases, not a simulation of an occupied port site."""
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures"
REFERENCE = ROOT / "survey-landmark-occupation/0.1.0/cases.json"


def evaluate(case, rules):
    mark = case["landmark_id"]
    e, n, _h = case["offset_enu_m"]
    reason = None
    if mark not in rules["active_entries"]:
        reason = "collectible.region_locked_until_expansion"
    elif case["blocked"]:
        reason = "collectible.area_temporarily_blocked"
    elif math.hypot(e, n) > rules["horizontal_radius_m"]:
        reason = "collectible.landmark.too_far"
    elif case["occupation_s"] + rules["time_tolerance_s"] < rules["minimum_hold_s"]:
        reason = "collectible.landmark.occupation_too_short"
    if reason:
        return dict(eligible=False, duplicate=False, reward_coords=0, reason=reason, unlocked_entry=None)
    if mark in case["previously_occupied"]:
        return dict(eligible=True, duplicate=True, reward_coords=0,
                    reason="collectible.already_claimed", unlocked_entry=None)
    return dict(eligible=True, duplicate=False, reward_coords=rules["reward_coords"],
                reason=None, unlocked_entry=rules["active_entries"][mark])


class LandmarkOccupationReference(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REFERENCE.read_text(encoding="utf-8"))
        cls.rules = cls.data["rules"]
        cls.names = json.loads((ROOT / "survey-landmark-catalog/0.1.0/catalog.json").read_text(encoding="utf-8"))

    def test_original_active_entries_and_scope(self):
        self.assertEqual(self.data["original_revision"], self.names["source"]["original_revision"])
        self.assertEqual(set(self.rules["active_entries"]), {
            row["id"] for row in self.names["landmarks"] if row["region"] == "old_center"
        })
        self.assertEqual((self.rules["horizontal_radius_m"], self.rules["minimum_hold_s"],
                          self.rules["time_tolerance_s"], self.rules["reward_coords"]), (4, 5, 1e-9, 25))
        self.assertEqual(len(self.data["cases"]), len({c["id"] for c in self.data["cases"]}))
        self.assertEqual(self.data["scope"], "original_prepared_landmark_occupation")

    def test_prepared_attempts(self):
        for case in self.data["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(evaluate(case, self.rules), case["expected"])

    def test_two_distinct_awards_and_repeat_after_restore(self):
        cases = {row["id"]: row for row in self.data["cases"]}
        first, other = [cases[name] for name in ("first-at-exact-hold", "other-active-mark-after-reload")]
        repeat = cases["eligible-reload-repeat"]
        self.assertEqual(other["previously_occupied"], [first["landmark_id"]])
        self.assertEqual(repeat["previously_occupied"], [first["landmark_id"]])
        outcomes = [evaluate(case, self.rules) for case in (first, repeat, other)]
        self.assertEqual([r["reward_coords"] for r in outcomes], [25, 0, 25])
        self.assertEqual(len({r["unlocked_entry"] for r in outcomes if r["unlocked_entry"]}), 2)
