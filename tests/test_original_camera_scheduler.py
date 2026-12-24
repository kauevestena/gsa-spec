import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-camera-scheduler/0.1.0/cases.json"


class OriginalCameraSchedulerTest(unittest.TestCase):
    def test_source_and_original_initial_profile(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "d45fcb03296c020d48495c1cc5d0efc5521e7e72")
        self.assertEqual(d["source"]["profile_blob"], "f784bedfdaca081644c11ba1ccf0de1f366a9b63")
        self.assertEqual(d["source"]["tests_blob"], "250d6e3f90e8a129593762bf9a21da707070a1ac")
        p = d["profile"]
        self.assertEqual(p["id"], "camera-initial")
        self.assertEqual((p["physics_ticks_per_second"], p["rate_hz"], p["max_backlog_seconds"]), (60, 2, .5))
        self.assertEqual(p["tick_interval"], max(1, round(p["physics_ticks_per_second"] / p["rate_hz"])))
        self.assertEqual(p["max_pending_samples"], max(1, math.floor(p["max_backlog_seconds"] * p["rate_hz"])))

    def test_original_backlog_and_sequence(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        interval, capacity = d["profile"]["tick_interval"], d["profile"]["max_pending_samples"]
        self.assertEqual(len(d["sequences"]), 2)
        count = 0
        for trace in d["sequences"]:
            pending = captured = dropped = 0
            sequence = trace["initial_sequence"]
            for i, row in enumerate(trace["steps"]):
                with self.subTest(trace=trace["id"], step=i):
                    accepted = reason = drained = capture_sequence = None
                    if row["operation"] == "drain":
                        self.assertGreaterEqual(row["max_to_drain"], 0)
                        drained = min(pending, row["max_to_drain"])
                        pending -= drained
                    elif row["operation"] == "capture":
                        tick = row["tick"]
                        self.assertIs(type(tick), int)
                        accepted = tick >= 0 and tick % interval == 0
                        if accepted and pending >= capacity:
                            accepted = False
                            reason = "sensor_queue_saturated"
                            dropped += 1
                        if accepted:
                            capture_sequence = sequence
                            sequence += 1
                            pending += 1
                            captured += 1
                            if row["auto_drain"]:
                                pending = max(0, pending - 1)
                    else:
                        self.fail("unknown prepared operation")
                    self.assertEqual(row["expected"], {
                        "accepted": accepted, "stop_reason": reason, "drained": drained,
                        "capture_sequence": capture_sequence, "pending": pending,
                        "total_captured": captured, "saturated_dropped": dropped,
                        "next_sequence": sequence,
                    })
                    self.assertGreaterEqual(pending, 0)
                    self.assertLessEqual(pending, capacity)
                    count += 1
            final = (captured, dropped, sequence, pending)
            self.assertEqual(final, (2, 1, 2, 0) if trace["id"] == "original_backlog_test_and_off_cadence" else (4, 0, 4, 0))
        self.assertEqual(count, 14)
