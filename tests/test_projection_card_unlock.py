"""Prepared original pickup rules and exact relationship to the reference catalog."""
import json
from pathlib import Path
import unittest

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
CASES = FIXTURES / "projection-card-unlock/0.1.0/cases.json"
CATALOG = FIXTURES / "projection-card-catalog/0.1.0/catalog.json"


class ProjectionCardUnlockReference(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CASES.read_text(encoding="utf-8"))
        cls.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))

    def test_retains_six_card_to_entry_id_pairs(self):
        self.assertEqual(self.data["schema_version"], "0.1.0")
        self.assertEqual(self.data["scope"], "original_prepared_projection_card_unlock")
        self.assertEqual(self.data["original_revision"], self.catalog["source"]["original_revision"])
        ids = [entry["id"] for entry in self.catalog["cards"]]
        self.assertEqual(len(ids), 6)
        self.assertEqual(list(self.data["card_entries"]), ids)
        self.assertEqual(self.data["card_entries"], {k: f"geopedia_{k}" for k in ids})

    def test_ordinary_restore_and_repeat_repair(self):
        rules = self.data["card_entries"]
        self.assertEqual(len(self.data["cases"]), 10)
        claims = set(self.data["initial"]["claimed_ids"])
        entries = set(self.data["initial"]["unlocked_ids"])
        for case in self.data["cases"]:
            with self.subTest(case=case["id"]):
                operation = case["op"]
                outcome = {}
                if operation == "restore":
                    claims, entries = set(case["claimed_ids"]), set(case["unlocked_ids"])
                elif operation == "browse":
                    self.assertIn(case["card_id"], rules)
                else:
                    self.assertEqual(operation, "pickup")
                    card = case["card_id"]
                    entry = rules[card]
                    closed = case["temporarily_blocked"]
                    duplicate = not closed and card in claims
                    if not closed:
                        claims.add(card)
                        entries.add(entry)
                    outcome = dict(accepted=not closed, duplicate=duplicate, reward_coords=0,
                                   new_entry=None if closed or duplicate else entry,
                                   reason=("collectible.area_temporarily_blocked" if closed else
                                           ("collectible.already_claimed" if duplicate else None)))
                outcome.update(claimed_ids=sorted(claims), unlocked_ids=sorted(entries))
                self.assertEqual(outcome, case["expected"])
        self.assertEqual(claims, {"card_mercator", "card_utm"})
        self.assertEqual(entries, {"geopedia_card_mercator", "geopedia_card_utm", "geopedia_datum_projection"})
