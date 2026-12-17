"""Original useful viaduct rectangle and independent prepared cloud gates."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-07-underside-grid/0.1.0"


class ViaductUndersideGrid(unittest.TestCase):
    def test_original_prepared_grid(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs["suite"], expected["suite"])
        west, south, east, north = inputs["footprint_enu_m"]
        low, high = inputs["height_window_m"]
        size = inputs["cell_m"]
        cols, rows = (east - west) // size, (north - south) // size
        cells = {(i, j): (west+i*size, south+j*size)
                 for j in range(rows) for i in range(cols)}
        area = len(cells) * size**2
        self.assertEqual((area, len(cells)), (expected["area_m2"], expected["total_cells"]))

        def cell_at(sample):
            x, y, z = sample
            if not low <= z <= high:
                return None
            hits = [(i, j) for (i, j), (xl, yl) in cells.items()
                    if (xl <= x and (x < xl + size or x == east == xl + size))
                    and (yl <= y and (y < yl + size or y == north == yl + size))]
            self.assertLessEqual(len(hits), 1)
            return list(hits[0]) if hits else None

        self.assertEqual([cell_at(p) for p in inputs["edge_samples_enu_m"]], expected["edge_cells"])
        self.assertEqual([c["id"] for c in inputs["cases"]], list(expected["cases"]))
        target = inputs["min_density_per_m2"]
        for c in inputs["cases"]:
            with self.subTest(case=c["id"]):
                counts = {cell: (20 if i < c["first_n_cells_at_20"] else 0)
                          for i, cell in enumerate(cells)}
                counts[0, 0] += c["extra_in_first_cell"]
                for i, j, n in c.get("overrides", []):
                    self.assertIn((i, j), counts)
                    counts[i, j] = n
                sparse = [cell for cell, n in counts.items() if n == 0 or n / size**2 + 1e-12 < target]
                count = sum(counts.values())
                covered = len(cells) - len(sparse)
                mean = count / area
                self.assertEqual({
                    "count": count, "covered": covered, "mean_density": mean,
                    "coverage_passed": count > 0 and covered / len(cells) + 1e-12 >= inputs["min_coverage"],
                    "density_passed": count > 0 and mean + 1e-12 >= target,
                    "first_gap": list(sparse[0]), "last_gap": list(sparse[-1]),
                }, expected["cases"][c["id"]])
