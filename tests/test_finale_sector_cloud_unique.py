"""Original Office cloud sample identity before footprint cells and check planes."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-cloud-unique/0.1.0"


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def select_unique(observations):
    seen_ids, keys, kept = set(), set(), []
    for observation in observations:
        if observation is None:
            continue
        _, identity, when, east, north, up, return_number = observation
        if identity in seen_ids:
            continue
        seen_ids.add(identity)
        key = (round(when * 1e9), round(east * 1e5), round(north * 1e5),
               round(up * 1e5), return_number)
        if key in keys:
            continue
        keys.add(key)
        kept.append(observation)
    return kept


class FinaleCloudUnique(unittest.TestCase):
    def test_original_sample_key_and_occurrence_order(self):
        source, target = read("inputs.json"), read("expected.json")
        self.assertEqual(source["suite"], target["suite"])
        for case, want in zip(source["cases"], target["results"], strict=True):
            with self.subTest(case=case["id"]):
                before = json.dumps(case["observations"])
                kept = select_unique(case["observations"])
                result = dict(id=case["id"], raw_count=len(case["observations"]), unique_count=len(kept),
                              retained=[r[0] for r in kept])
                self.assertEqual(result, want)
                self.assertEqual(json.dumps(case["observations"]), before)
                original_by_label = {r[0]: r for r in case["observations"] if r is not None}
                self.assertEqual(kept, [original_by_label[label] for label in want["retained"]])

    def test_rounding_uses_scaled_binary_values_not_fixture_labels(self):
        self.assertEqual(0.000005 * 1e5, .5)
        self.assertEqual(0.000015 * 1e5, 1.5)
        self.assertEqual(0.0000000005 * 1e9, .5)
        self.assertEqual(0.0000000015 * 1e9, 1.5)
