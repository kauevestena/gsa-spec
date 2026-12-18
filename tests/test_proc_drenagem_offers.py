"""Pinned optional drainage scopes and the original playable city review."""
import json
from pathlib import Path
import unittest

from test_proc_calcadas_offers import _order_key


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-drenagem-offers/0.1.0/offers.json"


class OptionalDrainageOffers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_original_routes(self):
        self.assertEqual([row["seed"] for row in self.data["offers"]], [7, 8])
        for row in self.data["offers"]:
            seed = row["seed"]
            east = seed % 2 == 1
            first = 7 if east else 1
            variant = "drainage_east" if east else "drainage_west"
            n = 3 + (seed // 7) % 4
            pick = sorted(range(6), key=lambda i: (_order_key(seed, i), i))[:n]
            targets = [f"manhole_{first+i:02d}" for i in sorted(pick)]
            self.assertEqual(row, {
                "seed": seed, "id": f"proc_drenagem_{variant}_{seed}", "variant": variant,
                "minimum_platform_level": 0, "storage_units": 16 if east else 14,
                "target_ids": targets, "base_coords": 220 + 25*n, "base_xp": 75 + 5*n,
                "city_hall_reputation": 1,
            })

    def test_city_review_boundaries(self):
        east_targets = set(self.data["offers"][0]["target_ids"])
        for row in self.data["city_review"]:
            with self.subTest(case=row["case"]):
                rmse = row["rmse_m"]
                eligible = (east_targets <= set(row["covered_ids"])
                            and rmse is not None and 0 <= rmse <= 2
                            and 0.8 <= row["valid_fraction"] <= 1
                            and row["redacted"] and row["valid_format"])
                self.assertEqual(eligible, row["approved"])
