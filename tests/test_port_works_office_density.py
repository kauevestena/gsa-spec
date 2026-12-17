"""Original worksite cell membership after the scientific sample query."""
from collections import Counter
from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-10-works-office-density/0.1.0"
# (min east, min north, max east, max north), no excluded areas.
STRIPS = {
    "south": (500220, 7401358, 500320, 7401362),
    "east": (500318, 7401360, 500322, 7401460),
    "north": (500220, 7401458, 500320, 7401462),
    "west": (500218, 7401360, 500222, 7401460),
}


def deduplicate(samples):
    ids, locations, selected = set(), set(), []
    for s in samples:
        if s["id"] in ids:
            continue
        ids.add(s["id"])
        key = (round(s["time_s"] * 1e9), *(round(c * 1e5) for c in s["enu_m"]), s["return_number"])
        if key not in locations:
            locations.add(key)
            selected.append(s)
    return selected


def density(samples):
    selected = deduplicate(samples)
    populated, cell_count = Counter(), 0
    for side, (west, south, east, north) in STRIPS.items():
        xs = list(range(west, east, 2))
        ys = list(range(south, north, 2))
        for (ix, x0), (iy, y0) in product(enumerate(xs), enumerate(ys)):
            cell_count += 1
            for s in selected:
                x, y, _ = s["enu_m"]
                if (x >= x0 and (x < x0 + 2 or x == x0 + 2 == east)
                        and y >= y0 and (y < y0 + 2 or y == y0 + 2 == north)):
                    populated[f"{side}:{ix}:{iy}"] += 1
    return {
        "scientific_count": len(selected), "covered_cells": sum(n >= 20 for n in populated.values()),
        "total_cells": cell_count, "summed_cell_points": sum(populated.values()), "cells": dict(populated),
    }


def expand(scenario):
    g = scenario["repeated_group"]
    return [
        {"id": g["first_id"] + i, "time_s": g["first_time_s"] + i * 0.01,
         "enu_m": g["enu_m"], "return_number": 1}
        for i in range(g["count"])
    ]


class WorksDensity(unittest.TestCase):
    def test_shared_scientific_input_boundary(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        saved = deepcopy(inputs)
        samples = inputs["samples"] + expand(inputs)
        output = density(samples)
        output["kept_leading_ids"] = [p["id"] for p in deduplicate(inputs["samples"])]
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs, saved)
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(output, expected["expected"])
        # Keep the same positions, but drop the last two distinct epochs.
        reduced = density(samples[:-2])
        limit = density(samples[:-1])
        self.assertEqual(reduced["cells"]["south:0:0"], 19)
        self.assertEqual(limit["cells"]["south:0:0"], 20)
        self.assertEqual(reduced["covered_cells"], 0)
        self.assertEqual(limit["covered_cells"], 1)
        self.assertEqual(reduced["total_cells"], 400)

    def test_spatial_duplicate_consumes_the_new_id(self):
        data = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        a, repeated_key, subsequently_reused_id = data["samples"][:3]
        self.assertEqual(deduplicate([a, repeated_key, subsequently_reused_id]), [a])
        self.assertEqual(deduplicate([a, subsequently_reused_id, repeated_key]), [a, subsequently_reused_id])
