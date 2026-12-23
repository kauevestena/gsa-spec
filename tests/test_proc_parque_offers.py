"""Pinned original optional photo offers and playable board review witnesses."""
import json
from pathlib import Path
import unittest

from test_proc_calcadas_offers import _order_key


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-parque-offers/0.1.0/offers.json"


class OptionalParkOffers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_original_scope(self):
        data = self.data
        self.assertEqual(data["template_id"], "PROC-PARQUE")
        self.assertEqual(data["client_id"], "insurance_co")
        self.assertEqual(data["title"], {
            "en-US": "Central park calm photo survey",
            "pt-BR": "Levantamento tranquilo no parque central",
        })
        self.assertEqual((data["region_id"], data["area_id"], data["coverage_surface_id"]),
                         ("old_center", "central_park_calm", "central_park_planes"))
        self.assertEqual(data["product"], "images")
        self.assertTrue(data["calm_by_default"])
        self.assertEqual(data["story_prerequisites"], [])
        self.assertEqual(data["required_capabilities"], ["camera", "gnss_basic"])
        self.assertEqual((data["city_board_due_seconds"], data["city_board_expiry_seconds"]),
                         (28800, 43200))

    def test_original_route_and_seed_examples(self):
        self.assertEqual([row["seed"] for row in self.data["offers"]], [0, 1, 7, 8])
        for row in self.data["offers"]:
            with self.subTest(seed=row["seed"]):
                seed = row["seed"]
                perimeter = seed % 2 == 1
                variant = "park_calm_perimeter" if perimeter else "park_calm_inner"
                first = 5 if perimeter else 1
                count = 3 + (seed // 7) % 2
                choice = sorted(range(4), key=lambda i: (_order_key(seed, i), i))[:count]
                self.assertEqual(row, {
                    "seed": seed, "id": f"proc_parque_{variant}_{seed}", "variant": variant,
                    "minimum_platform_level": 0, "storage_units": 12 if perimeter else 10,
                    "target_ids": [f"park_bench_{first+i:02d}" for i in sorted(choice)],
                    "base_coords": 220 + 25 * count, "base_xp": 75 + 5 * count,
                    "client_reputation": 1,
                })

    def test_area_does_not_replace_selected_benches(self):
        targets = set(next(r["target_ids"] for r in self.data["offers"]
                           if r["seed"] == self.data["review_offer_seed"]))
        for row in self.data["city_review"]:
            with self.subTest(case=row["case"]):
                accepted = (targets <= set(row["covered_ids"]) and 0.85 <= row["area_fraction"] <= 1
                            and 0.8 <= row["valid_fraction"] <= 1 and row["redacted"]
                            and row["valid_format"])
                self.assertEqual(accepted, row["approved"])
