import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-fleet-service-quotes/0.1.0/cases.json"


def round_positive(value):
    frac, whole = math.modf(value)
    return int(whole) + int(frac >= .5)


def percent(amount, rate):
    return max(1, round_positive(amount * rate)) if amount > 0 and rate > 0 else 0


class OriginalFleetServiceQuoteReferenceTest(unittest.TestCase):
    def test_original_core_cases(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_core_fleet_service_quote_reference_only")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        fixed = data["fixed_fees"]; rates = data["rates"]
        self.assertEqual(fixed, {"refuel_manual_or_bicycle":10,"refuel_motorized":50,"field_base_station_setup":20,"valet_parking_guard":10,"vehicle_disguise":200})
        self.assertEqual(rates, {"maintenance_per_started_10_damage_points":.01,"insurance_premium":.02,"insurance_deductible":.10,
                                "temporary_custody_storage":.01,"security_escort":.10,"controlled_zone_authorization":.05,"optional_negotiation_per_rank":.10})
        ids = set(); kinds = set()
        for c in data["cases"]:
            kind = c["kind"]; self.assertNotIn(c["id"], ids); ids.add(c["id"]); kinds.add(kind)
            with self.subTest(case=c["id"]):
                platform = c["platform_price_coords"]; cargo = c["contract_value_coords"]
                eligible = True
                if kind == "RefuelOrCorn":
                    fee = 10 if c["platform_level"] <= 1 else 50
                elif kind == "VehicleMaintenance":
                    fee = percent(platform, .01 * math.ceil(min(100, max(0, c["damage_points"])) / 10))
                elif kind == "InsurancePolicy":
                    assets = platform + c["sensors_value_coords"]
                    eligible = assets > 0
                    fee = percent(assets, .02)
                elif kind == "InsuranceClaim":
                    eligible = c["insured_policy_active"] and c["insured_platform_matches"] and c["insured_value_coords"] > 0
                    fee = percent(c["insured_value_coords"], .10) if eligible else 0
                elif kind == "FieldBaseStationSetup":
                    fee = 20
                elif kind == "TemporaryCustodyStorage":
                    eligible = cargo >= 0
                    fee = percent(cargo, .01)
                elif kind == "ValetParkingGuard":
                    fee = 10
                elif kind == "SecurityEscort":
                    eligible = cargo > 0
                    fee = percent(cargo, .10)
                elif kind == "VehicleDisguise":
                    fee = 200
                elif kind == "ControlledZoneAuthorization":
                    eligible = cargo > 0
                    fee = percent(cargo, .05)
                else:
                    self.fail(kind)
                discount = .1*c["negotiation_rank"] if c["apply_negotiation_discount"] and kind != "InsuranceClaim" else 0
                self.assertEqual(c["expected"], {"eligible":eligible,"base_fee_coords":fee,"discount_fraction":discount,
                                                "final_fee_coords":max(0,fee-round_positive(fee*discount))})
        self.assertEqual(len(ids),29); self.assertEqual(len(kinds),10)

    def test_original_custody_boundary_and_no_payout(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["insurance_custody_reference"], {"vehicle_restored":True,"insured_sensors_restored":True,
                                                              "lost_pending_batches_restored":False,"already_protected_batch_preserved":True})
        self.assertNotIn("reward",data)
        self.assertIn("original-fleet-service-quotes/0.1.0/cases.json", (ROOT/"specs/original-fleet-quotes.md").read_text())
