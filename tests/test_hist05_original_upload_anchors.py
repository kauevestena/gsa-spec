"""The original ordinary unload locations are separate from the Bus capture lane."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-upload-anchors/0.1.0/cases.json"


class BusOriginalUploadAnchors(unittest.TestCase):
    def test_anchor_geometry_and_horizontal_boundary(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["source_revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(d["horizontal_radius_m"], 10)
        self.assertEqual(
            [(r["object_id"], r["object_class"], r["position_enu"]) for r in d["anchors"]],
            [("office_entry", "office_entry", [500232, 7400005, 101.5]),
             ("unload_point", "unload_point", [500225, 7400002, 100.1]),
             ("unload_point_north", "unload_point", [500440, 7400440, 100.5]),
             ("wifi_zone_office", "wifi_hotspot", [500232, 7400004, 102.0])],
        )
        self.assertEqual(len(d["cases"]), 11)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 11)
        for row in d["cases"]:
            with self.subTest(case=row["id"]):
                e, n, _ = row["position_enu"]
                nearby = any(
                    math.hypot(e - a["position_enu"][0], n - a["position_enu"][1]) <= 10
                    for a in d["anchors"])
                self.assertEqual(nearby, row["near_original_anchor"])
        # All anchors are southwest of both original lane rectangles.
        # The closest one at the corner remains hundreds of metres away.
        closest = min(math.hypot(500900 - a["position_enu"][0],
                                 7400900 - a["position_enu"][1])
                      for a in d["anchors"])
        self.assertAlmostEqual(closest, math.sqrt(2 * 460**2))
        self.assertGreater(closest - math.sqrt(2)*2.25, 10)


if __name__ == "__main__":
    unittest.main()
