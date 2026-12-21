import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "fixtures/geopedia-trajectory-drift/0.1.0/catalog.json"


class TrajectoryDriftGeopediaTest(unittest.TestCase):
    def test_original_article_is_bilingual_and_pinned(self):
        data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "geopedia.trajectory_drift")
        self.assertEqual(data["scope"], "original_reference_not_mission_gate")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["source"]["locale_lines"], [1478, 1488])
        article = data["article"]
        self.assertEqual(set(article), {"title", "example", "unit_effect", "model_limit"})
        for lines in article.values():
            self.assertEqual(set(lines), {"en-US", "pt-BR"})
        body = json.dumps(article, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
        self.assertEqual(hashlib.sha256(body).hexdigest(), "d5de20d0f73a019a83cee5659aa4946cc133bc311a79196bb85fcfbbc894c3f0")
