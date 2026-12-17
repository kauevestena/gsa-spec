"""Numerical reference for the original Ghost Construction Office panels."""
from collections import OrderedDict
import json
import math
from pathlib import Path
import unittest

from test_port_works_office_density import deduplicate

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-10-works-office-panels/0.1.0"
ROAD = 99.575
PANELS = [
    (500270, 7401360, ROAD + .04),
    (500320, 7401410, ROAD + .08),
    (500270, 7401460, ROAD + .12),
    (500220, 7401410, ROAD + .06),
]


def samples(case):
    out = []
    for panel, (east, north, up) in enumerate(PANELS):
        for epoch in range(5):
            if panel == 2 and epoch == 4 and case.get("omit_north_last"):
                continue
            timestamp = 3 if panel == 2 and epoch == 4 and case.get("north_last_shares_key") else epoch
            out.append({"id": panel * 5 + epoch, "time_s": timestamp * .01,
                        "enu_m": [east, north, up + case["residuals_m"][panel]], "return_number": 1})
    return out


def inside(row, panel):
    x, y, z = row["enu_m"]
    east, north, _ = panel
    return (east - .8 <= x <= east + .8 and north - .8 <= y <= north + .8
            and ROAD - .4 <= z <= ROAD + .4)


def review(rows):
    unique = deduplicate(rows)
    counts, planes_pass, heights = [], True, []
    for panel in PANELS:
        residuals = [s["enu_m"][2] - panel[2] for s in unique if inside(s, panel)]
        counts.append(len(residuals))
        if not residuals or math.sqrt(sum(x*x for x in residuals) / len(residuals)) > .20 + 1e-12:
            planes_pass = False
        observed = OrderedDict()
        for s in rows:
            if inside(s, panel):
                observed.setdefault(s["id"], s["enu_m"][2])
        heights.append(sum(observed.values()) / len(observed) if len(observed) >= 5 else None)
    pair_errors = []
    for i, (first, second) in enumerate(zip(heights, heights[1:])):
        if first is None or second is None:
            return counts, planes_pass, "insufficient_data", len(pair_errors), None
        pair_errors.append((second - first) - (PANELS[i + 1][2] - PANELS[i][2]))
    rmse = math.sqrt(sum(x*x for x in pair_errors) / len(pair_errors))
    return counts, planes_pass, "passed" if rmse <= .10 + 1e-12 else "failed", len(pair_errors), rmse


class WorksOfficePanels(unittest.TestCase):
    def test_original_panel_metrics(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual([c["id"] for c in inputs["cases"]], list(expected["cases"]))
        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                counts, absolute, relative, pairs, rmse = review(samples(case))
                target = expected["cases"][case["id"]]
                self.assertEqual(counts, target["plane_counts"])
                self.assertEqual("passed" if absolute else "failed", target["absolute"])
                self.assertEqual(relative, target["relative"])
                self.assertEqual(pairs, target["relative_pair_count"])
                if target["relative_rmse_m"] is None:
                    self.assertIsNone(rmse)
                else:
                    self.assertAlmostEqual(rmse, target["relative_rmse_m"], places=12)

    def test_plane_checks_individual_residuals_not_mean(self):
        rows = samples({"residuals_m": [0, 0, 0, 0]})
        for row, offset in zip(rows[:5], [.25, -.25, .25, -.25, 0]):
            row["enu_m"][2] += offset
        _, absolute, relative, _, rmse = review(rows)
        self.assertFalse(absolute)
        self.assertEqual(relative, "passed")
        self.assertAlmostEqual(rmse, 0, places=12)

    def test_plane_membership_is_inclusive(self):
        east, north, _ = PANELS[0]
        for z in (ROAD - .4, ROAD + .4):
            for x, y in ((east - .8, north + .8), (east + .8, north - .8)):
                self.assertTrue(inside({"enu_m": [x, y, z]}, PANELS[0]))
        self.assertFalse(inside({"enu_m": [math.nextafter(east + .8, math.inf), north, ROAD]}, PANELS[0]))
        self.assertFalse(inside({"enu_m": [east, north, math.nextafter(ROAD + .4, math.inf)]}, PANELS[0]))
