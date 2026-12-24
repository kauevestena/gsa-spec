import json
import math
from pathlib import Path
import unittest

CASES = Path(__file__).resolve().parents[1] / "fixtures/original-entry-platform-camera-rigs/0.1.0/cases.json"


class EntryPlatformRigReference(unittest.TestCase):
    def test_pinned_configuration(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_core_agenda_reference_not_live_equipment_or_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["blobs"]["src/Gsa.Core/Sensors/Camera/PlatformCameraRigs.cs"], "5adeca2ae4297e1dd49d76e14800991588aef541")
        c = d["common"]
        self.assertEqual(c, dict(rate_hz=2, image_px=[1280,720],
                                 horizontal_fov_deg=90, day_exposure_s=1/500,
                                 night_exposure_s=1/60, readout_s=.01,
                                 storage_units_per_sample=1))
        front = ("cam_front", "camera-initial", 100, [0,0,0], [1,0,0])
        expected = {
            "on_foot": (200, [front]),
            "handcart": (200, [front]),
            "bicycle": (400, [("cam_helmet","camera-bicycle-helmet",90,[.05,0,1.55],[1,0,0])]),
            "scooter": (800, [("cam_scooter_front","camera-scooter-front",100,[.65,0,1.1],[1,0,0]),
                              ("cam_scooter_rear","camera-scooter-rear",100,[-.65,0,1.1],[-1,0,0])]),
        }
        self.assertEqual({row["mode"] for row in d["cases"]}, set(expected))
        self.assertEqual(len(d["cases"]), 4)
        for row in d["cases"]:
            with self.subTest(mode=row["mode"]):
                capacity, wanted = expected[row["mode"]]
                self.assertEqual(row["storage_capacity_units"], capacity)
                actual = [(s["sensor_id"],s["profile_id"],s["range_m"],s["lever_arm_body_m"],s["forward_body"]) for s in row["sensors"]]
                self.assertEqual(actual, wanted)
                for s in row["sensors"]:
                    self.assertEqual(sum(v*v for v in s["forward_body"]), 1)
        # A rear mount is opposite the forward-facing camera, not a second forward view.
        self.assertEqual(sum(a*b for a,b in zip(expected["scooter"][1][0][-1],expected["scooter"][1][1][-1])), -1)

    def test_prepared_capture_counts(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        for row in d["cases"]:
            rate = d["common"]["rate_hz"]
            self.assertEqual(row["prepared_poll_times_s"], [i/rate for i in range(4)])
            seen = set()
            counts = {}
            for t in row["prepared_poll_times_s"]:
                for sensor in row["sensors"]:
                    identity = (sensor["sensor_id"], t)
                    self.assertNotIn(identity, seen)
                    seen.add(identity)
                    counts[sensor["sensor_id"]] = counts.get(sensor["sensor_id"],0) + 1
            self.assertEqual(counts, row["expected_sample_count_by_sensor"])
            self.assertEqual(len(seen), row["expected_samples"])
            units = len(seen)*d["common"]["storage_units_per_sample"]
            self.assertEqual(units, row["expected_storage_units"])
            self.assertLessEqual(units, row["storage_capacity_units"])
        self.assertEqual(sum(row["expected_samples"] for row in d["cases"]), 20)
