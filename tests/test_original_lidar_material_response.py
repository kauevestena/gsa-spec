import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "fixtures/original-lidar-material-response/0.1.0/cases.json").read_text())


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


class OriginalLidarMaterialResponse(unittest.TestCase):
    def test_original_lidar_material_response(self):
        assert DATA["scope"] == "original_simulation_parameters_not_empirical_material_measurements_or_mission_gate"
        assert DATA["source"] == {
            "original_revision": "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
            "material_blob": "67fd9502f88c1a3b7433382be22a6539604d7a76",
            "bench_blob": "c9b956a886dee8a1e22055440586d75a6ea78b35",
            "test_blob": "61185cf938563fb5c190a327743ce4cb4c21cd72",
        }
        expected = {"asphalt": (.8, 0), "concrete": (.9, 0), "metal": (.7, 0),
                    "glass": (.1, .7), "water": (.05, 0), "vegetation": (.6, .4)}
        materials = {m["id"]: (m["normal_return_probability"], m["transmission_factor"])
                     for m in DATA["materials"]}
        assert len(DATA["materials"]) == 6 and materials == expected
        c = DATA["constants"]
        assert c == {"incidence_cosine_floor": .1, "rain_range_factor": .8,
                     "rain_spurious_rate": .02, "minimum_residual_energy": .1,
                     "max_returns_per_pulse": 3, "advance_m": .01}
        assert len(DATA["probability_cases"]) == 11
        for row in DATA["probability_cases"]:
            n, _ = materials[row["material"]]
            p = clamp(n * max(c["incidence_cosine_floor"], clamp(abs(row["cos_incidence"])))
                      * clamp(row["residual_energy"]))
            assert math.isclose(p, row["expected_probability"], abs_tol=1e-12), row["id"]
        assert len(DATA["ranges"]) == 2
        for row in DATA["ranges"]:
            expected_range = row["nominal_m"] * (c["rain_range_factor"] if row["is_raining"] else 1)
            assert math.isclose(expected_range, row["expected_m"], abs_tol=1e-12)
        trace = DATA["vegetation_trace"]
        energy = trace["initial_energy"]
        assert len(trace["expected_after_transmissions"]) == 3
        for next_energy in trace["expected_after_transmissions"]:
            assert energy >= c["minimum_residual_energy"]
            energy *= materials["vegetation"][1]
            assert math.isclose(energy, next_energy, abs_tol=1e-12)
        assert trace["expected_stop_before_fourth"] and energy < c["minimum_residual_energy"]
        assert all(m not in materials for m in DATA["invalid_material_ids"])
        assert all(r <= 0 for r in DATA["invalid_nominal_ranges_m"])
