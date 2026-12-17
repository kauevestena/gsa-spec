"""Original finale Office station fit, before corridor quality evaluation."""
import json
from math import sqrt
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-pavement-fit/0.1.0"


def read(name):
    return json.loads((FIXTURE / name).read_text(encoding="utf-8"))


def station_observation(case):
    points = case["section_points_enu_m"]
    if case["extractor_explicit_gap"] or len(points) < 15:
        return None
    count = len(points)
    e0, n0, z0 = (sum(axis) / count for axis in zip(*points))
    offsets = [(e - e0, n - n0, z - z0) for e, n, z in points]
    ee = sum(e * e for e, _, _ in offsets)
    nn = sum(n * n for _, n, _ in offsets)
    en = sum(e * n for e, n, _ in offsets)
    ez = sum(e * z for e, _, z in offsets)
    nz = sum(n * z for _, n, z in offsets)
    determinant = ee * nn - en * en
    if determinant <= 1e-8:
        return None
    grade = (ez * nn - nz * en) / determinant
    crossfall = (nz * ee - ez * en) / determinant
    vertical_rmse = sqrt(sum((z - grade * e - crossfall * n) ** 2 for e, n, z in offsets) / count)
    station_e, station_n = case["station_center_en_m"]
    return {
        "elevation_m": z0 + grade * (station_e - e0) + crossfall * (station_n - n0),
        "grade_fraction": grade,
        "crossfall_fraction": crossfall,
        "fit_vertical_rmse_m": vertical_rmse,
        "rut_depth_mm": case["extracted_rut_depth_mm"],
        "simulated_iri_m_per_km": 1.2 + 100 * sqrt(max(0.0, vertical_rmse ** 2 - .004 ** 2)),
        "lidar_count": count,
    }


class FinalePavementFit(unittest.TestCase):
    def test_original_station_observation_and_gaps(self):
        inputs, expected = read("inputs.json"), read("expected.json")
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual([c["id"] for c in inputs["cases"]], [r["id"] for r in expected["results"]])
        for case, result in zip(inputs["cases"], expected["results"]):
            with self.subTest(case=case["id"]):
                actual, target = station_observation(case), result["observation"]
                if target is None:
                    self.assertIsNone(actual)
                else:
                    self.assertEqual(actual.keys(), target.keys())
                    for key, value in target.items():
                        precision = 6 if key == "simulated_iri_m_per_km" else 9
                        self.assertAlmostEqual(actual[key], value, places=precision, msg=key)

    def test_no_gap_interpolation_or_mean_height_substitution(self):
        by_id = {case["id"]: case for case in read("inputs.json")["cases"]}
        good, gap = by_id["noisy_tilted_plane"], by_id["explicit_gap_is_not_infilled"]
        mean_up = sum(p[2] for p in good["section_points_enu_m"]) / len(good["section_points_enu_m"])
        self.assertAlmostEqual(mean_up, 12.0075, places=9)
        self.assertNotAlmostEqual(station_observation(good)["elevation_m"], mean_up)
        self.assertIsNone(station_observation(gap))
