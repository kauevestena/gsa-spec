"""Original ordinary finale footprint and two independent cloud coverage metrics."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-cloud-grid/0.1.0"


class FinaleCloudGridTest(unittest.TestCase):
    def test_original_cloud_grid(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text())
        expected = json.loads((FIXTURE / "expected.json").read_text())
        west, south, east, north = inputs["footprint_enu_m"]
        size = inputs["cell_m"]
        columns, rows = math.ceil((east - west) / size), math.ceil((north - south) / size)
        cells = {}
        for j in range(rows):
            for i in range(columns):
                x, y = west + i * size, south + j * size
                cells[i, j] = (x, y, min(x + size, east), min(y + size, north))

        def cell_at(x, y, _z):
            matches = [
                (i, j) for (i, j), (xl, yl, xh, yh) in cells.items()
                if xl <= x and (x < xh or (i == columns - 1 and x == xh))
                and yl <= y and (y < yh or (j == rows - 1 and y == yh))
            ]
            self.assertLessEqual(len(matches), 1)
            return list(matches[0]) if matches else None

        area = {(i, j): (xh - xl) * (yh - yl)
                for (i, j), (xl, yl, xh, yh) in cells.items()}
        self.assertEqual(set(area.values()), {1, 4})
        self.assertEqual(sum(area.values()), expected["area_m2"])
        self.assertEqual(len(cells), expected["total_cells"])
        self.assertEqual([cell_at(*sample) for sample in inputs["edge_samples_enu_m"]],
                         expected["edge_sample_cells"])
        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                counts = {(i, j): case["default_counts_south_north"][j] for i, j in cells}
                for i, j, count in case["count_overrides_east_north_count"]:
                    self.assertIn((i, j), counts)
                    counts[i, j] = count
                target = inputs["min_density_per_m2"]
                sparse = [f"{i}_{j}" for i, j in cells if counts[i, j] == 0
                          or counts[i, j] / area[i, j] + 1e-12 < target]
                point_count = sum(counts.values())
                covered = len(cells) - len(sparse)
                mean = point_count / sum(area.values())
                coverage_pass = point_count > 0 and covered / len(cells) + 1e-12 >= inputs["min_coverage"]
                density_pass = point_count > 0 and mean + 1e-12 >= target
                self.assertEqual([point_count, covered, mean, coverage_pass, density_pass, sparse],
                                 expected["cases"][case["id"]])
