"""Prepared original HIST-07 Office panel probes, not field or delivery cases."""
from collections import OrderedDict
import json
import math
from pathlib import Path
import unittest

from test_port_works_office_density import deduplicate

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-07-underside-panels/0.1.0"
NOMINAL = 105.6
PANELS = [(500650, 7401200, NOMINAL - .08),
          (500680, 7401200, NOMINAL - .12),
          (500710, 7401200, NOMINAL - .16)]


def samples(case):
    out = []
    for panel, (east, north, up) in enumerate(PANELS):
        for epoch in range(5):
            if epoch == 4 and ((panel == 1 and case.get("drop_middle_last"))
                               or (panel == 2 and case.get("drop_east_last"))):
                continue
            sample_epoch = 3 if panel == 1 and epoch == 4 and case.get("repeat_middle_id") else epoch
            time_epoch = 3 if panel == 1 and epoch == 4 and case.get("repeat_middle_time") else epoch
            out.append({"id": panel * 5 + sample_epoch, "time_s": time_epoch * .01,
                        "enu_m": [east, north, up + case["residuals_m"][panel]], "return_number": 1})
    return out


def inside(point, panel):
    east, north, up = point["enu_m"]
    e0, n0, _ = panel
    return (e0 - .8 <= east <= e0 + .8 and n0 - .8 <= north <= n0 + .8
            and NOMINAL - .4 <= up <= NOMINAL + .4)


def review(rows):
    unique = deduplicate(rows)
    counts, absolute, heights = [], True, []
    for panel in PANELS:
        residuals = [row["enu_m"][2] - panel[2] for row in unique if inside(row, panel)]
        counts.append(len(residuals))
        if not residuals or math.sqrt(sum(x*x for x in residuals) / len(residuals)) > .20 + 1e-12:
            absolute = False
        originals = OrderedDict()
        for row in rows:
            if inside(row, panel):
                originals.setdefault(row["id"], row["enu_m"][2])
        heights.append(sum(originals.values()) / len(originals) if len(originals) >= 5 else None)
    errors = []
    for i, (first, second) in enumerate(zip(heights, heights[1:])):
        if first is None or second is None:
            return counts, absolute, "insufficient_data", len(errors), None
        errors.append((second - first) - (PANELS[i + 1][2] - PANELS[i][2]))
    rmse = math.sqrt(sum(e*e for e in errors) / len(errors))
    return counts, absolute, "passed" if rmse <= .10 + 1e-12 else "failed", len(errors), rmse


class ViaductUndersidePanels(unittest.TestCase):
    def test_prepared_cases(self):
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

    def test_reference_window_inclusive(self):
        for panel in PANELS:
            e, n, _ = panel
            for h in (NOMINAL - .4, NOMINAL + .4):
                self.assertTrue(inside({"enu_m": (e + .8, n - .8, h)}, panel))
            outside = math.nextafter(NOMINAL + .4, math.inf)
            self.assertFalse(inside({"enu_m": (e, n, outside)}, panel))
