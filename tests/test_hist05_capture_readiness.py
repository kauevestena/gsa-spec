"""Original bus panoramic preflight: preserve all six units and guard order."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-capture-readiness/0.1.0/cases.json"


class BusReadiness(unittest.TestCase):
    def test_original_storage_and_gate_order(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["storage_cost_per_face"], 1)
        self.assertEqual(d["panoramic_face_ids"], ["front", "right", "back", "left", "up", "down"])
        cap = {"car": 1600, "kombi": 4000, "pickup": 8000, "van": 16000}
        self.assertEqual(d["platform_storage_capacity_units"], cap)
        rows = d["cases"]
        self.assertEqual(len(rows), 15)
        self.assertEqual(len({r["id"] for r in rows}), 15)
        for r in rows:
            with self.subTest(case=r["id"]):
                e,n,_ = r["position_enu"]
                contained = ((500900-2.25 <= e <= 500900+2.25 and
                              7400900-2.25 <= n <= 7401130+2.25) or
                             (500900-2.25 <= e <= 501130+2.25 and
                              7400900-2.25 <= n <= 7400900+2.25))
                if r["platform"] not in cap:
                    actual = "requires_platform"
                elif not 36000 <= r["second_of_day"] < 57600:
                    actual = "survey_window_closed"
                elif not contained:
                    actual = "use_bus_lane"
                elif not r["observed_navigation"]:
                    actual = "wait_navigation"
                elif r["gimbalina_fled"]:
                    actual = "gimbalina_fled"
                elif r["remaining_autonomy_s"] <= 0:
                    actual = "autonomy_exhausted"
                elif r["used_storage_units"] + 6 > cap[r["platform"]]:
                    actual = "virtual_storage_full"
                else:
                    actual = "ready"
                self.assertEqual(actual, r["expected"])


if __name__ == "__main__":
    unittest.main()
