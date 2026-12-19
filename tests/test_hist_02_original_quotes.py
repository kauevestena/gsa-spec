from decimal import Decimal
import json
from pathlib import Path
import unittest


class Hist02OriginalQuotes(unittest.TestCase):
    def test_quote_examples_keep_original_clock_reward_and_partial_policy(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/hist-02-original-quotes/cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
        self.assertEqual(fixture["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(fixture["contract_id"], "contract_hist_02")
        setup = fixture["contract"]
        self.assertEqual(setup, {
            "due_after_s": 21600, "expires_after_s": 27000,
            "late_penalty_per_hour": Decimal("0.05"), "late_penalty_cap": Decimal("0.5"),
            "base_coords": 400, "base_xp": 100, "reputation": 2,
            "story_unlocks": ["HIST-03"], "partial_mode": "disabled",
        })
        accepted = fixture["acceptance_game_seconds"]
        self.assertEqual(accepted, 22 * 3600)
        self.assertEqual(len({c["id"] for c in fixture["cases"]}), 7)
        for item in fixture["cases"]:
            with self.subTest(id=item["id"]):
                elapsed = item["delivery_game_seconds"] - accepted
                expired = elapsed > setup["expires_after_s"]
                reason = ("quote.rejected.expired" if expired else
                          "quote.rejected.cq_failed" if item["request"] == "partial" else None)
                self.assertEqual(reason, item.get("reason"))
                self.assertEqual(expired, item.get("expired", False))
                if reason:
                    values = (0, 0, -1 if expired else 0, 0)
                else:
                    score = item["quality"]
                    factor = Decimal("0.8") + Decimal("0.2") * score
                    hours_late = Decimal(max(0, elapsed - setup["due_after_s"])) / 3600
                    penalty = min(setup["late_penalty_cap"], hours_late * setup["late_penalty_per_hour"])
                    stars = 1 + sum(score >= m for m in map(Decimal, ["0.25", "0.5", "0.75", "1"]))
                    values = (int(setup["base_coords"] * factor * (1 - penalty)),
                              int(setup["base_xp"] * factor), 3 if stars == 5 else 2, stars)
                self.assertEqual(values, tuple(item[k] for k in ("coords", "xp", "reputation", "stars")))
