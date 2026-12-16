"""Replay independent range-only Ghost Construction posed observations."""
from decimal import Decimal
import json
import math
from pathlib import Path
import unittest

from test_port_works_geometry import stations, lookup


FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
RANGE = FIXTURES / "hist-10-works-range/0.1.0"
GEOMETRY = FIXTURES / "hist-10-works-geometry/0.1.0"
AXES = (4.0, -7.6, 4.0)
FIELDS = ("origin", "east", "north", "up")


def measure(case, site, index):
    center = case["pose_enu_m"]
    h = case["heading_rad"]
    axis = (math.cos(h), math.sin(h), 0)
    record = {"corridor": site["area_id"], "station": index}
    origin = site["stations"][index]
    for name, sign, salt in (("front", 1, 0), ("rear", -1, 4)):
        base = [p + sign * .8 * u - float(o) for p, u, o in zip(center, axis, origin, strict=True)]
        result = {}
        for i, label in enumerate(FIELDS):
            v = base.copy()
            if i:
                v[i-1] -= AXES[i-1]
            result[label] = math.hypot(*v) + .0015 * math.sin(case["tick"] * .37 + (salt + i) * 2.17)
        record[name] = result
    return record


def solve(record, time_s, site, geometry):
    if record.get("corridor") != site["area_id"] or record.get("zupt_portal") is not None:
        return None
    station = record["station"]
    if not 0 <= station < len(site["stations"]):
        return None
    origin = site["stations"][station]
    antennas = []
    for name in ("front", "rear"):
        ranges = record[name]
        if any(not 0 < ranges[field] < 25 for field in FIELDS):
            return None
        radius_sq = ranges["origin"] ** 2
        antennas.append(tuple(float(o) + (radius_sq - ranges[f] ** 2 + d * d) / (2 * d)
                              for o, f, d in zip(origin, FIELDS[1:], AXES, strict=True)))
    diff = tuple(i-j for i, j in zip(*antennas, strict=True))
    if not 1.5 <= math.hypot(*diff) <= 1.7:
        return None
    center = [(i+j)/2 for i, j in zip(*antennas, strict=True)]
    if not lookup(geometry, site["stations"], {"point_enu_m": [Decimal(str(v)) for v in center], "lane_tolerance_m": Decimal(".1")})[2]:
        return None
    return {"time_s": time_s, "position_enu_m": center, "heading_rad": math.atan2(diff[1], diff[0])}


class WorksRange(unittest.TestCase):
    def test_replay_estimate_without_capture_truth(self):
        from copy import deepcopy
        geom = json.loads((GEOMETRY / "inputs.json").read_text(), parse_float=Decimal)
        doc = json.loads((RANGE / "inputs.json").read_text())
        truth = json.loads((RANGE / "expected.json").read_text())
        self.assertEqual(doc["suite"], truth["suite"])
        reference = stations(geom)
        site = {"stations": reference, "area_id": doc["area_id"]}
        for case in doc["cases"]:
            result = truth["cases"][case["id"]]
            index, _, _ = lookup(geom, reference, {"point_enu_m": [Decimal(str(v)) for v in case["pose_enu_m"]]})
            observed = measure(case, site, index)
            raw = result["observation"]
            self.assertEqual(observed["station"], raw["station"])
            self.assertEqual(observed["corridor"], raw["corridor"])
            for name in ("front", "rear"):
                for field in FIELDS:
                    self.assertAlmostEqual(observed[name][field], raw[name][field], delta=1e-9)
            pose = solve(raw, case["time_s"], site, geom)
            if result["solve"] is None:
                self.assertIsNone(pose)
            else:
                self.assertEqual(pose["time_s"], result["solve"]["time_s"])
                for position, expected in zip(pose["position_enu_m"], result["solve"]["position_enu_m"], strict=True):
                    self.assertAlmostEqual(position, expected, delta=1e-7)
                self.assertAlmostEqual(pose["heading_rad"], result["solve"]["heading_rad"], delta=1e-8)
        valid = truth["cases"]["south-eastbound"]["observation"]
        for bad in ({**valid, "corridor": "port_tunnel"}, {**valid, "zupt_portal": 0},
                    {**valid, "station": 40}, {**valid, "rear": valid["front"]}):
            self.assertIsNone(solve(bad, 0, site, geom))
        for limit in (0, 25):
            bad = deepcopy(valid)
            bad["rear"]["up"] = limit
            self.assertIsNone(solve(bad, 0, site, geom))
