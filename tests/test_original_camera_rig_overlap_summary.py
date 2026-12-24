import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-camera-rig-overlap-summary/0.1.0/cases.json"


def pair(a, b):
    if a is None or b is None:
        return None
    aa = (a[2]-a[0])*(a[3]-a[1])
    bb = (b[2]-b[0])*(b[3]-b[1])
    if aa <= 0 or bb <= 0:
        return None
    intersection = max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
    return intersection/max(aa,bb)


class OriginalRigOverlapSummary(unittest.TestCase):
    def test_prepared_summary(self):
        d = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_diagnostic_summary_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["rig_blob"], "5adeca2ae4297e1dd49d76e14800991588aef541")
        self.assertEqual(d["source"]["overlap_blob"], "22f827f1b8f83a20c715a4a4cd17d71c3cb36148")
        self.assertEqual(d["minimum_overlap"], .60)
        self.assertEqual(len(d["cases"]), 6)
        self.assertEqual(len({c["id"] for c in d["cases"]}), 6)
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                f = c["footprints_enu_m"]
                values = [pair(a,b) for a,b in zip(f,f[1:])]
                self.assertEqual(values,c["expected_pair_overlap"])
                valid = [x for x in values if x is not None]
                self.assertEqual(sum(x is None for x in values),c["expected_missing_pair_count"])
                self.assertAlmostEqual(sum(valid)/len(valid) if valid else 0, c["expected_original_mean"])
                self.assertEqual(bool(valid) and all(x>=d["minimum_overlap"] for x in valid),c["expected_original_summary_pass"])
