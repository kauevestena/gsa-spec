"""Original prepared reward and persistence behavior; no map or route."""
import json
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "fixtures/golden-egg-ledger/0.1.0/cases.json"


def egg_id(day, slot):
    return f"egg_day_{day:03}_slot_{slot:02}"


class GoldenEggReference(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(PATH.read_text(encoding="utf-8"))
        cls.rules = cls.data["rules"]

    def test_contract_is_day_and_slot_not_site(self):
        self.assertEqual(self.data["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.data["scope"], "original_prepared_golden_egg_ledger")
        self.assertEqual((self.rules["slots_per_day"], self.rules["reward_coords"]), (5, 10))
        self.assertNotEqual(egg_id(3, 2), egg_id(4, 2))
        all_ids = {egg_id(day, slot) for day in (0, 3, 4, 1000) for slot in range(5)}
        self.assertEqual(len(all_ids), 20)

    def test_blocked_reopened_and_restored_replay(self):
        claimed = set()
        ledger_keys = set()
        balance = self.rules["initial_balance_coords"]
        for case in self.data["cases"]:
            with self.subTest(case=case["id"]):
                op = case["op"]
                if op == "list":
                    day = case["day_index"]
                    available = [(slot, egg_id(day, slot)) for slot in range(self.rules["slots_per_day"])]
                    available = [(slot, key) for slot, key in available if key not in claimed]
                    result = dict(active_ids=[key for _, key in available],
                                  blocked_ids=[key for slot, key in available if slot in case["blocked_slots"]])
                elif op == "reload":
                    # Restore only saved claimed IDs, recorded ledger identifiers and balance.
                    claimed_json, ledger_json, balance = json.loads(
                        json.dumps([sorted(claimed), sorted(ledger_keys), balance]))
                    claimed, ledger_keys = set(claimed_json), set(ledger_json)
                    result = dict(claimed_ids=sorted(claimed))
                else:
                    self.assertEqual(op, "collect")
                    key = egg_id(case["day_index"], case["slot"])
                    blocked = case["temporarily_blocked"]
                    duplicate = not blocked and key in claimed
                    award = 0
                    reason = None
                    if blocked:
                        reason = "collectible.area_temporarily_blocked"
                    elif duplicate:
                        reason = "collectible.already_claimed"
                    else:
                        claimed.add(key)
                        ledger_id = "collectible_egg:" + key
                        self.assertNotIn(ledger_id, ledger_keys)
                        ledger_keys.add(ledger_id)
                        award = self.rules["reward_coords"]
                        balance += award
                    result = dict(egg_id=key, succeeded=not blocked, already_claimed=duplicate,
                                  reward_coords=award, reason=reason)
                result["balance_coords"] = balance
                self.assertEqual(result, case["expected"])
        self.assertEqual(balance, 120)
        self.assertEqual(len(ledger_keys), 2)
