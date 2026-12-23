"""Optional facade offer witnesses; do not reuse them for the story gate."""
import json
from pathlib import Path
import unittest

from test_proc_calcadas_offers import _order_key

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-fachadas-offers/0.1.0/offers.json"


class OriginalOptionalFacadeOffers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.offers = {r["seed"]: r for r in cls.data["offers"]}

    def test_pinned_variants_and_complete_target_sets(self):
        d = self.data
        self.assertEqual(d["schema"], "proc-fachadas-offers/0.1.0")
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["title"], {"en-US": "Commerce block building facades",
                                      "pt-BR": "Fachadas comerciais do centro"})
        self.assertEqual((d["template_id"], d["area_id"], d["client_id"], d["product"]),
                         ("PROC-FACHADAS", "commerce_street_facades", "city_hall", "images"))
        self.assertEqual(d["story_prerequisites"], [])
        self.assertEqual(list(self.offers), [0, 1, 7, 8, 49, 50])
        self.assertEqual(len(d["offers"]), len(self.offers))
        for seed, r in self.offers.items():
            with self.subTest(seed=seed):
                east = seed % 2 == 1
                variant = "facades_east" if east else "facades_west"
                first = 11 if east else 1
                n = 3 + (seed // 7) % 8
                pick = sorted(range(10), key=lambda i: (_order_key(seed, i), i))[:n]
                self.assertEqual(r, {
                    "seed": seed, "id": f"proc_fachadas_{variant}_{seed}", "variant": variant,
                    "minimum_platform_level": 0, "starter_compatible": True,
                    "storage_units": 24 if east else 20, "required_capabilities": ["camera", "gnss_basic"],
                    "route_estimate_seconds": 2400 if east else 1800,
                    "target_ids": [f"facade_{first+i:02d}" for i in sorted(pick)],
                    "base_coords": 220+25*n, "base_xp": 75+5*n, "city_hall_reputation": 1,
                })
        self.assertEqual([len(self.offers[n]["target_ids"]) for n in (49, 50)], [10, 10])

    def test_prepared_optional_city_review_is_not_story_acceptance(self):
        values = self.data["city_review"]
        self.assertEqual(values, {"area_coverage_min": .85, "required_selected_facades": "all",
                                  "valid_image_fraction_min": .80, "privacy_redacted": True,
                                  "format_valid": True, "area_scope": "accepted facade target surfaces only"})
        for row in self.data["city_examples"]:
            with self.subTest(case=row["id"]):
                needed = set(self.offers[row["seed"]]["target_ids"])
                approved = (needed <= set(row["observed_ids"])
                            and row["coverage"] >= .85 and row["valid_images"] >= .8
                            and row["privacy"] and row["format"])
                self.assertEqual(approved, row["approved"])
        optional = self.data["city_examples"][0]
        self.assertTrue(optional["approved"])
        self.assertLess(optional["coverage"], .90)
