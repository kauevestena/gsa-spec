import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class OriginalGeopediaUnlockReferenceTest(unittest.TestCase):
    def test_exact_catalog_crosswalk_and_replay(self):
        x = json.loads((ROOT / "fixtures/geopedia-original-unlocks/0.1.0/cases.json").read_text())
        source = json.loads((ROOT / "fixtures/geopedia-original-index/0.1.0/catalog.json").read_text())
        self.assertEqual(x["scope"], "original_geopedia_unlock_reference_not_port_awards")
        self.assertEqual(x["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        rows = x["entries"]
        self.assertEqual(len(rows), 30)
        self.assertEqual([row["concept"] for row in rows], [r["concept"] for r in source["entries"]])
        self.assertEqual(len({row["id"] for row in rows}), 30)
        for row in rows:
            self.assertEqual(row["id"], "geopedia_" + row["concept"])
            self.assertEqual(row["collectible"], row["concept"].startswith(("landmark_", "card_")))
        collectible = {r["id"] for r in rows if r["collectible"]}
        self.assertEqual(len(collectible), 8)
        groups = {m: {r["id"] for r in rows if r["milestone"] == m and not r["collectible"]}
                  for m in ("M1", "M2", "M3", "M4", "M5", "M6")}
        self.assertEqual([len(groups[m]) for m in groups], [2, 4, 2, 9, 4, 1])
        levels = {r["id"]: r["minimum_platform_level"] for r in rows if "minimum_platform_level" in r}
        self.assertEqual(set(levels), groups["M4"] | groups["M5"] | groups["M6"])
        for milestone, level in (("M4", 3), ("M5", 4), ("M6", 5)):
            self.assertEqual({i for i, n in levels.items() if n == level}, groups[milestone])
        unlocked = set()
        self.assertEqual([len(s["added_ids"]) for s in x["prepared_replay"]],
                         [2, 4, 0, 2, 0, 9, 0, 0, 4, 0, 1, 0, 0])
        for step in x["prepared_replay"]:
            before = unlocked.copy()
            if step["action"] == "milestone":
                unlocked |= groups[step["value"]]
            elif step["action"] == "platform":
                self.assertIn(step["value"], range(7))
                unlocked |= {i for i, level in levels.items() if level <= step["value"]}
            else:
                self.assertEqual(step["action"], "restore")
                unlocked = set(sorted(unlocked))
            self.assertEqual(sorted(unlocked - before), step["added_ids"])
            self.assertEqual(len(unlocked), step["unlocked_count"])
            self.assertFalse(unlocked & collectible)
        self.assertEqual(sorted(unlocked), x["final_unlocked_ids"])
        self.assertEqual(len(unlocked), 22)
