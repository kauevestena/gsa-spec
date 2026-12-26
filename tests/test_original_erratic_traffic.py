import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "fixtures/original-erratic-traffic/0.1.0/cases.json").read_text())
RULES = DATA["rules"]


def probability(case):
    if case["protected"]:
        return 0.0
    if case["weekend"] and case["bar_distance_m"] <= RULES["bar_radius_m"]:
        return RULES["weekend_bar"]
    return RULES["night"] if case["night"] else RULES["day"]


def segment_distance(a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    square = dx*dx + dy*dy
    t = min(1, max(0, -(a[0]*dx+a[1]*dy)/square)) if square else 0
    return math.hypot(a[0]+dx*t, a[1]+dy*t)


class OriginalErraticTrafficTest(unittest.TestCase):
    def test_cues_and_probability(self):
        self.assertEqual(DATA["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(DATA["scope"], "original_city_traffic_prepared_reference_not_mission_gate")
        self.assertEqual(RULES, dict(day=.02, night=.08, weekend_bar=.12, bar_radius_m=85,
                                    warning_physical_s=2.5, infraction_probability=.2, blitz_radius_m=10.5,
                                    respawn_min_player_distance_m=80, respawn_min_segment_m=12,
                                    respawn_min_vehicle_spacing_m=8))
        self.assertEqual(DATA["cues"]["warning"]["en"], "Unsteady driver nearby. Slow down and give them room.")
        self.assertEqual(DATA["cues"]["checkpoint"]["pt"], "A blitz retirou um motorista errático de circulação.")
        self.assertEqual(len(DATA["spawn_cases"]), 8)
        for c in DATA["spawn_cases"]:
            with self.subTest(case=c["id"]):
                p = probability(c)
                self.assertEqual(p, c["expected_probability"])
                self.assertEqual(c["roll"] < p, c["expected_erratic"])

    def test_classify_once_warning_and_protection(self):
        classified, age = False, None
        for c in DATA["classifier_trace"]:
            if c["protected"]:
                classified, age = True, None
            else:
                if not classified:
                    classified = True
                    age = 0.0 if c["roll"] < RULES["day"] else None
                if age is not None:
                    age += c["dt_s"]
            exp = c["expected"]
            self.assertEqual(classified, exp[0])
            if age is None:
                self.assertIsNone(exp[1])
            else:
                self.assertAlmostEqual(age, exp[1], places=12)
            self.assertEqual(age is not None and age >= RULES["warning_physical_s"], exp[2])

    def test_checkpoint_and_respawn(self):
        for c in DATA["infraction_cases"]:
            self.assertEqual(c["at_intersection"] and c["roll"] < RULES["infraction_probability"], c["expected"])
        for c in DATA["sweep_cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(c["erratic"] and segment_distance(c["from"], c["to"]) <= RULES["blitz_radius_m"], c["expected"])
        for c in DATA["respawn_cases"]:
            with self.subTest(case=c["id"]):
                self.assertEqual(not c["western"] and c["segment_m"] >= RULES["respawn_min_segment_m"]
                                 and c["player_distance_m"] >= RULES["respawn_min_player_distance_m"]
                                 and c["camera_dot"] < 0 and c["spacing_m"] >= RULES["respawn_min_vehicle_spacing_m"], c["expected"])
