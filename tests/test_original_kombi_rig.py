import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "fixtures/original-kombi-rig/0.1.0/cases.json").read_text())

class OriginalKombiRig(unittest.TestCase):
    def test_configuration(self):
        self.assertEqual(DATA["source"]["coordinator_blob"], "c85745e45a21eb55b59e8eed8c7463dd26d90cb6")
        p = DATA["platform"]
        m = DATA["mounted_tactical_rig"]
        self.assertEqual(len({r[0] for r in m}), 8)
        self.assertEqual((sum(r[1] for r in m), sum(r[2] for r in m)), (232,23380))
        self.assertLessEqual(sum(r[1] for r in m), p["rack_budget_w"])
        self.assertLessEqual(sum(r[2] for r in m), p["rack_budget_g"])
        for row in DATA["configuration_cases"]:
            grade = row["lidar_grade"]
            if grade > p["level"] or row["player_level"] < grade:
                reason = f"kombi.error.lidar_l{grade}_requires_level_{grade}"
            elif row["include_dual"]:
                reason = "kombi.error.dual_antenna_requires_level_5"
            else:
                reason = "kombi.rig.configured"
            ok = reason == "kombi.rig.configured"
            selected = [r for r in m if (row["include_dmi"] or r[0] != "slot_wheel_dmi") and
                (row["include_panorama"] or r[0] != "slot_cam_360")] if ok else []
            self.assertEqual(row["expected"], dict(success=ok, reason=reason,
                mount_count=len(selected), power_w=sum(r[1] for r in selected), weight_g=sum(r[2] for r in selected),
                wheel_dmi=ok and row["include_dmi"], dual_heading=False, supports_ppk=ok,
                capabilities=["lidar_l4","dmi","imu_tatica","ppk"] if ok else []))
        for returns, units in DATA["storage_cases"]:
            self.assertEqual((returns+999)//1000, units)

    def test_corridor(self):
        p = DATA["platform"]
        for row in DATA["corridor_cases"]:
            distance = elapsed = blackout = 0.0
            total = pending = peak = 0
            unloads = []
            reason = "kombi.corridor.completed"
            def units():
                return (pending + 999)//1000
            for i, seg in enumerate(row["segments"]):
                if seg["speed_mps"] > p["max_speed_mps"] + 1e-6:
                    reason = "kombi.error.segment_speed_exceeds_platform_limit"
                    break
                travelled = seg["length_m"] * seg["passes"]
                duration = travelled / seg["speed_mps"]
                returns = round(duration * row["returns_per_s"])
                distance += travelled
                elapsed += duration
                if seg["blackout"]:
                    blackout += duration
                pending += returns
                total += returns
                peak = max(peak, units())
                if units() > p["storage_capacity"]:
                    reason = "kombi.error.storage_capacity_exceeded"
                    break
                if elapsed > p["autonomy_s"] + 1e-9:
                    reason = "kombi.error.autonomy_exhausted"
                    break
                if i in row["unload_after_indices"]:
                    elapsed += row["unload_stop_s"]
                    if elapsed > p["autonomy_s"] + 1e-9:
                        reason = "kombi.error.autonomy_exhausted"
                        break
                    pending = 0
                    unloads.append(seg["id"])
            actual = dict(success=reason=="kombi.corridor.completed",reason=reason,distance_m=round(distance,9),
                elapsed_s=round(elapsed,9),remaining_autonomy_s=round(max(0,p["autonomy_s"]-elapsed),9),
                total_returns=total,peak_storage=peak,pending_storage=units(),blackout_s=round(blackout,9),
                autonomy_ok=elapsed <= p["autonomy_s"] + 1e-9,storage_ok=peak <= p["storage_capacity"],unload_after_ids=unloads)
            self.assertEqual(actual,row["expected"],row["id"])
        self.assertIn("HIST-06 is unchanged", (ROOT/"specs/original-kombi-rig.md").read_text())
        self.assertIn("original-kombi-rig/0.1.0/cases.json", (ROOT/"specs/original-kombi-rig.md").read_text())
