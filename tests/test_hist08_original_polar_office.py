"""Combine original recorded range pose, polar returns and isolated Office recipe."""
import json
import math
import struct
from pathlib import Path
import unittest

from test_hist08_original_range_replay import recover

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
PACKAGE = FIXTURES / "hist-08-original-polar-office/0.1.0"


def rotate(v, unit):
    # Quaternion-vector rotation via two cross products, independently of the
    # trigonometric matrix/inverse used to prepare the fixed polar witnesses.
    x, y, z, w = unit
    a, b, c = v
    tx, ty, tz = (2*(y*c-z*b), 2*(z*a-x*c), 2*(x*b-y*a))
    return [a+w*tx+y*tz-z*ty, b+w*ty+z*tx-x*tz, c+w*tz+x*ty-y*tx]


def review(points, enable):
    kept = []
    for i, point in enumerate(points):
        if enable:
            neighbors = sum(i != j and math.dist(point["position_enu_m"], other["position_enu_m"])**2
                            <= .45**2 + 1e-12 for j, other in enumerate(points))
            intensity_f32 = struct.unpack("<f", struct.pack("<f", point["intensity"]))[0]
            threshold_f32 = struct.unpack("<f", struct.pack("<f", .24))[0]
            if neighbors < 2 or intensity_f32 < threshold_f32:
                continue
        kept.append(point)
    inside = [p["label"] for p in kept if in_office(p["position_enu_m"])]
    return {"recipe_removed": len(points)-len(kept), "office_labels": inside}


def in_office(enu):
    e, n, u = enu
    return 501350 <= e <= 501650 and abs(n-7400836) <= 2 and abs(u-99.65) <= .40


class OriginalRainPolarOffice(unittest.TestCase):
    def test_replay_uses_original_order_and_recovered_pose(self):
        raw = json.loads((PACKAGE / "inputs.json").read_text())
        ref = json.loads((PACKAGE / "expected.json").read_text())
        self.assertEqual(raw["suite"], ref["suite"])
        self.assertEqual(raw["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        states = json.loads((FIXTURES / "hist-08-original-range-stations/0.1.0/stations.json").read_text())
        station0 = states["anchors"][0]["enu_m"]
        site = {"area_id": states["corridor"], "stations":
                [[station0[0]+i*states["station_spacing_m"], *station0[1:]]
                 for i in range(states["station_ids_inclusive"][1]+1)]}
        data = raw["slice"]
        self.assertEqual(data["time_s"], data["tick"]/60)
        self.assertTrue(data["rack_calibrated"])
        self.assertNotIn("pose", data)
        pose = recover(data["rain_ranges"], data["time_s"], site)
        self.assertIsNotNone(pose)
        half = pose["heading_rad"]/2
        yaw = [0, 0, math.sin(half), math.cos(half)]
        mount = data["mount"]
        self.assertEqual(mount["time_offset_s"], 0)
        points = []
        for i, (ret, target) in enumerate(zip(data["returns"], ref["georeferenced"], strict=True)):
            az, el, radius = (ret[k] for k in ("azimuth_rad", "elevation_rad", "range_m"))
            sensor = [math.cos(el)*math.cos(az)*radius, math.cos(el)*math.sin(az)*radius, math.sin(el)*radius]
            pivot = rotate(sensor, mount["sensor_to_body_xyzw"])
            body = [x+l for x,l in zip(pivot, mount["lever_arm_body_m"], strict=True)]
            origin = pose["position_enu_m"]
            enu = [x+o for x,o in zip(rotate(body, yaw), origin, strict=True)]
            point = {k: ret[k] for k in ("intensity", "number", "rain")}
            point.update(id=1024*data["tick"]+i, label=chr(65+i), position_enu_m=enu)
            for k in ("intensity", "number", "rain", "id", "label"):
                self.assertEqual(point[k], target[k])
            for x,y in zip(enu,target["position_enu_m"],strict=True):
                self.assertAlmostEqual(x,y,delta=1e-7)
            points.append(point)
        self.assertEqual(len(points), 7)
        for enable, key in ((False,"unfiltered"), (True,"filtered")):
            self.assertEqual(review(points, enable), ref["review"][key])
            flipped = [{**p, "rain": not p["rain"]} for p in points]
            self.assertEqual(review(flipped, enable), ref["review"][key])
        self.assertNotIn("A", review([p for p in points if in_office(p["position_enu_m"])],True)["office_labels"])
