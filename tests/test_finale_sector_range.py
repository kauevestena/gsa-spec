"""Portable reference for the original range-only Great Survey pose."""
from copy import deepcopy
import json
import math
from pathlib import Path
import unittest

from test_finale_sector_geometry import drive_up

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
RANGE = FIXTURES / "hist-11-sector-range/0.1.0"
GEOMETRY = FIXTURES / "hist-11-sector-geometry/0.1.0"
FIELDS = ("origin", "east", "north", "up")
AXES = (4.0, -7.6, 4.0)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def beacon(sector, station):
    east = sector["start_east_m"] + station * 8
    return east, sector["north_m"] + 3.8, drive_up(sector, east) + .4


def measure(case, sector):
    chainage, sideways, height = case["drive_offset_enu_m"]
    e = sector["start_east_m"] + chainage
    center = (e, sector["north_m"] + sideways, drive_up(sector, e) + height)
    station = min(8, max(0, round((e - sector["start_east_m"]) / 8)))
    origin = beacon(sector, station)
    heading = case["heading_rad"]
    axis = (math.cos(heading), math.sin(heading), 0.0)
    record = {"station": station, "corridor": sector["id"]}
    for side, sign, salt in (("front", 1, 0), ("rear", -1, 4)):
        antenna = [p + sign * .8 * u for p, u in zip(center, axis, strict=True)]
        ranges = {}
        for i, name in enumerate(FIELDS):
            goal = list(origin)
            if i:
                goal[i - 1] += AXES[i - 1]
            ranges[name] = math.dist(antenna, goal) + .0015 * math.sin(case["tick"] * .37 + (salt + i) * 2.17)
        record[side] = ranges
    return record


def solve(record, time_s, sectors):
    sector = sectors.get(record.get("corridor"))
    station = record["station"]
    if not sector or record.get("zupt_portal") is not None or not 0 <= station <= 8:
        return None
    origin = beacon(sector, station)
    antennas = []
    for side in ("front", "rear"):
        ranges = record[side]
        if any(not 0 < ranges[field] < 25 for field in FIELDS):
            return None
        anchor_sq = ranges["origin"] ** 2
        antennas.append([o + (anchor_sq - ranges[f] ** 2 + d * d) / (2 * d)
                         for o, f, d in zip(origin, FIELDS[1:], AXES, strict=True)])
    delta = [a - b for a, b in zip(*antennas, strict=True)]
    if not 1.5 <= math.hypot(*delta) <= 1.7:
        return None
    east, north, up = [(a + b) / 2 for a, b in zip(*antennas, strict=True)]
    if not (sector["start_east_m"] - 3.05 <= east <= sector["start_east_m"] + 67.05
            and abs(north - sector["north_m"]) <= .90
            and abs(up - drive_up(sector, east)) <= 1.05):
        return None
    return {"position_enu_m": [east, north, up], "heading_rad": math.atan2(delta[1], delta[0]),
            "time_s": time_s}


class FinaleSectorRange(unittest.TestCase):
    def setUp(self):
        self.sectors = {s["id"]: s for s in read(GEOMETRY / "inputs.json")["sectors"]}
        self.inputs = read(RANGE / "inputs.json")
        self.expected = read(RANGE / "expected.json")

    def test_recorded_ranges_and_independent_pose(self):
        self.assertEqual(self.inputs["suite"], self.expected["suite"])
        self.assertEqual(len(self.inputs["cases"]), 9)
        self.assertEqual({c["id"] for c in self.inputs["cases"]}, self.expected["cases"].keys())
        stations = []
        rejected = []
        for c in self.inputs["cases"]:
            with self.subTest(case=c["id"]):
                result = self.expected["cases"][c["id"]]
                raw = result["observation"]
                measured = measure(c, self.sectors[c["sector"]])
                self.assertEqual(measured["station"], raw["station"])
                self.assertEqual(measured["corridor"], raw["corridor"])
                stations.append(raw["station"])
                for side in ("front", "rear"):
                    for f in FIELDS:
                        self.assertAlmostEqual(measured[side][f], raw[side][f], delta=2e-9)
                pose = solve(raw, c["time_s"], self.sectors)
                want = result["solve"]
                if want is None:
                    self.assertIsNone(pose)
                    rejected.append(c["id"])
                    continue
                self.assertEqual(pose["time_s"], want["time_s"])
                for a, b in zip(pose["position_enu_m"], want["position_enu_m"], strict=True):
                    self.assertAlmostEqual(a, b, delta=1e-7)
                self.assertAlmostEqual(pose["heading_rad"], want["heading_rad"], delta=1e-8)
        self.assertEqual(stations, [0, 0, 1, 2, 4, 4, 8, 8, 8])
        self.assertEqual(rejected, ["waterfront-outside-lane", "serra-outside-drive-height"])

    def test_corrupt_observations_cannot_solve(self):
        raw = self.expected["cases"]["serra-sloped"]["observation"]
        for bad in ({**raw, "corridor": "unknown"}, {**raw, "zupt_portal": 0},
                    {**raw, "zupt_portal": 1}, {**raw, "station": -1},
                    {**raw, "station": 9}, {**raw, "rear": raw["front"]}):
            self.assertIsNone(solve(bad, 0, self.sectors))
        for limit in (0, 25):
            bad = deepcopy(raw)
            bad["front"]["up"] = limit
            self.assertIsNone(solve(bad, 0, self.sectors))
