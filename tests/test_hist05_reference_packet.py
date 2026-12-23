import json
import unittest
from pathlib import Path

FIXTURE=Path(__file__).resolve().parents[1]/"fixtures/hist-05-reference-packet/0.1.0/cases.json"


def project(case):
    calendar=case["calendar_time_s"]
    second=case["second_of_day"]
    if calendar%86400!=second:
        return {"reason":"reference_calendar_mismatch"}
    if not 36000<=second<57600:
        return {"reason":"reference_calendar_closed"}
    rows=[]
    for face in case["captured"]:
        sensor="camera-360-"+face["face"]
        rows.append({"sample_id":f"{sensor}_{face['sequence']:06d}",
                     "sensor_id":sensor,"sequence":face["sequence"],
                     "timestamp_s":calendar,"estimated_pose_calendar_s":calendar,
                     "navigation_source_time_s":case["physical_navigation_time_s"],
                     "quality_pass":face["quality_pass"]})
    return rows


class ReferencePacketTest(unittest.TestCase):
    def test_reference_cases(self):
        fixture=json.loads(FIXTURE.read_text())
        self.assertEqual(len(fixture["cases"]),4)
        for case in fixture["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(project(case),case["expected"])

    def test_calendar_not_navigation(self):
        case=json.loads(FIXTURE.read_text())["cases"][0]
        rows=project(case)
        self.assertFalse(rows[0]["quality_pass"])
        self.assertEqual(rows[0]["timestamp_s"],122400)
        self.assertEqual(rows[0]["navigation_source_time_s"],12.5)
        self.assertTrue(rows[-1]["sample_id"].endswith("_1000000"))
