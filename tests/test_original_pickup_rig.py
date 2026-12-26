import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "fixtures/original-pickup-rig/0.1.0/cases.json").read_text())

class OriginalPickupRig(unittest.TestCase):
    def test_configuration(self):
        self.assertEqual(DATA["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(DATA["source"]["coordinator_blob"], "3c06b37badac8e786f9a6729d9e18da5a11e7a01")
        platform = DATA["platform"]
        mounts = DATA["mounted_navigation_rig"]
        self.assertEqual(len({m[0] for m in mounts}), 10)
        self.assertEqual((sum(m[1] for m in mounts), sum(m[2] for m in mounts)), (256, 27680))
        self.assertLessEqual(sum(m[1] for m in mounts), platform["rack_budget_w"])
        self.assertLessEqual(sum(m[2] for m in mounts), platform["rack_budget_g"])
        for case in DATA["configuration_cases"]:
            eligible = case["level"] >= platform["level"]
            chosen = mounts if eligible else []
            self.assertEqual(case, dict(level=case["level"], expected_success=eligible,
                reason="pickup.rig.ready" if eligible else "pickup.error.platform_requires_level_5",
                mount_count=len(chosen), power_w=sum(m[1] for m in chosen), weight_g=sum(m[2] for m in chosen),
                lidar_slots=[m[0] for m in chosen if m[0].startswith("slot_lidar_")],
                dual_heading=eligible, wheel_dmi=eligible))

    def test_unobstructed_step(self):
        def clamp(x, low, high):
            return max(low, min(high, x))
        for row in DATA["step_cases"]:
            grip = row["surface_grip"]
            drive_factor = 1.65 if row["four_wheel_drive"] else 0.48
            traction = grip * drive_factor * 6
            slope = math.sin(row["slope_rad"])
            resistance = 9.81 * slope
            initially = row["initial_speed_mps"]
            throttle = clamp(row["throttle"], 0, 1)
            request = throttle * 6 * (0.4 + 0.6 * min(1.2, grip))
            stall_branch = traction < 1.02 * resistance
            acceleration = traction - resistance if stall_branch else min(request, traction) - 0.45 * resistance - 0.14 * initially
            cap = 20 * clamp(grip * (1.05 if row["four_wheel_drive"] else 0.85), 0.35, 1)
            next_speed = clamp(initially + row["dt_s"] * acceleration, 0, cap)
            slip = clamp(1 - min(1, (traction / 6) / max(0.25, 1 + 2.5 * abs(slope))), .01, .95)
            expected = row["expected"]
            self.assertEqual(expected["stalled"], stall_branch and next_speed <= .05)
            for key, value in (("speed_mps", next_speed), ("distance_m", next_speed * row["dt_s"]),
                               ("slip_ratio", slip), ("autonomy_debit_s", row["dt_s"] * (1 if throttle > 0 else .25))):
                self.assertAlmostEqual(expected[key], value, places=8, msg=row["id"] + ":" + key)
        dry, wet, two, idle, cap = [r["expected"] for r in DATA["step_cases"]]
        self.assertLess(dry["slip_ratio"], wet["slip_ratio"])
        self.assertGreater(dry["speed_mps"], wet["speed_mps"])
        self.assertTrue(two["stalled"])
        self.assertEqual(two["distance_m"], 0)
        self.assertEqual(idle["autonomy_debit_s"], .05)
        self.assertEqual(cap["speed_mps"], 9.45)
        self.assertIn("original-pickup-rig/0.1.0/cases.json", (ROOT / "specs/original-pickup-rig.md").read_text())
