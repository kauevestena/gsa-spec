"""Original rain range station spacing and round-to-even selection only."""
import json
import unittest
from pathlib import Path


class RainOriginalRangeStationTest(unittest.TestCase):
    def test_source_pinned_station_origins_and_easting_selection(self):
        fixtures = Path(__file__).resolve().parents[1] / "fixtures"
        layout = json.loads((fixtures / "hist-08-original-layout/0.1.0/layout.json").read_text())
        stations = json.loads((fixtures / "hist-08-original-range-stations/0.1.0/stations.json").read_text())
        self.assertEqual(stations["suite"], "hist-08-original-range-stations/0.1.0")
        self.assertEqual((stations["mission"], stations["corridor"]), (layout["mission"], layout["area"]))
        self.assertEqual(stations["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(stations["nearest_tie"], "even")
        self.assertEqual((stations["station_spacing_m"], stations["north_offset_m"],
                          stations["station_up_m"], stations["station_ids_inclusive"]), (10, 3.8, 100, [0, 30]))
        spacing = stations["station_spacing_m"]
        start, finish = layout["centerline_enu_m"]
        lo, hi = stations["station_ids_inclusive"]
        self.assertEqual(finish[0] - start[0], hi * spacing)
        self.assertEqual([anchor["id"] for anchor in stations["anchors"]], [0, 1, 15, 30])
        for anchor in stations["anchors"]:
            self.assertEqual(anchor["enu_m"], [start[0] + spacing * anchor["id"],
                              start[1] + stations["north_offset_m"], stations["station_up_m"]])
        probes = stations["probes"]
        self.assertEqual(len({q["east_m"] for q in probes}), len(probes))
        self.assertEqual(len(probes), 12)
        self.assertEqual((probes[0]["east_m"], probes[-1]["east_m"]),
                         (layout["upload_pads_enu_m"][0][0], layout["upload_pads_enu_m"][-1][0]))
        for q in probes:
            with self.subTest(east=q["east_m"]):
                station = max(lo, min(hi, round((q["east_m"] - start[0]) / spacing)))
                self.assertEqual(station, q["station"])


if __name__ == "__main__":
    unittest.main()
