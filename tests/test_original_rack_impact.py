import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "fixtures/original-rack-impact/0.1.0/cases.json").read_text())
RULES = DATA["rules"]


class OriginalRackImpactTest(unittest.TestCase):
    def test_source_scope_and_constants(self):
        self.assertEqual(DATA["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(DATA["source"]["blobs"], {
            "CarSuspensionMobility.cs": "ebba3123cccd25a338d3305e930a848bdc7fd891",
            "CityTraffic.cs": "6662a675268f66f266519bdddbab09ab713b8309",
        })
        self.assertEqual(DATA["scope"], "original_automotive_impact_prepared_reference_not_native_damage_gate")
        self.assertEqual(RULES, dict(closing_min_mps=.75, closing_delta_factor=.65, contact_grace_s=.45,
                                     base_threshold_mps=3, rank_increment=.1, rank_max=3,
                                     below_damage_factor=1.5, above_damage_factor=12.5,
                                     destroyed_damage=100, first_yaw_rad=.01))

    def test_impact(self):
        self.assertEqual(len(DATA["impact_cases"]), 14)
        for row in DATA["impact_cases"]:
            c = dict(zip(DATA["impact_fields"], row, strict=True))
            with self.subTest(case=c["id"]):
                dv, speed = c["delta_v_mps"], c["speed_before_mps"]
                rank = max(0, min(RULES["rank_max"], c["rank"]))
                threshold = RULES["base_threshold_mps"] * (1 + RULES["rank_increment"] * rank)
                trigger = dv >= threshold
                damage = round((dv - threshold + 1) * RULES["above_damage_factor"] if trigger
                               else dv * RULES["below_damage_factor"], 2)
                after = max(0, min(RULES["destroyed_damage"], c["damage_before"] + damage))
                speed_after = max(0, speed - dv) if speed >= 0 else min(0, speed + dv)
                self.assertAlmostEqual(threshold, c["threshold_mps"], places=12)
                self.assertEqual(trigger, c["misalignment"])
                self.assertAlmostEqual(damage, c["damage_applied"], places=12)
                self.assertAlmostEqual(after, c["damage_after"], places=12)
                self.assertAlmostEqual(speed_after, c["speed_after_mps"], places=12)
                self.assertEqual(after >= RULES["destroyed_damage"], c["destroyed"])

    def test_contact_guard_and_preserved_yaw(self):
        self.assertEqual(len(DATA["contact_cases"]), 10)
        for row in DATA["contact_cases"]:
            c = dict(zip(DATA["contact_fields"], row, strict=True))
            with self.subTest(case=c["id"]):
                eligible = (not c["already_touching"] and not c["agent_id"].startswith(("ped_", "npc_"))
                            and c["mode_is_automotive"] and c["car_present"] and c["closing_mps"] >= RULES["closing_min_mps"])
                dv = c["closing_mps"] * RULES["closing_delta_factor"] if eligible else None
                misaligned, yaw = c["prior_misaligned"], c["prior_yaw"]
                if eligible and dv >= RULES["base_threshold_mps"]:
                    misaligned = True
                    if yaw == 0:
                        yaw = RULES["first_yaw_rad"]
                if dv is None:
                    self.assertIsNone(c["expected_delta_v_mps"])
                else:
                    self.assertAlmostEqual(dv, c["expected_delta_v_mps"], places=12)
                self.assertEqual(misaligned, c["expected_misaligned"])
                self.assertEqual(yaw, c["expected_yaw"])
