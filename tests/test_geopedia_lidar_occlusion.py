import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "fixtures/geopedia-lidar-occlusion/0.1.0/catalog.json"


class LidarOcclusionGeopediaTest(unittest.TestCase):
    def test_original_article_is_bilingual_and_pinned(self):
        data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.lidar_occlusion")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [1418, 1428])
        article = data["article"]
        self.assertEqual(set(article), {"title", "example", "unit_effect", "model_limit"})
        for lines in article.values():
            self.assertEqual(set(lines), {"en-US", "pt-BR"})
        body = json.dumps(article, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
        self.assertEqual(hashlib.sha256(body).hexdigest(), "2a1c2cd0e349cf925f7ccc22bc1e4d6ee90386694d4cbacf95fc2503b7544a48")
