"""Original optional sign inventory, not a new city implementation."""
import json
import math
from pathlib import Path
import unittest

from test_proc_calcadas_offers import _order_key

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-placas-offers/0.1.0/offers.json"


class OriginalSignsOffers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.offers = {row["seed"]: row for row in cls.fixture["offers"]}

    def test_original_offer_variants_and_reward_quotes(self):
        f = self.fixture
        self.assertEqual(f["schema"], "proc-placas-offers/0.1.0")
        self.assertEqual(f["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(f["title"], {"en-US": "Urban corridor traffic signage",
                                      "pt-BR": "Sinalização viária de corredor urbano"})
        self.assertEqual((f["template_id"], f["client_id"], f["area_id"], f["product"]),
                         ("PROC-PLACAS", "map_company", "commerce_street_signs", "feature_inventory"))
        self.assertEqual(f["story_prerequisites"], [])
        self.assertEqual(list(self.offers), [0, 1, 7, 8, 21, 22])
        self.assertEqual(len(f["offers"]), len(self.offers))
        for seed, offer in self.offers.items():
            with self.subTest(seed=seed):
                east = seed % 2 == 1
                first = 7 if east else 1
                variant = "signs_corridor_east" if east else "signs_corridor_west"
                count = 3 + (seed // 7) % 4
                ranked = sorted(range(6), key=lambda i: (_order_key(seed, i), i))[:count]
                self.assertEqual(offer, {
                    "seed": seed, "id": f"proc_placas_{variant}_{seed}", "variant": variant,
                    "minimum_platform_level": 0 if east else 2, "starter_compatible": east,
                    "route_estimate_seconds": 2700 if east else 1600, "storage_units": 24 if east else 20,
                    "required_capabilities": ["camera", "gnss_basic"],
                    "target_ids": [f"sign_{first+i:02d}" for i in sorted(ranked)],
                    "base_coords": 220 + 25*count, "base_xp": 75 + 5*count, "client_reputation": 1,
                })

    def test_original_mounted_platform_and_board_retry(self):
        def eligible(row, mounted_level, is_owned):
            return is_owned and mounted_level >= row["minimum_platform_level"]

        def board(initial_seed, mounted_level, owned):
            for seed in (initial_seed, initial_seed + 1):
                if eligible(self.offers[seed], mounted_level, owned):
                    return seed
            return None

        self.assertEqual(board(0, 0, True), 1)
        self.assertEqual(board(0, 2, True), 0)
        self.assertEqual(board(1, 0, True), 1)
        self.assertIsNone(board(0, 2, False))
        self.assertFalse(eligible(self.offers[0], 0, True))

    def test_relative_pairs_do_not_replace_selected_sign_coverage(self):
        review = self.fixture["city_review"]
        self.assertEqual(review, {
            "required_selected_signs": "all", "relative_rmse_max_m": 0.15,
            "valid_image_fraction_min": 0.8, "privacy_redacted": True, "format_valid": True,
            "relative_pair_order": "adjacent selected IDs in offer order", "measure": "3D distance",
        })
        assigned = self.offers[0]["target_ids"]
        pairs = list(zip(assigned, assigned[1:]))
        self.assertEqual(len(pairs), 2)
        surveyed = dict(zip(assigned, [(0, 0, 0), (4, 0, 0), (4, 0, 3)]))

        def relative_rmse(reconstructed):
            errors = [(math.dist(surveyed[a], surveyed[b]) - math.dist(reconstructed[a], reconstructed[b]))**2
                      for a, b in pairs if a in reconstructed and b in reconstructed]
            return math.sqrt(sum(errors) / len(errors)) if errors else None

        def qualifies(observed, rmse, usable, private, valid):
            return (set(assigned) <= set(observed) and rmse is not None
                    and rmse <= review["relative_rmse_max_m"] + 1e-12
                    and usable >= review["valid_image_fraction_min"] and private and valid)

        shifted = {name: (p[0]+1, p[1], p[2]) for name, p in surveyed.items()}
        self.assertEqual(relative_rmse(shifted), 0)
        self.assertTrue(qualifies(assigned, 0.15, .80, True, True))
        self.assertFalse(qualifies(assigned, 0.151, .80, True, True))
        self.assertFalse(qualifies(assigned, 0.0, .79, True, True))
        self.assertFalse(qualifies(assigned, 0.0, .90, False, True))
        self.assertFalse(qualifies(assigned, 0.0, .90, True, False))
        incomplete = {name: surveyed[name] for name in assigned[:2]}
        self.assertEqual(relative_rmse(incomplete), 0)
        self.assertFalse(qualifies(incomplete.keys(), 0.0, .90, True, True))
        self.assertIsNone(relative_rmse({assigned[0]: surveyed[assigned[0]]}))
