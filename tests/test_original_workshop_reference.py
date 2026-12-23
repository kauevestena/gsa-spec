import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class OriginalWorkshopReferenceTest(unittest.TestCase):
    def test_original_reference_and_separate_scalar_illustration(self):
        x = json.loads((ROOT / "fixtures/original-workshop-reference/0.1.0/cases.json").read_text())
        self.assertEqual(x["version"], "0.1.0")
        self.assertEqual(x["scope"], "original_workshop_reference_not_port_certification")
        self.assertEqual(x["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(x["original_limits"], {
            "minimum_intrinsics_training_poses": 3,
            "minimum_intrinsics_validation_poses": 1,
            "intrinsics_held_out_rmse_px": 1.5,
            "minimum_distinct_extrinsics_planes": 3,
            "extrinsics_held_out_rmse_m": 0.05,
            "time_residual_rmse_m": 0.02,
        })
        self.assertEqual([r["reason"] for r in x["original_rejections"]], [
            "calibration.extrinsics.coplanar_or_parallel_normals",
            "calibration.extrinsics.unobservable_motion_or_geometry",
            "calibration.timesync.constant_velocity_unobservable",
        ])
        w = x["workshop_example"]
        self.assertEqual(w["blocked_level"] + 1, w["minimum_owned_platform_level"])
        self.assertEqual(w["blocked_fee_coords"], 0)
        self.assertEqual(w["base_arcade_fee_coords"] * (1 - w["discount_fraction"]), w["arcade_fee_coords"])
        self.assertEqual(w["starting_balance_coords"] - w["arcade_fee_coords"], w["balance_after_arcade_coords"])
        self.assertEqual(w["balance_after_arcade_coords"] - w["technical_fee_coords"], w["balance_after_technical_coords"])
        self.assertTrue(w["technical_undo_restores_failed_residual"])
        d = x["illustration"]
        for p in d["indistinguishable_parameters"]:
            for row in d["constant_speed_rows"]:
                self.assertAlmostEqual(p["lever_m"] + row["speed_mps"] * p["offset_s"], row["residual_m"])
        a, b = d["varied_training"]
        offset = (b["residual_m"] - a["residual_m"]) / (b["speed_mps"] - a["speed_mps"])
        lever = a["residual_m"] - a["speed_mps"] * offset
        self.assertAlmostEqual(offset, .02)
        self.assertAlmostEqual(lever, .1)
        h = d["held_out"]
        self.assertAlmostEqual(lever + h["speed_mps"] * offset, h["residual_m"])
