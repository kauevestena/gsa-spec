import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-photo-batch/0.1.0/cases.json"


def metadata(source):
    rows = source["pending_photos"]
    return {
        "schema_version": 1,
        "batch_id": source["batch_id"],
        "contract_id": source["contract_id"],
        "start_s": min(row["timestamp_s"] for row in rows),
        "end_s": max(row["timestamp_s"] for row in rows),
        "storage_units": len(rows),
        "saturated_dropped": 0,
        "stop_reason": "None",
        "sensor_ids": list(dict.fromkeys(row["sensor_id"] for row in rows)),
        "sample_ids": [row["sample_id"] for row in rows],
        "footprint_count": 0,
        "triangulated_feature_count": 0,
        "checkpoint_count": 0,
        "calendar_receipt_s": source["calendar_receipt_s"],
    }


class OriginalPhotoBatchTest(unittest.TestCase):
    def test_metadata_cases(self):
        fixture = json.loads(FIXTURE.read_text())
        self.assertEqual(fixture["reference"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len(fixture["cases"]), 4)
        for case in fixture["cases"]:
            with self.subTest(case=case["case"]):
                self.assertEqual(metadata(case["input"]), case["expected"])

    def test_original_quality_and_order_boundary(self):
        cases = json.loads(FIXTURE.read_text())["cases"]
        self.assertFalse(cases[0]["input"]["pending_photos"][0]["quality_pass"])
        self.assertEqual(metadata(cases[0]["input"])["sample_ids"], ["f01"])
        case = cases[1]
        self.assertEqual(metadata(case["input"])["sample_ids"], ["f04", "f03", "f05"])
        self.assertEqual(metadata(case["input"])["sensor_ids"], ["cam_left", "cam_right"])
        self.assertEqual(metadata(case["input"])["start_s"], 17.5)
        self.assertEqual(metadata(case["input"])["calendar_receipt_s"], 40300)
