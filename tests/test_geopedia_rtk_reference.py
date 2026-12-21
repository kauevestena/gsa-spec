import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class GeopediaRtkReferenceTest(unittest.TestCase):
    def test_archive_keeps_original_and_shared_rules_separate(self):
        path = ROOT / "fixtures/geopedia-base-rtk-ppk/0.1.0/catalog.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.base_rtk_ppk")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        article = json.dumps(data["article"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(article.encode()).hexdigest(), "bde6d06a3abf4ce2260d574322b09ec2919d8ca2cb0a404c1ce6d63e2ddbc91a")
        shared = data["shared_rule"]
        self.assertEqual(shared["science_revision"], "b2414d1f3f7111df08e5c6609bef383141101767")
        self.assertEqual(set(shared["notes"]), {"en-US", "pt-BR"})
        self.assertEqual(shared["first_eligible_elapsed_ticks"], 0)
        self.assertEqual(shared["fix_dwell_ticks"], 600)
        cases = json.loads((ROOT / "fixtures/expected.json").read_text(encoding="utf-8"))["cases"]
        self.assertEqual(cases["rtk-boundaries"]["tick-603"]["solution"], "rtk_float")
        self.assertEqual(cases["rtk-boundaries"]["tick-604"]["solution"], "rtk_fix")
