"""Original HIST-11 Office pavement metrics from prepared section observations."""
import json
from math import sqrt
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-pavement-qc/0.1.0"
PREFIX = "cq.failure.pavement_"
METRIC_KEYS = ["elevation_rmse", "cross_slope", "rut_depth", "iri_roughness"]
LIMITS = [.020, .005, 3.0, .50]


def station_key(index):
    return f"s{index:03d}" if isinstance(index, int) else index


def review(case, count, default_points):
    missing = set(case["omit"])
    changes = {row["section"]: row for row in case["overrides"]}
    base = [changes.get(i, dict(section=i, points=default_points, errors=case["default_errors"]))
            for i in range(count) if i not in missing]
    selected = {}
    for obs in base + case["append"]:
        key = station_key(obs["section"])
        if not key.strip():
            continue
        if key not in selected or obs["points"] > selected[key]["points"]:
            selected[key] = obs
    recollect = []
    sums = [0.0] * 4
    for index in range(count):
        obs = selected.get(station_key(index))
        if obs is None or obs["points"] < 15:
            recollect.append(index)
            continue
        for k, error in enumerate(obs["errors"]):
            sums[k] += error ** 2
    covered = count - len(recollect)
    coverage = covered / count
    coverage_ok = covered > 0 and coverage + 1e-12 >= .95
    rmses = [sqrt(total / covered) if covered else None for total in sums]
    failed = [PREFIX + key for key, value, limit in zip(METRIC_KEYS, rmses, LIMITS)
              if value is None or value > limit + 1e-12]
    passed = coverage_ok and not failed
    if not coverage_ok:
        failed.append(PREFIX + "coverage")
    if recollect:
        failed.append(PREFIX + "section_sparse_or_missing")
    return dict(id=case["id"], passes=passed, covered=covered, coverage=coverage, rmse=rmses,
                failure_keys=sorted(failed), recollect_sections=recollect)


class FinaleSectorPavementQC(unittest.TestCase):
    def test_original_station_selection_coverage_and_separate_metrics(self):
        i, e = (json.loads((FIXTURE / f).read_text(encoding="utf-8"))
                for f in ["inputs.json", "expected.json"])
        self.assertEqual(i["suite"], e["suite"])
        for case, target in zip(i["cases"], e["results"], strict=True):
            with self.subTest(case=case["id"]):
                actual = review(case, i["section_count"], i["default_points"])
                self.assertEqual({k: v for k, v in actual.items() if k != "rmse"},
                                 {k: v for k, v in target.items() if k != "rmse"})
                self.assertEqual(len(actual["rmse"]), 4)
                for a, b in zip(actual["rmse"], target["rmse"], strict=True):
                    if b is None:
                        self.assertIsNone(a)
                    else:
                        self.assertAlmostEqual(a, b, places=10)
