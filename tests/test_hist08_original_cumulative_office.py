"""Compose full-size prepared evidence, without raycasts or award authority."""
from collections import defaultdict
from itertools import product
from math import floor
from pathlib import Path
import json
import unittest

from test_hist08_original_office_closeout import review
from test_hist08_original_office_density import score as density_score
from test_hist08_original_office_panels import score as panel_score

ROOT = Path(__file__).resolve().parents[1] / "fixtures"


def load(name, file="inputs"):
    return json.loads((ROOT / name / "0.1.0" / (file + ".json")).read_text())


def expand(batch, density, panels):
    support = density["support"]
    nw = support["center_north"] - support["half_width"]
    points = []
    for cell in range(batch["first_cell"], batch["end_cell"]):
        east, north = divmod(cell, 2)
        for j in range(20):
            points.append([support["west"] + east*2 + .125 + (j % 6)*.25,
                           nw + north*2 + .125 + (j // 6)*.25, support["road_up"]])
    for panel in batch["panels"]:
        e, n, z = panels["reference_enu_m"][panel]
        points.extend([e + offset, n, z] for offset in (-.30, -.15, 0., .15, .30))
    if batch.get("isolated", False):
        points.append([support["west"] + 100, support["center_north"], support["road_up"] + 1.8])
    return points


def filter_prepared(points):
    # Intensities are exactly 0.75. The isolated point has no raw support.
    radius = .45
    buckets = defaultdict(list)
    cells = [tuple(floor(v/radius) for v in point) for point in points]
    for i, cell in enumerate(cells):
        buckets[cell].append(i)
    neighbours = list(product(range(-1, 2), repeat=3))
    keep = []
    for i, (x, y, z) in enumerate(cells):
        p = points[i]
        count = 0
        for dx, dy, dz in neighbours:
            for j in buckets.get((x+dx, y+dy, z+dz), ()):
                if i != j and sum((u-v)**2 for u,v in zip(p,points[j],strict=True)) <= radius*radius + 1e-12:
                    count += 1
                    if count == 2:
                        break
            if count == 2:
                keep.append(i)
                break
    return keep


def run(case, catalog, density, panels, crop):
    if not case["protected"]:
        return [0, None, 0, None, None, False, "city.office.requires_lidar"]
    points = [p for name in case["protected"] for p in catalog[name]]
    tracked = range(len(points)) if not case["filter"] else filter_prepared(points)
    rows = [(i+1, 1+(i+1)/60, 1, points[i]) for i in tracked]
    grid = density_score(rows, density)
    accuracy = panel_score([points[i] for i in tracked], panels, crop)
    cloud = (grid["coverage_pass"] and grid["mean_density_pass"]
             and accuracy["absolute_status"]=="passed" and accuracy["relative_status"]=="passed")
    closeout = review(dict(protected_batches=len(case["protected"]),eligible_raw_returns=len(points),
                          filter_selected=case["filter"],cloud_pass=cloud,retained_after_recipe=len(rows)))
    return [len(points), closeout["removed_by_recipe"], grid["in_support"], grid["covered"],
            cloud, closeout["passed"], closeout["next"]]


class OriginalRainCumulativeOffice(unittest.TestCase):
    def test_prepared_full_review(self):
        setup = load("hist-08-original-cumulative-office")
        expected = load("hist-08-original-cumulative-office", "expected")
        self.assertEqual(setup["suite"], expected["suite"])
        self.assertEqual(setup["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        density = load("hist-08-original-office-density")
        panels = load("hist-08-original-office-panels")
        crop = load("hist-08-original-office-crop", "support")
        catalog = {name: expand(batch, density, panels) for name,batch in setup["batches"].items()}
        before = json.dumps(catalog)
        for name,case in setup["cases"].items():
            with self.subTest(case=name):
                self.assertEqual(run(case,catalog,density,panels,crop),expected["reports"][name])
        self.assertEqual(json.dumps(catalog),before)
