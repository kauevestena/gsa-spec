"""Original HIST-11 independent cloud plane checks on already unique ENU samples."""
import json
from math import sqrt
from pathlib import Path
import unittest

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
STATIONS = (16, 48)
CHECKPOINT_REGION = {"final_sector_old_center": "old", "final_sector_port": "port",
                     "final_sector_waterfront": "waterfront", "final_sector_serra": "serra"}


def read(suite, name):
    return json.loads((FIXTURES / suite / "0.1.0" / (name + ".json")).read_text(encoding="utf-8"))


def planes(sector, check_up):
    e, n = sector["start_east_m"], sector["north_m"]
    normal = (-sector["grade"], -sector["crossfall"], 1)
    length = sqrt(sum(c * c for c in normal))
    return [
        (f'cp_final_{CHECKPOINT_REGION[sector["id"]]}_{i + 1:02d}', (e + chainage, n, check_up[i]),
         tuple(c / length for c in normal))
        for i, chainage in enumerate(STATIONS)
    ]


def review(case, refs):
    by_chainage = {s: r[1] for s, r in zip(STATIONS, refs, strict=True)}
    points = [tuple(c + d for c, d in zip(by_chainage[s], (dx, dy, dz), strict=True))
              for s, dx, dy, dz in case["points"]]
    counts, rmses, max_abs, recollect = [], [], [], {}
    for key, (e, n, z), unit in refs:
        inside = (p for p in points if e - 1 <= p[0] <= e + 1 and n - 1.25 <= p[1] <= n + 1.25
                  and z - .4 <= p[2] <= z + .4)
        residuals = [sum(v * d for v, d in zip(unit, (p[0] - e, p[1] - n, p[2] - z), strict=True))
                     for p in inside]
        counts.append(len(residuals))
        rmse = sqrt(sum(r * r for r in residuals) / len(residuals)) if residuals else None
        rmses.append(rmse)
        max_abs.append(max(map(abs, residuals), default=0.0))
        if rmse is None:
            recollect[key] = "cq.failure.plane_no_samples"
        elif rmse > .05 + 1e-12:
            recollect[key] = "cq.failure.plane_rmse_exceeded"
    return dict(id=case["id"], passes=not recollect, samples=counts, rmse_m=rmses,
                max_abs_m=max_abs, recollect=recollect)


class FinaleCloudPlanes(unittest.TestCase):
    def test_original_two_independent_point_to_plane_checks(self):
        suite = "hist-11-sector-cloud-planes"
        inputs, target = read(suite, "inputs"), read(suite, "expected")
        self.assertEqual(inputs["suite"], target["suite"])
        anchors = read("hist-11-sector-geometry", "inputs")
        self.assertEqual(tuple(anchors["chainages_m"]), STATIONS)
        elevations = read("hist-11-sector-geometry", "expected")["sectors"]
        refs = {s["id"]: planes(s, elevations[s["id"]]["check_up_m"]) for s in anchors["sectors"]}
        self.assertEqual({k: [p[0] for p in v] for k, v in refs.items()}, target["checkpoint_ids"])
        for case, want in zip(inputs["cases"], target["results"], strict=True):
            with self.subTest(case=case["id"]):
                actual = review(case, refs[case["sector"]])
                for key in ("id", "passes", "samples", "recollect"):
                    self.assertEqual(actual[key], want[key])
                for key in ("rmse_m", "max_abs_m"):
                    self.assertEqual(len(actual[key]), 2)
                    for a, b in zip(actual[key], want[key], strict=True):
                        if b is None:
                            self.assertIsNone(a)
                        else:
                            self.assertAlmostEqual(a, b, places=9)
