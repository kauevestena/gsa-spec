import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class OriginalExportReferenceTest(unittest.TestCase):
    def test_planned_scope_and_geojson_roundtrip(self):
        x = json.loads((ROOT / "fixtures/original-export-reference/0.1.0/cases.json").read_text())
        self.assertEqual(x["scope"], "original_F20_planned_expansion_reference_not_export_implementation")
        self.assertEqual(x["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(x["source"]["status"], "specified_not_implemented_E1_after_1.0")
        geo = x["geojson"]
        self.assertEqual(geo["synthetic_anchor_lon_lat_h"], [-30, 0, 0])
        self.assertEqual(geo["ellipsoid"], {"a_m": 6378137, "inverse_flattening": 298.257223563})
        self.assertEqual(geo["max_round_trip_error_m"], .001)
        a = geo["ellipsoid"]["a_m"]
        f = 1 / geo["ellipsoid"]["inverse_flattening"]
        e2 = f * (2 - f)
        lon0 = math.radians(-30)
        origin = (a * math.cos(lon0), a * math.sin(lon0), 0)
        for row in geo["examples"]:
            lon, lat, h = row["synthetic_geojson_lon_lat_h"]
            self.assertTrue(row["synthetic_world"])
            self.assertTrue(-180 <= lon <= 180 and -90 <= lat <= 90)
            lam, phi = math.radians(lon), math.radians(lat)
            normal = a / math.sqrt(1 - e2 * math.sin(phi)**2)
            xyz = ((normal + h)*math.cos(phi)*math.cos(lam),
                   (normal + h)*math.cos(phi)*math.sin(lam),
                   (normal*(1-e2) + h)*math.sin(phi))
            dx, dy, dz = (v - ref for v, ref in zip(xyz, origin))
            recovered = (-math.sin(lon0)*dx + math.cos(lon0)*dy,
                         dz, math.cos(lon0)*dx + math.sin(lon0)*dy)
            self.assertLess(math.dist(recovered, row["local_enu_m"]), .001)
            self.assertNotAlmostEqual(h, row["local_orthometric_height_m"])
        self.assertGreater(abs(geo["examples"][1]["synthetic_geojson_lon_lat_h"][2] -
                               geo["examples"][1]["local_enu_m"][2]), .001)

    def test_original_las_csv_arithmetic_only(self):
        x = json.loads((ROOT / "fixtures/original-export-reference/0.1.0/cases.json").read_text())
        las = x["las"]
        self.assertEqual((las["version"], las["point_format"], las["xyz_scale_m"]), ("1.4", 6, .001))
        self.assertEqual((las["gps_global_encoding_bit0"], las["seconds_per_week"]), (0, 604800))
        self.assertEqual(las["quantization_max_axis_m"], .0005)
        row = las["illustration"]
        for point, offset, integer, decoded in zip(row["estimated_point_m"], row["local_offset_m"],
                                                   row["stored_integer_xyz"], row["decoded_m"]):
            self.assertEqual(round((point - offset) / las["xyz_scale_m"]), integer)
            self.assertAlmostEqual(offset + integer*las["xyz_scale_m"], decoded)
            self.assertLessEqual(abs(decoded-point), las["quantization_max_axis_m"])
        for row in las["week_time_examples"]:
            self.assertEqual(row["synthetic_time_s"] % las["seconds_per_week"], row["week_time_s"])
        self.assertEqual(x["csv_header"], "time_s,e_m,n_m,h_m,H_m,qx,qy,qz,qw,solution")
