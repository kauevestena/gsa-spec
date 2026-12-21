from decimal import Decimal
import json
from pathlib import Path
import unittest


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/mount-revision-reference/0.1.0/cases.json"
REV = "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"


class MountRevisionReferenceTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"), parse_float=Decimal)
        self.events = self.data["revisions"]

    def test_witness_keeps_original_geometry_and_stale_estimate(self):
        self.assertEqual(self.data["scope"], "prepared_reference_only")
        self.assertEqual(self.data["source"]["original_revision"], REV)
        self.assertEqual(self.data["component"], "original_body_x_m")
        self.assertEqual(self.data["sensor_id"], "cam_main")
        self.assertEqual([(e["slot_id"], e["effective_s"], e["physical_m"], e["estimated_m"], e["needs_inspection"]) for e in self.events],
                         [("slot_roof_cam_a", 10, Decimal(".25"), Decimal(".25"), False),
                          ("slot_roof_cam_b", 25, Decimal("-.35"), Decimal(".25"), True)])

    def test_historical_lookup_preserves_the_archive_and_cannot_use_a_future_mount(self):
        cases = self.data["cases"]
        self.assertEqual([(c["id"], c["sample_s"]) for c in cases],
                         [("archive_before_move", 12), ("no_future_mount", Decimal("24.999")),
                          ("move_takes_effect_at_boundary", 25), ("new_batch_retains_stale_estimate", 26)])
        for c in cases:
            with self.subTest(case=c["id"]):
                eligible = [e for e in self.events if e["slot_id"] == c["slot_id"] and e["effective_s"] <= c["sample_s"]]
                selected = max(eligible, key=lambda e: e["effective_s"], default=None)
                self.assertEqual(selected["id"] if selected else None, c["expected_revision"])
                error = abs(selected["estimated_m"] - selected["physical_m"]) if selected else None
                self.assertEqual(error, c["expected_abs_error_m"])
