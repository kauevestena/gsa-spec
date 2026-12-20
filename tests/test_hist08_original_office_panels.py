"""Check the original Night of Rain absolute and signed relative witnesses."""
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures"
PACKAGE = ROOT / "hist-08-original-office-panels/0.1.0"


def expand(case, refs):
    points = []
    for ref, offsets in zip(refs, case["residuals_by_panel_m"], strict=True):
        e, n, z = ref
        points.extend([e-.4+.2*i, n, z+up] for i, up in enumerate(offsets))
    points.extend(case.get("additional_enu_m", []))
    return points


def score(points, config, crop):
    (west, lower), (east, upper) = crop["bounds_east_north_m"]
    road, vertical = crop["road_up_m"], crop["elevation_tolerance_m"]
    points = [p for p in points if west <= p[0] <= east and lower <= p[1] <= upper
              and abs(p[2]-road) <= vertical]
    panel_window = config["plane_half_width_m"]
    hits = [[p[2] for p in points if e-panel_window <= p[0] <= e+panel_window
             and n-panel_window <= p[1] <= n+panel_window
             and road-vertical <= p[2] <= road+vertical] for e,n,_ in config["reference_enu_m"]]
    residuals = [math.sqrt(sum((height-truth[2])**2 for height in measured)/len(measured)) if measured else None
                 for truth, measured in zip(config["reference_enu_m"], hits, strict=True)]
    worst = max(residuals) if None not in residuals else None
    absolute = worst is not None and worst <= config["absolute_max_m"] + 1e-12
    pair_residuals = []
    relative, relative_rmse = "insufficient_data", None
    for left, right in config["relative_pairs_zero_based"]:
        if min(len(hits[left]),len(hits[right])) < config["relative_min_hits"]:
            break
        observed = sum(hits[right])/len(hits[right]) - sum(hits[left])/len(hits[left])
        truth = config["reference_enu_m"][right][2] - config["reference_enu_m"][left][2]
        pair_residuals.append(observed-truth)
    else:
        relative_rmse = math.sqrt(sum(err*err for err in pair_residuals)/len(pair_residuals))
        relative = "passed" if relative_rmse <= config["relative_max_m"]+1e-12 else "failed"
    return dict(in_office=len(points), plane_counts=[len(row) for row in hits],
                absolute_status="passed" if absolute else "failed", worst_plane_rmse_m=worst,
                relative_status=relative, relative_rmse_m=relative_rmse, relative_pair_count=len(pair_residuals))


class OriginalRainOfficePanels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conf = json.loads((PACKAGE / "inputs.json").read_text())
        cls.expected = json.loads((PACKAGE / "expected.json").read_text())
        cls.crop = json.loads((ROOT / "hist-08-original-office-crop/0.1.0/support.json").read_text())

    def test_coordinates_and_configuration(self):
        c = self.conf
        self.assertEqual(c["suite"], self.expected["suite"])
        self.assertEqual(c["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(c["mission"], "HIST-08")
        layout = json.loads((ROOT / "hist-08-original-layout/0.1.0/layout.json").read_text())
        self.assertEqual([p["center_top_enu_m"] for p in layout["check_panels"]], c["reference_enu_m"])
        self.assertEqual((c["plane_half_width_m"],c["relative_min_hits"],c["absolute_max_m"],c["relative_max_m"]),
                         (.8,5,.20,.10))
        self.assertEqual(c["relative_pairs_zero_based"], [[0,1],[1,2]])

    def test_accuracy_modes_and_missing_panels(self):
        self.assertEqual(len(self.conf["cases"]), 7)
        for case in self.conf["cases"]:
            with self.subTest(case=case["id"]):
                result = score(expand(case,self.conf["reference_enu_m"]), self.conf, self.crop)
                for key, target in self.expected["cases"][case["id"]].items():
                    if key.endswith("rmse_m") and target is not None:
                        self.assertAlmostEqual(result[key],target,delta=1e-12)
                    else:
                        self.assertEqual(result[key],target)
