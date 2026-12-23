"""Original optional utility offer and playable Office review are separate from story."""
import json
from pathlib import Path
import unittest

from test_proc_calcadas_offers import _order_key

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/proc-energia-offers/0.1.0/offers.json"


class OriginalOptionalSerraUtilityOffers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.offers = {r["seed"]: r for r in cls.d["offers"]}

    def test_localized_identity_and_offer_only_scope(self):
        self.assertEqual(self.d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.d["schema"], "proc-energia-offers/0.1.0")
        self.assertEqual(self.d["title"], {"en-US": "Serra utility pole inventory",
                                           "pt-BR": "Inventário de postes da Serra"})
        self.assertEqual([self.d[k] for k in ("template_id", "client_id", "region_id", "product")],
                         ["PROC-ENERGIA", "power_utility", "serra", "feature_inventory"])
        self.assertEqual(self.d["required_capabilities"], ["camera", "gnss_rtk"])
        self.assertEqual((self.d["calm"], self.d["starter_compatible"], self.d["story_prerequisites"]),
                         (True, False, []))

    def test_deterministic_foothill_and_ridge_witnesses(self):
        self.assertEqual(list(self.offers), [0, 1, 11, 12, 54, 55, 56, 2000])
        self.assertEqual(len(self.offers), len(self.d["offers"]))
        for seed, offer in self.offers.items():
            with self.subTest(seed=seed):
                ridge = seed % 2
                suffix, area, level, storage, duration = (
                    ("ridge", "serra_ridge_feeder", 5, 60, 1500) if ridge
                    else ("foothill", "serra_power_corridor", 4, 45, 1200)
                )
                variant = "energia_serra_" + suffix
                poles = [f"serra_utility_pole_{i:02}" for i in range(1, 9)]
                take = 3 + (seed // 11) % 6
                expected = sorted(poles[i] for i in sorted(range(8), key=lambda i:
                                  (_order_key(seed, i), poles[i]))[:take])
                self.assertEqual(offer, {"seed": seed, "id": f"proc_energia_{variant}_{seed}",
                    "variant": variant, "area_id": area, "minimum_platform_level": level,
                    "storage_units": storage, "route_estimate_seconds": duration,
                    "target_ids": expected, "base_coords": (7000 if ridge else 4000) + take * 120,
                    "base_xp": 175 + take * 15, "client_reputation": 2})
        self.assertEqual([len(self.offers[n]["target_ids"]) for n in (54, 55, 56)], [7, 8, 8])

    def test_playable_review_preserves_the_city_override(self):
        self.assertEqual(self.d["city_review"], {"requires_protected_input": True,
            "all_required_features": True, "absolute_rmse_max_m": 4, "valid_image_fraction_min": .8,
            "privacy_redacted": True, "format_valid": True})
        self.assertEqual(self.d["generator_reference_only"], {"feature_completeness_min": .85,
            "absolute_rmse_max_m": .5, "valid_image_fraction_min": .8})
        cases = {r["id"]: r for r in self.d["city_examples"]}
        self.assertEqual(len(cases), len(self.d["city_examples"]))
        for case, r in cases.items():
            with self.subTest(case=case):
                targets = set(self.offers[r["seed"]]["target_ids"])
                self.assertEqual(r["approved"], r["protected_input"] and
                    targets <= set(r["observed_ids"]) and r["position_rmse_m"] <= 4 and
                    r["valid_image_fraction"] >= .80 and r["privacy_redacted"] and r["format_valid"])
        self.assertTrue(cases["playable_at_both_boundaries"]["approved"])
        self.assertFalse(cases["missing_assigned_pole"]["approved"])
        self.assertGreater(cases["ridge_same_quality_rule"]["position_rmse_m"], .5)


if __name__ == "__main__":
    unittest.main()
