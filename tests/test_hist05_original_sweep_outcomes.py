"""Original Bus Corridor scheduler outcomes, separate from QC and custody."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-sweep-outcomes/0.1.0/cases.json"


class BusSweepOutcomes(unittest.TestCase):
    def test_original_scheduler_and_storage_outcomes(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["physics_ticks_per_second"], 60)
        self.assertEqual(d["panoramic_rate_hz"], 2)
        self.assertEqual(d["max_pending_per_face"], 1)
        self.assertEqual(d["storage_units_per_captured_face"], 1)
        faces = ["front", "right", "back", "left", "up", "down"]
        self.assertEqual(d["face_order"], faces)
        self.assertEqual(len(d["cases"]), 7)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 7)
        stops = {"bus_stop_" + place + "_0" + str(i) for place in ("port", "waterfront") for i in range(1, 4)}
        self.assertEqual(set(d["required_stop_ids"]), stops)
        for r in d["cases"]:
            with self.subTest(case=r["id"]):
                self.assertEqual(set(r["attempts"]), set(faces))
                captured, quality, reasons, visible = [], [], {}, set()
                drops = 0
                for face in faces:
                    a = r["attempts"][face]
                    if r["tick"] < 0 or r["tick"] % 30:
                        reasons[face] = "off_cadence"
                    elif a["sequence_exhausted"]:
                        reasons[face] = "sensor_sequence_exhausted"
                    elif a["pending_queue_count"] >= 1:
                        reasons[face] = "sensor_queue_saturated"
                        drops += 1
                    else:
                        captured.append(face)
                        if a["quality_passed"]:
                            quality.append(face)
                            visible.update(a["feature_ids"])
                actual = {
                    "captured_face_ids": captured, "quality_passed_face_ids": quality,
                    "reject_reasons": reasons, "storage_units_used": len(captured),
                    "saturated_dropped_count": drops, "visible_feature_ids": sorted(visible),
                    "required_stop_count": len(visible & stops), "shutter": bool(captured),
                }
                self.assertEqual(actual, r["expected"])


if __name__ == "__main__":
    unittest.main()
