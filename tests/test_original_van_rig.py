import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class OriginalEngineeringVanRig(unittest.TestCase):
    def test_configuration_and_mascot(self):
        data = json.loads((ROOT / "fixtures/original-van-rig/0.1.0/cases.json").read_text())
        self.assertEqual(data["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(data["source"]["coordinator_blob"], "07a165164925ec8ea8114bd7fe08dc144437b628")
        p = data["platform"]
        mounts = data["mounted_navigation_rig"]
        self.assertEqual(len(mounts), 12)
        self.assertEqual(len({row[0] for row in mounts}), 12)
        self.assertLessEqual(sum(row[1] for row in mounts), p["rack_budget_w"])
        self.assertLessEqual(sum(row[2] for row in mounts), p["rack_budget_g"])
        self.assertEqual(data["mascot_reference"], dict(retired_dashboard_mascot=True, injured=False,
            stress=0, feeds_stabilization_error=False, bobble_visual_only=True,
            note_key="mascot.gimbalina.van_retired_happy"))
        for row in data["configuration_cases"]:
            eligible = row["level"] >= p["level"]
            selected = mounts if eligible else []
            actual = dict(level=row["level"], expected_success=eligible,
                reason="van.rig.configured" if eligible else "van.error.platform_requires_level_6",
                mount_count=len(selected), power_w=sum(r[1] for r in selected), weight_g=sum(r[2] for r in selected),
                lidar_slots=[r[0] for r in selected if r[0].startswith("slot_lidar_")],
                pavement_slots=[r[0] for r in selected if r[0].startswith("slot_pavement_cam_")],
                panoramic=eligible, dual_heading=eligible, wheel_dmi=eligible)
            self.assertEqual(actual, row)
        required = {"handcart", "bicycle", "scooter", "car", "kombi", "pickup", "van"}
        for row in data["fleet_cases"]:
            self.assertEqual(required.issubset(row["owned"]), row["preserves_all"])

    def test_replay(self):
        data = json.loads((ROOT / "fixtures/original-van-rig/0.1.0/cases.json").read_text())
        p = data["platform"]
        for row in data["replay_cases"]:
            speed = min(row["target_speed_mps"], p["max_speed_mps"])
            remaining = row["distance_m"]
            distance = elapsed = 0.0
            autonomy = max(0, p["autonomy_s"] - row["initial_used_autonomy_s"])
            used = row["initial_used_storage"]
            reason = None
            while remaining > 1e-6:
                if autonomy <= 0:
                    reason = "van.capture_stopped.autonomy_exhausted"
                    break
                if used >= p["storage_capacity"]:
                    reason = "van.capture_stopped.virtual_storage_full"
                    break
                step = min(0.5, remaining / speed, autonomy)
                cost = math.ceil(row["storage_per_s"] * step)
                if used + cost > p["storage_capacity"]:
                    used = p["storage_capacity"]
                    reason = "van.capture_stopped.virtual_storage_full"
                    break
                travel = speed * step
                distance += travel
                remaining = max(0, remaining - travel)
                elapsed += step
                autonomy = max(0, autonomy - step)
                used += cost
            actual = dict(completed=reason is None, reason=reason, distance_m=round(distance,3),
                elapsed_s=round(elapsed,3), peak_speed_mps=speed, consumed_storage=used,
                remaining_autonomy_s=round(autonomy,3))
            self.assertEqual(actual, row["expected"], row["id"])
        self.assertIn("original-van-rig/0.1.0/cases.json", (ROOT/"specs/original-van-rig.md").read_text())
