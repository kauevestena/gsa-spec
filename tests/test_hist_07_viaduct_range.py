"""Reference checks derived from pinned original PortViaductSurvey and PortTunnelSurvey."""
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "hist-07-viaduct-range" / "0.1.0"
CASES = json.loads((ROOT / "inputs.json").read_text(encoding="utf-8"))
TRUTH = json.loads((ROOT / "expected.json").read_text(encoding="utf-8"))
BEACON_OFFSETS = ((0, 0, 0), (4, 0, 0), (0, -7.6, 0), (0, 0, 4))


def lane(position):
    east, north, up = position
    return 500620 <= east <= 500740 and abs(north - 7401200) <= 2 and 98 < up < 103


def observe(position, heading, tick):
    station = min(10, max(0, round((position[0] - 500630) / 10)))
    origin = (500630 + 10 * station, 7401203.8, 100)
    baseline = (math.cos(heading), math.sin(heading), 0)
    beacons = [tuple(a + b for a, b in zip(origin, offset)) for offset in BEACON_OFFSETS]
    ranges = []
    for side, sign in enumerate((1, -1)):
        antenna = tuple(a + sign * b * 0.8 for a, b in zip(position, baseline))
        ranges.append([math.dist(antenna, anchor) + 0.0015 * math.sin(tick * 0.37 + (4 * side + i) * 2.17)
                       for i, anchor in enumerate(beacons)])
    return dict(station=station, corridor="port_viaduct", front_m=ranges[0], rear_m=ranges[1], stationary_portal=None)


def solve(observation):
    station = observation["station"]
    if observation["stationary_portal"] is not None:
        raise ValueError("portal")
    if not 0 <= station <= 10:
        raise ValueError("station")
    if observation["corridor"] != "port_viaduct":
        raise ValueError("corridor")
    origin = (500630 + 10 * station, 7401203.8, 100)

    def locate(ranges):
        if any(not 0 < distance < 25 for distance in ranges):
            raise ValueError("range")
        return tuple(a + (ranges[0] ** 2 - r ** 2 + d ** 2) / (2 * d)
                     for a, r, d in zip(origin, ranges[1:], (4, -7.6, 4)))

    front, rear = (locate(observation[side]) for side in ("front_m", "rear_m"))
    if not 1.5 <= math.dist(front, rear) <= 1.7:
        raise ValueError("baseline")
    center = tuple((f + r) / 2 for f, r in zip(front, rear))
    if not (500619.9 <= center[0] <= 500740.1 and abs(center[1] - 7401200) <= 2.1 and 97.9 <= center[2] <= 103.1):
        raise ValueError("lane")
    return center, math.atan2(front[1] - rear[1], front[0] - rear[0])


class ViaductFieldRangeWitnesses(unittest.TestCase):
    def test_original_capture_lane_edges(self):
        self.assertEqual(CASES["suite"], TRUTH["suite"])
        self.assertEqual(len(CASES["lane_witnesses"]), 12)
        self.assertEqual([lane(p) for p in CASES["lane_witnesses"]], TRUTH["lane_pass"])

    def test_recovered_pose_without_capture_truth(self):
        self.assertEqual(len(CASES["capture_cases"]), 5)
        for case in CASES["capture_cases"]:
            with self.subTest(case=case["id"]):
                expected = TRUTH["capture_cases"][case["id"]]
                actual = observe(case["position_enu_m"], case["heading_rad"], case["tick"])
                for key in ("station", "corridor", "stationary_portal"):
                    self.assertEqual(actual[key], expected["observation"][key])
                for side in ("front_m", "rear_m"):
                    for got, want in zip(actual[side], expected["observation"][side], strict=True):
                        self.assertAlmostEqual(got, want, delta=2e-9)
                recovered, heading = solve(expected["observation"])
                for got, want in zip(recovered, expected["solved"]["position_enu_m"], strict=True):
                    self.assertAlmostEqual(got, want, delta=5e-8)
                self.assertAlmostEqual(heading, expected["solved"]["heading_rad"], delta=5e-8)

    def test_rejected_records(self):
        self.assertEqual(len(CASES["rejection_cases"]), 5)
        for case in CASES["rejection_cases"]:
            with self.subTest(case=case["id"]):
                with self.assertRaisesRegex(ValueError, "^" + TRUTH["rejection_reason"][case["id"]] + "$"):
                    solve(case["observation"])
