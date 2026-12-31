"""Original Commerce tutorial geometry; no port gameplay or mission gates."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-commerce-block/0.1.0"

class CommerceBlockTests(unittest.TestCase):
    def setUp(self):
        raw = (FIXTURE / "manifest.json").read_bytes()
        self.manifest = json.loads(raw)
        self.witness = json.loads((FIXTURE / "witness.json").read_text())
        self.assertEqual(hashlib.sha256(raw).hexdigest(), self.witness["source_sha256"])
        self.objects = {row["id"]: row for row in self.manifest["objects"]}

    def test_source_identity_and_bounds(self):
        self.assertEqual(self.witness["source_revision"], "babe171a62490d7e338d924fbfa574ca68148340")
        self.assertEqual(self.manifest["scene_id"], "old_center_tutorial_block")
        self.assertEqual(self.manifest["datum_id"], "SAO_DATUM_LOCAL_V1")
        self.assertEqual(self.manifest["origin_enu"], [500000, 7400000, 100])
        self.assertEqual(self.manifest["bounds_enu"]["min"], [500000, 7400000, 99.5])
        self.assertEqual(self.manifest["bounds_enu"]["max"], [500240, 7400060, 115])
        self.assertEqual(len(self.objects), 48)
        self.assertEqual(len(self.manifest["objects"]), 48)
        self.assertEqual(len(self.manifest["cells"]), 3)

    def test_facade_centres_widths_and_real_span(self):
        panels = [self.objects[f"facade_{i:02d}"] for i in range(1, 21)]
        for i, panel in enumerate(panels):
            self.assertEqual(panel["position_enu"], [500020+10*i, 7400005, 101])
            self.assertEqual(panel["size_enu"], [8, .2, 2])
            self.assertTrue(panel["collision"])
            self.assertEqual(panel["surface_ids"], ["commerce_facade_planes"])
            self.assertIn("privacy_review", panel["tags"])
            self.assertEqual(panel["region_id"], "old_center")
            shell = self.objects[f"building_shell_{i+1:02d}"]
            self.assertEqual(shell["position_enu"], [500020+10*i, 7400010.4, 104])
            self.assertEqual(shell["size_enu"], [8, 10, 8])
            self.assertTrue(shell["collision"])
        expected = self.witness["facade_sequence"]
        self.assertEqual(panels[-1]["position_enu"][0] - panels[0]["position_enu"][0], expected["center_span_m"])
        self.assertEqual(panels[-1]["position_enu"][0] + 4 - (panels[0]["position_enu"][0] - 4), expected["outer_span_m"])
        self.assertEqual(sum(p["size_enu"][0] for p in panels), expected["total_panel_width_m"])
        self.assertEqual(expected["center_spacing_m"]-expected["width_m"], expected["gap_m"])
        self.assertEqual(expected["count"], 20)

    def test_ground_and_remaining_source_objects(self):
        ground = self.objects["tutorial_ground"]
        self.assertEqual(ground["position_enu"], [500120, 7400030, 99.75])
        self.assertEqual(ground["size_enu"], [240, 60, .5])
        self.assertEqual(ground["position_enu"][2]+ground["size_enu"][2]/2, self.witness["ground_top_u_m"])
        self.assertEqual(self.objects["office_entry"]["position_enu"], [500232, 7400005, 101.5])
        self.assertEqual(self.objects["unload_point"]["position_enu"], [500225, 7400002, 100.1])
        self.assertEqual(self.objects["control_old_center_01"]["position_enu"], [500010, 7400002, 100.05])
        self.assertEqual(self.objects["control_old_center_02"]["position_enu"], [500230, 7400025, 100.05])
        self.assertTrue(self.objects["glass_sample"]["collision"])
        self.assertFalse(self.objects["water_sample"]["collision"])
        self.assertTrue(self.objects["walk_obstacle"]["collision"])
