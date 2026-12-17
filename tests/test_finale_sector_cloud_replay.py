"""Composed ordinary-sector fixture, using synthetic prepared LiDAR records."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-cloud-replay/0.1.0"


def generate(inputs, case):
    west, south, up = inputs["origin_enu_m"]
    step = inputs["cell_side_m"]
    omit = {tuple(cell) for cell in case.get("omit_cells", [])}
    extra = {(i, j): count for i, j, count in case.get("add_counts", [])}
    z_shift = case.get("up_offset_by_east_column", {})
    rows = []
    for j in range(2):
        for i in range(32):
            count = 0 if (i, j) in omit else inputs["counts_by_south_then_north"][j]
            for n in range(count + extra.get((i, j), 0)):
                sample_id = len(rows) + 1
                p = (west + i * step + .25 + n * .001,
                     south + j * step + .25, up + z_shift.get(str(i), 0))
                rows.append((sample_id, sample_id / 1000.0, p, 1))
    samples = rows[:]
    for row in rows[:case.get("append_id_duplicates", 0)]:
        samples.append(row)
    for i, (_, time, position, number) in enumerate(rows[:case.get("append_spatial_duplicates", 0)]):
        samples.append((len(rows) + i + 1, time, position, number))
    return samples


def evaluate(inputs, rows):
    seen_ids, seen_keys, retained = set(), set(), []
    for sample_id, time, p, number in rows:
        if sample_id in seen_ids:
            continue
        seen_ids.add(sample_id)
        key = (round(time * 1e9), *(round(coord * 1e5) for coord in p), number)
        if key in seen_keys:
            continue
        seen_keys.add(key)
        retained.append(p)

    west, south, height = inputs["origin_enu_m"]
    width, length = inputs["ordinary_box_size_m"]
    east, north = west + width, south + length
    size = inputs["cell_side_m"]
    columns, rows_n = math.ceil(width / size), math.ceil(length / size)
    counts = {(i, j): 0 for j in range(rows_n) for i in range(columns)}
    for x, y, _z in retained:
        if west <= x <= east and south <= y <= north:
            i = min(math.floor((x - west) / size), columns - 1)
            j = min(math.floor((y - south) / size), rows_n - 1)
            counts[i, j] += 1
    eps = 1e-12
    target = inputs["target_density_per_m2"]
    covered = 0
    for (i, j), count in counts.items():
        area = min(size, width - size * i) * min(size, length - size * j)
        covered += count > 0 and count / area + eps >= target
    mean = sum(counts.values()) / (width * length)
    coverage_ok = bool(retained) and covered / len(counts) + eps >= inputs["min_cell_coverage"]
    density_ok = bool(retained) and mean + eps >= target

    planes = []
    reasons = set()
    if covered < len(counts):
        reasons.add("cq.failure.lidar_density")
    if not coverage_ok:
        reasons.add("cq.failure.lidar_coverage")
    if not density_ok:
        reasons.add("cq.failure.lidar_mean_density")
    for chainage in inputs["check_chainages_m"]:
        centre_x, centre_y = west + chainage, south + length / 2
        residuals = [z - height for x, y, z in retained
                     if abs(x - centre_x) <= 1 and abs(y - centre_y) <= 1.25 and abs(z - height) <= .4]
        rmse = math.sqrt(sum(r*r for r in residuals) / len(residuals)) if residuals else None
        passed = rmse is not None and rmse <= inputs["check_rmse_m"] + eps
        if not passed:
            reasons.add("cq.failure.plane_no_samples" if not residuals else "cq.failure.plane_rmse_exceeded")
        planes.append([len(residuals), round(rmse, 12) if rmse is not None else None, passed])
    passed = coverage_ok and density_ok and all(plane[2] for plane in planes)
    return [len(rows), len(retained), covered, mean, coverage_ok, density_ok, planes, passed, sorted(reasons)]


class FinaleCloudReplayTest(unittest.TestCase):
    def test_composed_original_ordinary_cloud(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text())
        expected = json.loads((FIXTURE / "expected.json").read_text())
        self.assertEqual({case["id"] for case in inputs["cases"]}, set(expected))
        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(evaluate(inputs, generate(inputs, case)), expected[case["id"]])
