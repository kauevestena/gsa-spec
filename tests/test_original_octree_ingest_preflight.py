import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
F = json.loads((ROOT / "fixtures/original-octree-ingest-preflight/0.1.0/cases.json").read_text())
C = F["constants"]

def fits(n, budget, weight):
    return min(n, C["chunk_capacity"]) <= budget // weight

class OriginalRevisionAdmission(unittest.TestCase):
    def test_admission(self):
        for c in F["admission_cases"]:
            with self.subTest(case=c["id"]):
                weight = int(c["weight_bytes_decimal"])
                self.assertTrue(0 < weight <= 2**63 - 1)
                self.assertTrue(0 < c["budget_bytes"] <= C["ram_cache_max_bytes"])
                self.assertEqual(fits(c["samples"], c["budget_bytes"], weight), c["fits"])
        self.assertEqual(2 * int(F["admission_cases"][-2]["weight_bytes_decimal"]), 2**64 - 2)

    def test_revision_only_advances_on_admission(self):
        for c in F["revision_cases"]:
            revision, committed, valid = 0, [], False
            for step in c["steps"]:
                prior = (revision, committed.copy(), valid)
                accepted = fits(len(step["sample_ids"]), c["budget_bytes"], int(c["weight_bytes_decimal"]))
                self.assertEqual(accepted, step["accepted"])
                if accepted:
                    revision += 1
                    committed = step["sample_ids"].copy()
                    valid = True
                else:
                    self.assertEqual((revision, committed, valid), prior)
                self.assertEqual((revision, committed, valid),
                                 (step["revision"], step["committed_ids"], step["derived_valid"]))

if __name__ == "__main__":
    unittest.main()
