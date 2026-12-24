import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-lidar-ray-georeferencing/0.1.0/cases.json"


def rotate_z(p, angle):
    a = math.radians(angle)
    return [p[0]*math.cos(a)-p[1]*math.sin(a), p[0]*math.sin(a)+p[1]*math.cos(a), p[2]]


def add(a, b):
    return [x+y for x,y in zip(a,b)]


def prepared_report(d, case):
    p0, p1 = d["trajectory"]["poses"]
    lo, hi = p0["time_s"], p1["time_s"]
    samples, poses = [], []
    missing = 0
    for r in case["raw_rays"]:
        t = r["raw_timestamp_s"] + case["time_offset_s"]
        if not math.isfinite(t) or not lo <= t <= hi:
            missing += 1
            continue
        u = (t-lo)/(hi-lo)
        pos = [a+(b-a)*u for a,b in zip(p0["position_enu_m"],p1["position_enu_m"])]
        in_body = add(d["mount"]["lever_arm_body_m"], rotate_z(r["local_point_lidar_m"], d["mount"]["sensor_to_body_yaw_deg"]))
        p = add(pos, rotate_z(in_body,d["trajectory"]["body_to_map_yaw_deg"]))
        samples.append(dict(sample_id=r["ray_sequence"],physical_timestamp_s=t,map_position_enu_m=p,
                            intensity=r["intensity"],return_number=r["return_number"],
                            is_spurious_rain=r["is_spurious_rain"],classification_id=0))
        poses.append((t,pos))
    spacing = 0.0
    if poses:
        earliest, latest = min(poses), max(poses)
        if latest[0] > earliest[0]+1e-9:
            spacing = math.dist(earliest[1],latest[1])/(latest[0]-earliest[0])/d["nominal_scan_line_rate_hz"]
    return samples,missing,[d["diagnostic_out_of_window"]] if missing else [],bool(samples),spacing


class OriginalLidarRayGeoreferencing(unittest.TestCase):
    def test_prepared_cases(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["scope"], "original_per_ray_estimated_trajectory_reference_not_live_acquisition_or_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["georeferencer_blob"], "036ab44fb853e454438577f054226fde1667d7a3")
        self.assertEqual(d["source"]["trajectory_blob"], "9df910786ef2285adcf2dc2fa39f51e6801ef058")
        self.assertEqual(d["source"]["compose_blob"], "c9b956a886dee8a1e22055440586d75a6ea78b35")
        self.assertEqual(len(d["cases"]),6)
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                rows, rejected, diag, success, spacing = prepared_report(d,c)
                self.assertEqual(len(rows),len(c["expected_samples"]))
                for row,wanted in zip(rows,c["expected_samples"]):
                    self.assertEqual(row.keys(), wanted.keys())
                    for pos,expected in zip(row["map_position_enu_m"],wanted["map_position_enu_m"]):
                        self.assertAlmostEqual(pos,expected,places=12)
                    self.assertEqual({k:v for k,v in row.items() if k!="map_position_enu_m"},
                                     {k:v for k,v in wanted.items() if k!="map_position_enu_m"})
                self.assertEqual((rejected,diag,success),(c["expected_rejected"],c["expected_diagnostics"],c["expected_success"]))
                self.assertAlmostEqual(spacing,c["expected_spacing_m"],places=12)
