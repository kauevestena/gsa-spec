"""Pinned original coordinator quotes and city gate, not an engine purchase."""
import json
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "fixtures/original-fleet-quotes/0.1.0/cases.json"

class OriginalFleetQuotes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(PATH.read_text(encoding="utf-8"))
        cls.catalog = {p["id"]:p for p in cls.data["platforms"]}

    def test_exact_original_prices_and_levels(self):
        d = self.data
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["scope"], "original_fleet_quote_and_city_gate_not_port_purchase")
        self.assertEqual([(x["id"],x["level"],x["base_price_coords"]) for x in d["platforms"]],
                         [("handcart",0,0),("bicycle",1,400),("scooter",2,1200),
                          ("car",3,4500),("kombi",4,14000),("pickup",5,30000),("van",6,60000)])
        self.assertEqual([x["global_reputation_required"] for x in d["platforms"]], [0,0,0,10,0,40,60])
        self.assertEqual([x["core_story_requirement"] for x in d["platforms"]],
                         [None,"HIST-02","HIST-03",None,None,None,None])
        self.assertEqual([x["city_story_requirement"] for x in d["platforms"]],
                         [None,None,None,"HIST-04","HIST-05","HIST-07","HIST-10"])
        self.assertEqual(self.catalog["kombi"]["client_id"],"city_hall")
        self.assertEqual(self.catalog["kombi"]["client_reputation_required"],20)
        self.assertEqual(d["rules"]["initial_owned"],["on_foot","handcart"])
        self.assertEqual(d["rules"]["initial_active"],"handcart")

    def test_original_quote_cases(self):
        self.assertEqual(len(self.data["cases"]),25)
        for c in self.data["cases"]:
            with self.subTest(case=c["id"]):
                p = self.catalog[c["platform"]]
                rep = c["global_reputation"]
                base = p["base_price_coords"]
                discount = (base * min(150, max(0, rep)) + 500) // 1000
                final = base - discount
                story = p["core_story_requirement"]
                reason = None
                if story and story not in c["completed_missions"] and story not in c["progression_story_unlocks"]:
                    reason = "shop.error.story_prerequisite_missing"
                elif p["global_reputation_required"] > 0 and rep < p["global_reputation_required"]:
                    reason = "shop.error.reputation_prerequisite_missing"
                elif p["client_id"] and c["city_hall_reputation"] < p["client_reputation_required"]:
                    reason = "shop.error.client_reputation_prerequisite_missing"
                core = reason is None
                city = c["sandbox"] or p["city_story_requirement"] is None or p["city_story_requirement"] in c["completed_missions"]
                expected = dict(core_unlocked=core,city_story_unlocked=city,core_lock_reason=reason,
                                discount_coords=discount, final_price_coords=final,
                                eligible_before_debit=core and city and not c["already_owned"])
                self.assertEqual(c["expected"],expected)

    def test_no_quote_is_a_purchase_or_qc_result(self):
        cases = {c["id"]:c for c in self.data["cases"]}
        self.assertTrue(self.data["rules"]["quote_not_purchase"])
        self.assertEqual(cases["car-act1-rep10"]["expected"]["final_price_coords"],4455)
        self.assertFalse(cases["car-owned-no-second-purchase"]["expected"]["eligible_before_debit"])
        self.assertTrue(cases["car-core-quote-city-locked"]["expected"]["core_unlocked"])
        self.assertFalse(cases["car-core-quote-city-locked"]["expected"]["city_story_unlocked"])
        self.assertEqual(cases["kombi-client20-not-global-discount"]["expected"]["discount_coords"],0)
        for row in cases.values():
            self.assertNotIn("balance_coords",row)
            self.assertNotIn("qc_pass",row["expected"])

if __name__ == "__main__":
    unittest.main()
