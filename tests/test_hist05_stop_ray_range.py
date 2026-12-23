import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-stop-ray-range/0.1.0/cases.json"


def dot(a, b):
    return sum(i*j for i, j in zip(a,b))


def unit(v):
    return [i/math.sqrt(dot(v,v)) for i in v]


def reconstruct(rays, limit):
    a,b=rays
    u,v=unit(a["direction"]),unit(b["direction"])
    w=[j-i for i,j in zip(a["origin"],b["origin"])]
    c=max(-1,min(1,dot(u,v)))
    if math.degrees(math.acos(abs(c)))<5:
        return {"reason":"insufficient_parallax"}
    d,e=dot(u,w),dot(v,w)
    s,t=(d-c*e)/(1-c*c),(c*d-e)/(1-c*c)
    if s<=0 or t<=0:
        return {"reason":"behind_ray"}
    if s>limit or t>limit:
        return {"reason":"reference_ray_range_exceeded"}
    pa=[i+s*j for i,j in zip(a["origin"],u)]
    pb=[i+t*j for i,j in zip(b["origin"],v)]
    return {"enu_m":[(i+j)/2 for i,j in zip(pa,pb)],
            "ray_separation_m":math.dist(pa,pb)}


class Hist05RayRangeTest(unittest.TestCase):
    def test_original_range_cases(self):
        fixture=json.loads(FIXTURE.read_text())
        self.assertEqual(fixture["max_ray_distance_m"],250)
        self.assertEqual(fixture["minimum_acute_angle_deg"],5)
        self.assertEqual(len(fixture["cases"]),6)
        for case in fixture["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(reconstruct(case["rays"],fixture["max_ray_distance_m"]),case["expected"])

    def test_skew_midpoint_is_not_ray_distance(self):
        fixture=json.loads(FIXTURE.read_text())
        case=next(c for c in fixture["cases"] if c["id"]=="skew_inclusive")
        result=reconstruct(case["rays"],250)
        self.assertGreater(math.dist(case["rays"][0]["origin"],result["enu_m"]),250)
        self.assertGreater(math.dist(case["rays"][1]["origin"],result["enu_m"]),250)
        self.assertEqual(result["ray_separation_m"],2)
