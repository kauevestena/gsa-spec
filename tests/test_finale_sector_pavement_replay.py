"""Compose the existing HIST-11 centre-strip, wide-fit, and pavement-QC references."""
import json
from math import sqrt
from pathlib import Path
import unittest

from test_finale_sector_pavement_fit import station_observation
from test_finale_sector_pavement_qc import review
from test_finale_sector_strip_support import support

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-pavement-replay/0.1.0"


def replay(inputs, case):
    sector = inputs["sector"]
    template = inputs["station_template"]
    witness = inputs["noisy_station"]
    gaps, observations, candidates = {}, {}, {}
    errors = []
    for index in range(sector["section_count"]):
        noisy = index == witness["index"]
        offsets = template["wide_only_north_offsets_m" if index in case["wide_only"] else "north_offsets_m"]
        rows = [
            (index + east, north, sector["base_up_m"] + north * sector["crossfall"]
             + (witness["checker_amplitude_m"] * (-1) ** (x + y) if noisy else 0))
            for x, east in enumerate(template["east_offsets_m"])
            for y, north in enumerate(offsets)
        ]
        camera = [] if index in case["camera_absent"] else [{
            "chainage_m": index + template["camera_offset_m"], "strip_index": 0,
            "occluded": index in case["occluded"],
            "lens_obstruction": .3 if index in case["lens_blocked"] else 0,
            "rut_mm": witness["camera_rut_mm"] if noisy else 0,
        }]
        strip = support(dict(id=case["id"], lidar=[
            dict(chainage_m=e, offset_m=n, synthetic_rain=False) for e, n, _ in rows
        ], camera=camera), index)
        station_e = sector["start_east_m"] + index + .5
        wide = {
            "section_points_enu_m": [
                (sector["start_east_m"] + e, sector["north_m"] + n, z)
                for e, n, z in rows if index <= e < index + 1 and abs(n) <= 1.25
            ],
            "station_center_en_m": [station_e, sector["north_m"]],
        }
        if strip["gap_reason"]:
            gaps[index] = strip["gap_reason"]
            # Demonstrate that these are support gaps, not fit failures.
            candidates[index] = station_observation(dict(wide, extractor_explicit_gap=False,
                                                          extracted_rut_depth_mm=0))
            continue
        fit = station_observation(dict(wide, extractor_explicit_gap=False,
                                       extracted_rut_depth_mm=round(strip["rut_mm"], 3)))
        if fit is None:
            continue
        section_id = f'{sector["id"]}_strip_0_st_{index:03d}'
        result = {k: v for k, v in fit.items() if k not in ("grade_fraction", "fit_vertical_rmse_m")}
        observations[index] = dict(section_id=section_id, chainage_m=index + .5, **result)
        errors.append(dict(section=index, points=fit["lidar_count"], errors=[
            fit["elevation_m"] - sector["base_up_m"], fit["crossfall_fraction"] - sector["crossfall"],
            fit["rut_depth_mm"], fit["simulated_iri_m_per_km"] - 1.2,
        ]))
    verdict = review(dict(id=case["id"], omit=list(range(sector["section_count"])),
                          overrides=[], append=errors, default_errors=[]), sector["section_count"], 0)
    return gaps, observations, candidates, verdict


class FinalePavementReplay(unittest.TestCase):
    def test_original_support_controls_wide_fit_and_coverage(self):
        inputs, expected = (json.loads((FIXTURE / f).read_text(encoding="utf-8"))
                            for f in ("inputs.json", "expected.json"))
        self.assertEqual(inputs["suite"], expected["suite"])
        for case, target in zip(inputs["cases"], expected["results"], strict=True):
            with self.subTest(case=case["id"]):
                gaps, observations, candidates, verdict = replay(inputs, case)
                self.assertEqual(gaps, {int(k): v for k, v in target["gaps"].items()})
                self.assertEqual(set(candidates), set(gaps))
                self.assertTrue(all(fit is not None and fit["lidar_count"] == 16
                                    for fit in candidates.values()))
                self.assertEqual(set(observations), set(range(64)) - set(gaps))
                self.assertEqual(verdict["recollect_sections"], sorted(gaps))
                for key in ("id", "passes", "covered", "coverage", "failure_keys"):
                    self.assertEqual(verdict[key], target[key])
                self.assertAlmostEqual(verdict["rmse"][0], 0, places=9)
                self.assertAlmostEqual(verdict["rmse"][1], 0, places=9)
                self.assertAlmostEqual(verdict["rmse"][2], 2.124 / sqrt(target["covered"]), places=9)
                self.assertAlmostEqual(verdict["rmse"][3], .3 / sqrt(target["covered"]), places=9)
                measured = observations[inputs["noisy_station"]["index"]]
                self.assertEqual(measured.keys(), expected["noisy_observation"].keys())
                for key, value in expected["noisy_observation"].items():
                    if isinstance(value, float):
                        self.assertAlmostEqual(measured[key], value, places=9, msg=key)
                    else:
                        self.assertEqual(measured[key], value)
