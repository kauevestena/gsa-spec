"""Pinned examples of the original optional sidewalk commission, not approval."""
from itertools import combinations
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/proc-calcadas-offers/0.1.0/offers.json"
MASK = (1 << 64) - 1


def _order_key(seed, index):
    # Original HashStep uses unsigned 64-bit wraparound.
    key = seed ^ ((index * 0x9E3779B97F4A7C15 + 0x517CC1B727220A95) & MASK)
    key = ((key ^ (key >> 30)) * 0xBF58476D1CE4E5B9) & MASK
    key = ((key ^ (key >> 27)) * 0x94D049BB133111EB) & MASK
    return key ^ (key >> 31)


def original_offer(seed):
    bicycle_route = seed % 2 == 0
    route = "sidewalks_loop_a" if bicycle_route else "sidewalks_loop_b"
    start = 1 if bicycle_route else 5
    candidates = [f"sidewalk_seg_{i:02d}" for i in range(start, start + 4)]
    count = 3 + (seed // 7) % 2
    order = sorted(range(4), key=lambda i: (_order_key(seed, i), candidates[i]))
    return {
        "seed": seed, "variant": route, "minimum_platform_level": int(bicycle_route),
        "id": f"proc_calcadas_{route}_{seed}",
        "target_ids": sorted(candidates[i] for i in order[:count]),
        "base_coords": 220 + 25 * count, "base_xp": 75 + 5 * count,
        "university_reputation": 1,
    }


class ProceduralSidewalkOffers(unittest.TestCase):
    def test_reference_offers(self):
        fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        examples = fixture["offers"]
        self.assertEqual(len({offer["id"] for offer in examples}), 4)
        self.assertEqual({len(offer["target_ids"]) for offer in examples}, {3, 4})
        self.assertEqual([original_offer(offer["seed"]) for offer in examples], examples)

    def test_board_filters_and_retries(self):
        fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        for check in fixture["board_checks"]:
            with self.subTest(check=check):
                start = check["start_seed"]
                picked = next((seed for seed in (start, start + 1)
                               if check["owned_mounted_platform"]
                               and check["mounted_level"] >= original_offer(seed)["minimum_platform_level"]), None)
                self.assertEqual(picked, check["offer_seed"])

    def test_each_original_target_subset_is_represented(self):
        baseline = json.loads(FIXTURE.read_text(encoding="utf-8"))
        new = json.loads((FIXTURE.parents[1] / "0.2.0/offers.json").read_text(encoding="utf-8"))
        self.assertEqual(new["source_revision"], baseline["source_revision"])
        self.assertEqual(new["board_checks"], baseline["board_checks"])
        offers = new["offers"]
        self.assertEqual(len(offers), 10)
        self.assertEqual(len({offer["id"] for offer in offers}), 10)
        self.assertEqual([original_offer(offer["seed"]) for offer in offers], offers)
        for old in baseline["offers"]:
            self.assertIn(old, offers)
        for variant, first in (("sidewalks_loop_a", 1), ("sidewalks_loop_b", 5)):
            pool = [f"sidewalk_seg_{i:02d}" for i in range(first, first + 4)]
            targets = [tuple(offer["target_ids"]) for offer in offers if offer["variant"] == variant]
            self.assertCountEqual(targets, [*combinations(pool, 3), tuple(pool)])
