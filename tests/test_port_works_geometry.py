"""Reproduce only the original HIST-10 map-frame lookup and lane predicates."""
from copy import deepcopy
from decimal import Decimal
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-10-works-geometry/0.1.0"


def stations(geometry):
    n = geometry["stations_per_side"]
    result = []
    for side in geometry["sides"]:
        a, b = side["start_enu_m"], side["end_enu_m"]
        for k in range(n):
            p = [i + (j - i) * Decimal(k) / n for i, j in zip(a, b, strict=True)]
            p[2] += geometry["station_up_offset_m"]
            result.append(p)
    return result


def squared_distance(point, target):
    return sum((a - b) ** 2 for a, b in zip(point, target, strict=True))


def lookup(geometry, reference, sample):
    point = sample["point_enu_m"]
    nearest = min(range(len(reference)), key=lambda i: squared_distance(point, reference[i]))
    radius_sq = geometry["upload_radius_m"] ** 2
    pad = next((i for i, p in enumerate(geometry["upload_pads_enu_m"])
                if squared_distance(point, p) <= radius_sq), None)
    west, east = min(p[0] for p in reference), max(p[0] for p in reference)
    south, north = min(p[1] for p in reference), max(p[1] for p in reference)
    up_min, up_max = geometry["driving_up_m"]
    tol = sample.get("lane_tolerance_m", 0)
    w = geometry["driving_half_width_m"] + tol
    x, y, z = point
    lane = (up_min - tol <= z <= up_max + tol and west - w <= x <= east + w
            and south - w <= y <= north + w
            and min(abs(x-west), abs(x-east), abs(y-south), abs(y-north)) <= w)
    return [nearest, pad, lane]


class PortWorksGeometry(unittest.TestCase):
    def test_original_lookup_boundary_witnesses(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(), parse_float=Decimal)
        unmodified = deepcopy(inputs)
        expected = json.loads((FIXTURE / "expected.json").read_text(), parse_float=Decimal)
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual([side["id"] for side in inputs["sides"]], ["south", "east", "north", "west"])
        reference = stations(inputs)
        self.assertEqual(len(reference), expected["station_count"])
        self.assertEqual(len({tuple(p) for p in reference}), len(reference))
        for i, target in expected["station_witnesses"].items():
            self.assertEqual(reference[int(i)], target)
        outcomes = {}
        for case in inputs["cases"]:
            self.assertNotIn(case["id"], outcomes)
            outcomes[case["id"]] = lookup(inputs, reference, case)
        self.assertEqual(outcomes, expected["geometry"])
        self.assertEqual(inputs, unmodified)
