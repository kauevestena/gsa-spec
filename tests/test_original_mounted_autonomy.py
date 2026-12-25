"""Original locomotion resource decrement from prepared internal step displacement."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-mounted-autonomy/0.1.0/cases.json"


class MountedAutonomy(unittest.TestCase):
    def test_original_step_autonomy(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["source_revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(d["movement_threshold_m"], 1e-9)
        self.assertEqual(d["zero_threshold_s"], 1e-9)
        self.assertEqual(d["profiles"], {
            "car": {"autonomy_s": 3600, "capacity_units": 1600},
            "kombi": {"autonomy_s": 3600, "capacity_units": 4000},
            "pickup": {"autonomy_s": 4200, "capacity_units": 8000},
            "van": {"autonomy_s": 5400, "capacity_units": 16000},
        })
        self.assertEqual(len(d["cases"]), 15)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 15)
        for row in d["cases"]:
            with self.subTest(case=row["id"]):
                remaining = row["autonomy_before_s"]
                east, north, _ = row["step_delta_enu_m"]
                if row["mode"] != "on_foot" and math.sqrt(east * east + north * north) > d["movement_threshold_m"]:
                    remaining = max(0., remaining - row["physical_step_s"])
                    if remaining < d["zero_threshold_s"]:
                        remaining = 0.
                self.assertAlmostEqual(remaining, row["autonomy_after_s"], places=12)


if __name__ == "__main__":
    unittest.main()
