import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class DispatchPayphoneArchiveTest(unittest.TestCase):
    def test_archived_locales_preserve_the_original_lines(self):
        data = json.loads((ROOT / "fixtures/dispatch-payphone/0.1.0/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "dispatch_payphone")
        self.assertEqual(data["scope"], "original_procedural_dispatch_reference_only")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["district_ids"], ["old_center", "port", "waterfront", "serra"])
        localized = data["localized"]
        self.assertEqual(set(localized), {"en-US", "pt-BR"})
        for row in localized.values():
            self.assertEqual(set(row), {"speaker", "prompt", "unavailable", "beacon"})
        canonical = json.dumps(localized, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
        self.assertEqual(hashlib.sha256(canonical).hexdigest(), "6ff4d61366cd6da2450771e411a312fff6bc84caf49b8b2df5f39b46252dba48")
