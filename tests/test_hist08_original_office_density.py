"""Original post-recipe Night of Rain density/coverage, not delivery authority."""
from collections import Counter
from pathlib import Path
import json
import math
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "fixtures/hist-08-original-office-density/0.1.0"


def expand(case, support):
    west, bottom, up = support["west"], support["center_north"] - support["half_width"], support["road_up"]
    positions = []
    for cell in range(case["fill_first_cells"]):
        east, north = divmod(cell, 2)
        for j in range(case["points_per_cell"]):
            positions.append([west + east*2 + .125 + (j % 6)*.25,
                              bottom + north*2 + .125 + (j // 6)*.25, up])
    positions.extend(case.get("explicit_enu_m", []))
    if case.get("omit_last_sample", False):
        positions.pop()
    rows = [(i, 1 + i/60, 1, position) for i, position in enumerate(positions, 1)]
    if case.get("append_last_identity_and_spatial_duplicates", False):
        a = rows[-1]
        rows.extend([a, (10001, *a[1:])])
    return rows


def score(rows, params):
    support = params["support"]
    west, east = support["west"], support["east"]
    north = support["center_north"]
    lower, upper = north - support["half_width"], north + support["half_width"]
    side = params["cell_m"]
    nx, ny = int((east-west)/side), int((upper-lower)/side)
    in_support, seen_ids, seen_points, occupied = 0, set(), set(), Counter()
    for identity, seconds, return_number, position in rows:
        x, y, z = position
        if not (west <= x <= east and lower <= y <= upper
                and abs(z-support["road_up"]) <= support["up_tolerance"]):
            continue
        in_support += 1
        if identity in seen_ids:
            continue
        seen_ids.add(identity)
        key = (round(seconds * 1e9), *(round(v * 1e5) for v in position), return_number)
        if key in seen_points:
            continue
        seen_points.add(key)
        ix = min(nx - 1, math.floor((x-west)/side))
        iy = min(ny - 1, math.floor((y-lower)/side))
        occupied[ix, iy] += 1
    cells = nx * ny
    area = (east-west) * (upper-lower)
    limit = params["minimum_counted_density_pts_m2"]
    missing = [(ix, iy) for ix in range(nx) for iy in range(ny)
               if occupied[ix, iy] == 0 or occupied[ix, iy]/side**2 + 1e-12 < limit]
    covered = cells - len(missing)
    average = len(seen_points) / area
    coverage = covered / cells
    gaps = sorted({int(ix * side) // 25 * 25 for ix, _ in missing})
    return dict(in_support=in_support, unique=len(seen_points), covered=covered, useful_cells=cells,
                useful_area_m2=area, coverage=coverage, mean_density=average,
                coverage_pass=bool(seen_points) and coverage+1e-12 >= params["minimum_coverage"],
                mean_density_pass=bool(seen_points) and average+1e-12 >= limit,
                gap_section_starts_m=gaps,
                occupied_cells=[[ix, iy, count] for (ix, iy), count in sorted(occupied.items())])


class OriginalRainOfficeDensity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = json.loads((PACKAGE / "inputs.json").read_text())
        cls.expected = json.loads((PACKAGE / "expected.json").read_text())

    def test_pinned_support_matches_original_office_crop(self):
        src = self.source
        support = src["support"]
        prior = json.loads((ROOT / "fixtures/hist-08-original-office-crop/0.1.0/support.json").read_text())
        self.assertEqual(src["suite"], self.expected["suite"])
        self.assertEqual(src["mission"], "HIST-08")
        self.assertEqual(src["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(prior["bounds_east_north_m"],
                         [[support["west"], support["center_north"]-support["half_width"]],
                          [support["east"], support["center_north"]+support["half_width"]]])
        self.assertEqual(prior["road_up_m"], support["road_up"])
        self.assertEqual(prior["elevation_tolerance_m"], support["up_tolerance"])
        self.assertEqual((src["cell_m"], src["minimum_counted_density_pts_m2"], src["minimum_coverage"]), (2, 5, .9))

    def test_post_recipe_witnesses(self):
        self.assertEqual(len(self.source["cases"]), 6)
        for case in self.source["cases"]:
            with self.subTest(case=case["id"]):
                result = score(expand(case, self.source["support"]), self.source)
                self.assertEqual(result["useful_cells"], self.expected["useful_cells"])
                self.assertEqual(result["useful_area_m2"], self.expected["useful_area_m2"])
                for key, expected in self.expected["cases"][case["id"]].items():
                    if key in ("coverage", "mean_density"):
                        self.assertAlmostEqual(result[key], expected, delta=1e-12)
                    else:
                        self.assertEqual(result[key], expected)

    def test_dedup_marks_an_id_before_spatial_rejection(self):
        at = [501350.25,7400834.25,99.65]
        later = [501354.25,7400834.25,99.65]
        rows = [(1, 2, 1, at), (2, 2, 1, at), (2, 3, 1, later), (3, 2, 2, at), (4, 2.000000002, 1, at)]
        result = score(rows, self.source)
        self.assertEqual((result["in_support"], result["unique"]), (5, 3))
        self.assertEqual(result["occupied_cells"], [[0,0,3]])
