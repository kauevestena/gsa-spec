"""Re-evaluate the original coordinator's prepared snapshots without a port save."""

import json
from pathlib import Path
import unittest


PATH = Path(__file__).resolve().parents[1] / "fixtures/original-parking-offers/0.1.0/cases.json"


class OriginalParkingOffers(unittest.TestCase):
    def test_boundaries_and_snapshot_traces(self):
        obj = json.loads(PATH.read_text(encoding="utf-8"))
        self.assertEqual(obj["scope"], "original_city_parking_not_a_mission_gate")
        self.assertEqual(obj["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        p = obj["parameters"]
        self.assertEqual(p, {
            "maximum_horizontal_distance_m": 8, "maximum_speed_exclusive_mps": 0.1,
            "tip_coords": 10, "refusal_warning_physical_s": 3,
            "cosmetic_points": 5, "site_cooldown_physical_s": 30,
        })
        self.assertEqual(len(obj["cases"]), 6)
        self.assertEqual(len({case["id"] for case in obj["cases"]}), 6)
        for case in obj["cases"]:
            with self.subTest(case=case["id"]):
                state = {
                    "physical_s": 0, "blocked_until": 0, "phase": "none", "car": None, "warning": 0,
                    "balance": case["balance"], "cosmetic": case.get("prior_cosmetic", 0),
                }
                trace = []
                for operation, *args in case["steps"]:
                    close = False
                    if operation == "offer":
                        distance, speed, platform = args
                        if (state["phase"] == "none" and state["physical_s"] >= state["blocked_until"]
                                and platform in ("car", "kombi", "pickup", "van")
                                and distance <= p["maximum_horizontal_distance_m"]
                                and abs(speed) < p["maximum_speed_exclusive_mps"]):
                            state.update(phase="offered", car=platform)
                    elif operation == "pay":
                        if state["phase"] == "offered" and state["balance"] >= p["tip_coords"]:
                            state["balance"] -= p["tip_coords"]
                            close = True
                    elif operation == "refuse":
                        if state["phase"] == "offered":
                            state.update(phase="refused", warning=p["refusal_warning_physical_s"])
                    elif operation == "step":
                        delta, range_m, platform, protected = args
                        state["physical_s"] += delta
                        if state["phase"] != "none":
                            if protected or range_m > p["maximum_horizontal_distance_m"] or platform != state["car"]:
                                close = True
                            elif state["phase"] == "refused":
                                state["warning"] -= delta
                                if state["warning"] <= 1e-9:
                                    state["cosmetic"] = min(100, state["cosmetic"] + p["cosmetic_points"])
                                    close = True
                    elif operation == "reload":
                        state = json.loads(json.dumps(state))
                    else:
                        self.fail(f"Unknown action: {operation}")
                    if close:
                        state.update(phase="none", car=None, warning=0,
                                     blocked_until=state["physical_s"] + p["site_cooldown_physical_s"])
                    trace.append([state["phase"], state["balance"], state["cosmetic"]])
                self.assertEqual(trace, case["expect"])
