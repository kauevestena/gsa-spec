import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-l4-facade-fan/0.1.0/cases.json"


class OriginalL4FacadeFan(unittest.TestCase):
    def test_original_geometry(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["scope"], "canonical_original_l4_geometry_no_mission_threshold_change")
        self.assertEqual(d["decision"], "D-14")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["profile_blob"], "0acb59d7b0e45d95814efaa17e9dd5bcb339aa32")
        self.assertEqual(d["profile"], {"id": "lidar-bench", "grade": 4, "sensor_units": 1,
                         "channels_per_sensor": 1, "lines_per_s": 10, "samples_per_line": 100,
                         "range_m": 50, "range_sigma_m": .02})
        self.assertAlmostEqual(d["elevation_rad"], -.15)
        self.assertAlmostEqual(d["azimuth_start_rad"], -math.pi/2)
        self.assertAlmostEqual(d["azimuth_end_rad"], math.pi/2)
        rays = []
        for i in range(100):
            a = (i/99-.5)*math.pi
            e = -.15
            rays.append((a, (math.cos(e)*math.cos(a), math.cos(e)*math.sin(a), math.sin(e))))
        self.assertTrue(all(abs(math.hypot(*v)-1) < 1e-12 and v[2] < 0 for _,v in rays))
        for i,(a,v) in enumerate(rays):
            self.assertAlmostEqual(v[0],rays[99-i][1][0],places=12)
            self.assertAlmostEqual(v[1],-rays[99-i][1][1],places=12)
        self.assertEqual([r["sample_index"] for r in d["prepared_rays"]], [0,1,49,50,98,99])
        for row in d["prepared_rays"]:
            a,v=rays[row["sample_index"]]
            self.assertAlmostEqual(row["azimuth_rad"],a,places=12)
            for x,y in zip(v,row["direction_lidar"]):
                self.assertAlmostEqual(x,y,places=12)
        ground=d["sample_ground"]
        v=rays[ground["sample_index"]][1]
        r=ground["sensor_height_m"]/-v[2]
        self.assertAlmostEqual(r,ground["expected_range_m"],places=12)
        self.assertAlmostEqual(r*v[0],ground["expected_forward_m"],places=12)
        facade=d["sample_facade"]
        v=rays[facade["sample_index"]][1]
        r=(facade["facade_y_m"]-facade["sensor_y_m"])/v[1]
        self.assertAlmostEqual(r,facade["expected_range_m"],places=12)
        for x,y in zip([r*k for k in v],facade["expected_hit_relative_m"]):
            self.assertAlmostEqual(x,y,places=12)
