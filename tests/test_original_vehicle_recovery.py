import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "fixtures/original-vehicle-recovery/0.1.0/cases.json").read_text())


class OriginalVehicleRecoveryTest(unittest.TestCase):
    def test_reference_scope_and_reset(self):
        self.assertEqual(DATA["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(DATA["scope"], "original_vehicle_accident_coordinator_prepared_reference_not_native_death_gate")
        self.assertEqual(DATA["default_reset"], dict(summary_key="mobility.recovery.safe_office_reposition",
            safe_position_enu_m=[500020, 7400010, 100], heading_rad=0, forward_speed_mps=0,
            velocity_enu_mps=[0, 0, 0], damage_points=0, destroyed=False,
            locomotion_autonomy="mounted_profile_physical_autonomy", used_virtual_storage=0,
            gimbalina_fled=False))
        for c in DATA["mode_cases"]:
            self.assertNotEqual(c["mounted"], "OnFoot")
            self.assertEqual(c["mounted"], c["expected"])

    def test_manifest_loss(self):
        self.assertEqual(len(DATA["custody_cases"]), 5)
        for c in DATA["custody_cases"]:
            with self.subTest(case=c["id"]):
                newly_lost = [i for i, stage in c["entries"] if stage in ("Buffered", "Offloading")
                              and i not in c["manifest"]]
                self.assertEqual(newly_lost, c["expected_lost"])
                self.assertEqual(sorted(c["manifest"]), c["expected_protected"])
                self.assertTrue(set(newly_lost).isdisjoint(c["manifest"]))
                # No previous Lost entry may be counted again.
                self.assertTrue(all(stage != "Lost" for i, stage in c["entries"] if i in newly_lost))

    def test_incident_order_and_expiry(self):
        self.assertEqual(len(DATA["contract_cases"]), 6)
        self.assertEqual(DATA["active_states"], ["Aceito","Coletando","ProntoProcessar","Processando","EmCQ","Retrabalho","ProntoEntregar"])
        for c in DATA["contract_cases"]:
            with self.subTest(case=c["id"]):
                state=c["state"]
                pending=[i for i, stage in DATA["contract_inputs"] if stage=="PendingField"]
                discarded,events=[],[]
                if state is None:
                    status=None
                elif state=="Expirado":
                    status="RejectedExpired"
                elif state not in DATA["active_states"]:
                    status="RejectedInvalidState"
                elif c["time"]>c["expiry"]:
                    status,state="Executed","Expirado"
                    discarded,events=pending,["ContractExpired"]
                else:
                    status="Executed"
                    discarded,events=pending,["PendingBatchDiscarded"]*len(pending)
                self.assertEqual((status,state,discarded,events),(c["status"],c["after"],c["discarded"],c["events"]))
