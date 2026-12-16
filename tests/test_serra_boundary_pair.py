"""Numerical replay of the original HIST-09 per-mark review, not mission QC."""
from copy import deepcopy
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-09-boundary-pair/0.1.0"


def review(published, occupations):
    stations = tuple(max((r for r in occupations if r["station"] == station),
                         key=lambda r: r["tick"], default=None) for station in ("A", "B"))
    ticks = [row["tick"] if row else None for row in stations]
    if None in stations:
        return dict(station_ticks=ticks, mean_enu_m=None, repeat_3d_m=None, horizontal_offset_m=None,
                    resolved=False, displaced=False)

    a, b = (row["point_enu_m"] for row in stations)
    mean = [(x + y) * 0.5 for x, y in zip(a, b)]
    repeat = math.dist(a, b)
    horizontal = math.dist(mean[:2], published[:2])
    resolved = repeat <= 0.08
    return dict(station_ticks=ticks, mean_enu_m=mean, repeat_3d_m=repeat, horizontal_offset_m=horizontal,
                resolved=resolved, displaced=resolved and horizontal >= 1.5)


class SerraBoundaryPair(unittest.TestCase):
    def test_historical_practice_vectors(self):
        document = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf8"))
        expectations = json.loads((FIXTURE / "expected.json").read_text(encoding="utf8"))
        self.assertEqual(document["suite"], "hist-09-boundary-pair/0.1.0")
        self.assertEqual(expectations["suite"], document["suite"])
        self.assertEqual(len(document["cases"]), 6)
        self.assertEqual(set(expectations["results"]), {c["id"] for c in document["cases"]})
        for case in document["cases"]:
            with self.subTest(case=case["id"]):
                published, shots = case["published_enu_m"], case["occupations"]
                frozen = deepcopy((published, shots))
                original = review(published, shots)
                self.assertEqual(original, review(published, list(reversed(shots))))
                self.assertEqual((published, shots), frozen)
                expected = expectations["results"][case["id"]]
                for key in ("station_ticks", "resolved", "displaced"):
                    self.assertEqual(original[key], expected[key])
                for key in ("mean_enu_m", "repeat_3d_m", "horizontal_offset_m"):
                    exp = expected[key]
                    value = original[key]
                    if exp is None:
                        self.assertIsNone(value)
                    elif isinstance(exp, list):
                        self.assertEqual(len(value), len(exp))
                        for got, want in zip(value, exp):
                            self.assertAlmostEqual(got, want, places=9)
                    else:
                        self.assertAlmostEqual(value, exp, places=9)
