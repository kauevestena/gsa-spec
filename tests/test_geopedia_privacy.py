import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "fixtures/geopedia-privacy/0.1.0/catalog.json").read_text(encoding="utf-8"))


class OriginalPrivacyReferenceTest(unittest.TestCase):
    def test_original_archive_is_bilingual_and_read_only(self):
        self.assertEqual(CATALOG["id"], "geopedia.privacy")
        self.assertEqual(CATALOG["scope"], "original_reference_not_mission_gate")
        self.assertEqual(CATALOG["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(set(CATALOG["article"]), {"title", "example", "unit_effect", "model_limit"})
        for values in CATALOG["article"].values():
            self.assertEqual(set(values), {"en-US", "pt-BR"})
            self.assertTrue(all(text.strip() for text in values.values()))

    def test_paint_already_authorized_synthetic_positions_in_a_copy_only(self):
        e = CATALOG["teaching_example"]
        self.assertEqual(e["scope"], "synthetic_authorized_derivative_only")
        w, h = e["width_px"], e["height_px"]
        raw = bytearray(e["source_rgb"] * (w * h))
        original = bytes(raw)
        original_digest = hashlib.sha256(original).digest()
        derived = raw.copy()
        for x, y in e["authorized_zero_based_pixels"]:
            self.assertTrue(0 <= x < w and 0 <= y < h)
            k = 3 * (y * w + x)
            derived[k:k + 3] = bytes(e["derived_fill_rgb"])
        changed = [i for i in range(w * h) if derived[3 * i:3 * i + 3] != raw[3 * i:3 * i + 3]]
        self.assertEqual(changed, e["expected_changed_indices"])
        self.assertEqual(e["derived_fill_rgb"], [32, 32, 32])
        self.assertEqual(raw, original)
        self.assertEqual(hashlib.sha256(raw).digest(), original_digest)
        self.assertEqual(e["raw_source_changes"], 0)
