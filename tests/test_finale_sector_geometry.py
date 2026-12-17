"""Original authored finale strips, not acceptance from field measurements."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-11-sector-geometry/0.1.0"


def serra_ground(east, north):
    return 100 + 28 * (min(1, max(0, (east - 501000) / 1000)) +
                       min(1, max(0, (north - 7401000) / 1000)))


def drive_up(row, east):
    return serra_ground(east, row["north_m"]) if row["is_serra"] else 100


def surface(row, east, north):
    base = drive_up(row, row["start_east_m"]) + (.12 if row["is_serra"] else .06)
    return base + row["grade"] * (east - row["start_east_m"]) + row["crossfall"] * (north - row["north_m"])


def accepts(row, probe):
    start, north = row["start_east_m"], row["north_m"]
    anchor = start + {"start": 0, "end": 64, "upload": 73}[probe["relative_to"]]
    east = anchor + probe["offset_enu_m"][0]
    up = drive_up(row, east if probe["kind"] == "lane" else anchor) + probe["offset_enu_m"][2]
    point = east, north + probe["offset_enu_m"][1], up
    if probe["kind"] == "lane":
        return start - 3 <= east <= start + 67 and abs(point[1] - north) <= .85 \
            and abs(up - drive_up(row, east)) <= 1
    pad = start + 73, north, drive_up(row, start + 73)
    return math.dist(point, pad) <= 5


class FinaleSectorGeometry(unittest.TestCase):
    def test_original_centreline_and_independent_check_patches(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual([row["id"] for row in inputs["sectors"]], list(expected["sectors"]))
        for row in inputs["sectors"]:
            with self.subTest(sector=row["id"]):
                start, north = row["start_east_m"], row["north_m"]
                target = expected["sectors"][row["id"]]
                self.assertEqual(start + 64, target["end_east_m"])
                self.assertEqual(start + 73, target["upload_east_m"])
                for x, want in zip((start, start + 64, start + 73), target["drive_up_m"]):
                    self.assertAlmostEqual(drive_up(row, x), want, places=10)
                for distance, check, edge in zip(inputs["chainages_m"], target["check_up_m"], target["north_edge_up_m"]):
                    self.assertAlmostEqual(surface(row, start + distance, north), check, places=10)
                    self.assertAlmostEqual(surface(row, start + distance, north + inputs["north_edge_offset_m"]),
                                           edge, places=10)
                self.assertEqual([accepts(row, probe) for probe in inputs["probes"]],
                                 expected["probe_matches_each_sector"])

    def test_lane_bounds_use_absolute_three_dimensional_position(self):
        serra = {"is_serra": True, "start_east_m": 501520, "north_m": 7401608}
        east, n = 501584, 7401608
        # A lane test must compare to the terrain at the candidate's
        # easting; applying a constant start height fails by 1.792 m.
        self.assertAlmostEqual(drive_up(serra, east) - drive_up(serra, 501520), 1.792)
        self.assertAlmostEqual(serra_ground(east, n), 133.376)
        self.assertTrue(accepts(serra, {"kind":"lane", "relative_to":"end", "offset_enu_m":[0,0,0]}))
