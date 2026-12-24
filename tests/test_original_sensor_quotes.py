import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-sensor-quotes/0.1.0/cases.json"

def reference(case):
    lidar = case["requires_lidar_slot"] or "lidar" in case["sensor_upgrade_id"].lower()
    required = 4 if lidar else 0
    reputation = case["global_reputation"]
    if case["kind"] == "grade":
        required = max(required, case["minimum_platform_level"])
        client = case["client_id"]
        reputation = max(reputation, case["client_reputation"] if client and client.strip() else 0)
    else:
        assert case["kind"] == "basic"
        assert case["target_grade"] is None
    discount = min(max(0, reputation) / 1000, .15)
    fraction, whole = math.modf(case["base_price_coords"] * discount)
    price = max(0, case["base_price_coords"] - int(whole) - int(fraction >= .5))
    eligible = case["platform_level"] >= required
    reason = None if eligible else (
        "shop.error.lidar_requires_level_4" if lidar else "shop.error.platform_level_insufficient")
    return {
        "eligible": eligible, "required_platform_level": required,
        "current_platform_level": case["platform_level"], "base_price_coords": case["base_price_coords"],
        "discount_fraction": discount, "final_price_coords": price,
        "rejection_reason_key": reason, "target_grade": case["target_grade"],
    }

class OriginalSensorQuoteReferenceTest(unittest.TestCase):
    def test_original_sensor_and_grade_quote_cases(self):
        data = json.loads(FIXTURE.read_text())
        self.assertEqual(data["scope"], "original_core_sensor_quote_reference_before_debit")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["catalog_constants"], {
            "navigation_gnss_upgrade_price_coords": 180,
            "lidar_basic_upgrade_price_coords": 5000,
            "lidar_required_level": 4, "discount_cap": .15,
        })
        ids = set()
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                self.assertNotIn(case["id"], ids)
                ids.add(case["id"])
                self.assertEqual(reference(case), case["expected"])
        self.assertEqual(len(ids), 22)
        self.assertNotIn("reward", data)
        self.assertIn("original-sensor-quotes/0.1.0/cases.json", (ROOT / "specs/original-fleet-quotes.md").read_text())
