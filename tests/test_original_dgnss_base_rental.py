import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-dgnss-base-rental/0.1.0/cases.json"

class OriginalDgnssBaseRentalReferenceTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text())
        self.assertEqual(self.data["scope"], "original_core_dgnss_rental_and_base_log_reference")
        self.assertEqual(self.data["source"]["revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")

    def test_rental_quote_before_fresh_debit(self):
        self.assertEqual(self.data["constants"], {
            "base_price_coords": 20, "calm_subsidy_balance_strictly_below_coords": 50,
            "required_base_minimum_openness": .8,
        })
        self.assertEqual(self.data["rental_scope"], "fresh_transaction_only_no_actual_ledger_write")
        ids = set()
        for case in self.data["rental_cases"]:
            with self.subTest(case=case["id"]):
                self.assertNotIn(case["id"], ids); ids.add(case["id"])
                balance = case["balance_coords"]
                fee = 0 if case["apply_calm_subsidy"] and case["calm"] and balance < 50 else 20
                reason = None
                if case["minimum_openness"] < .8:
                    reason = "gnss.dgnss.base_unavailable"
                elif fee > balance:
                    reason = "ledger.error.insufficient_funds"
                success = reason is None
                self.assertEqual(case["expected"], {
                    "effective_fee_coords": fee, "succeeded": success, "reason_key": reason,
                    "balance_after_reference": balance - fee if success else balance,
                    "base_spec_returned": success,
                })
        self.assertEqual(len(ids), 11)

    def test_recording_independent_of_quote(self):
        mark = self.data["prepared_mark"]
        self.assertEqual((mark["window_start_s"], mark["window_end_s"]), (0, 600))
        ids = set()
        for case in self.data["sample_cases"]:
            with self.subTest(case=case["id"]):
                self.assertNotIn(case["id"], ids); ids.add(case["id"])
                recorded = (
                    mark["window_start_s"] <= case["timestamp_s"] <= mark["window_end_s"]
                    and case["base_openness"] >= max(.8, case["mark_minimum_openness"])
                    and case["observation_available"] and case["measured_position_present"]
                )
                self.assertEqual(recorded, case["expected_recorded"])
        self.assertEqual(len(ids), 11)
        c = self.data["correction_example"]
        for k, m, delta in zip(c["known_position_enu"], c["measured_position_enu"], c["expected_correction_enu"]):
            self.assertAlmostEqual(k - m, delta, places=8)
        self.assertNotIn("reward", self.data)
        self.assertIn("original-dgnss-base-rental/0.1.0/cases.json", (ROOT / "specs/original-dgnss-base-rental.md").read_text())
