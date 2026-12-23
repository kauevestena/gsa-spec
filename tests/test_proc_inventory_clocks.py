"""Original optional inventory clocks, not a port or story timing rule."""
import json
import unittest
from pathlib import Path


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
DRAINAGE = "PROC-DRENAGEM"
SIDEWALKS = "PROC-CALCADAS"
SOURCE = "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"
ESTIMATES = {
    (DRAINAGE, "drainage_west"): 1800,
    (DRAINAGE, "drainage_east"): 2100,
    (SIDEWALKS, "sidewalks_loop_a"): 1500,
    (SIDEWALKS, "sidewalks_loop_b"): 2200,
}


def clock(seconds):
    day, local_seconds = divmod(seconds, 86400)
    hour, within_hour = divmod(local_seconds, 3600)
    minute, second = divmod(within_hour, 60)
    return [day, f"{hour:02d}:{minute:02d}:{second:02d}"]


class InventoryOfferClockExamples(unittest.TestCase):
    def test_all_existing_routes_keep_generator_and_board_clocks_distinct(self):
        fixture = json.loads((FIXTURES / "proc-inventory-clocks/0.1.0/cases.json").read_text())
        self.assertEqual(fixture["suite"], "proc-inventory-clocks/0.1.0")
        self.assertEqual(fixture["source_revision"], SOURCE)
        self.assertEqual(fixture["units"], "game_seconds")
        self.assertEqual(fixture["scope"], "original_prepared_inventory_offer_clocks_not_delivery_or_progression")
        variants = fixture["variants"]
        declared = {(v["template_id"], v["id"]): v["route_estimate_seconds"] for v in variants}
        self.assertEqual(len(variants), len(declared))
        self.assertEqual(declared, ESTIMATES)
        existing = set()
        for template in (DRAINAGE, SIDEWALKS):
            p = FIXTURES / f"{template.lower()}-offers/0.1.0/offers.json"
            original_offers = json.loads(p.read_text())
            self.assertEqual(original_offers["source_revision"], SOURCE)
            existing.update((template, offer["variant"]) for offer in original_offers["offers"])
        self.assertEqual(existing, declared.keys())
        for variant in variants:
            raw_due = max(7200, variant["route_estimate_seconds"] * 4)
            city_due = max(28800, raw_due)
            cases = variant["cases"]
            self.assertEqual([(v["path"], v["accepted"]) for v in cases], [
                ("standalone_generator", 79200), ("city_board", 79200), ("city_board", 46800)
            ])
            for case in cases:
                with self.subTest(route=variant["id"], path=case["path"], accepted=case["accepted"]):
                    due, grace = (raw_due, 5400) if case["path"] == "standalone_generator" else (city_due, 14400)
                    self.assertEqual([case["due_after"], case["expires_after"]], [due, due + grace])
                    absolute_due = case["accepted"] + due
                    absolute_expiry = absolute_due + grace
                    self.assertEqual([case["due_at"], case["expires_at"]], [absolute_due, absolute_expiry])
                    self.assertEqual(case["due_day_time"], clock(absolute_due))
                    self.assertEqual(case["expiry_day_time"], clock(absolute_expiry))

    def test_late_evening_examples_preserve_route_specific_seconds_before_the_board_wraps(self):
        p = FIXTURES / "proc-inventory-clocks/0.1.0/cases.json"
        rows = {v["id"]: v["cases"] for v in json.loads(p.read_text())["variants"]}
        raw_pairs = {rid: (c[0]["due_day_time"], c[0]["expiry_day_time"]) for rid, c in rows.items()}
        self.assertEqual(raw_pairs, {
            "drainage_west": ([1, "00:00:00"], [1, "01:30:00"]),
            "drainage_east": ([1, "00:20:00"], [1, "01:50:00"]),
            "sidewalks_loop_a": ([1, "00:00:00"], [1, "01:30:00"]),
            "sidewalks_loop_b": ([1, "00:26:40"], [1, "01:56:40"]),
        })
        for cases in rows.values():
            self.assertEqual(cases[1]["due_day_time"], [1, "06:00:00"])
            self.assertEqual(cases[1]["expiry_day_time"], [1, "10:00:00"])
            self.assertEqual(cases[2]["due_day_time"], [0, "21:00:00"])
            self.assertEqual(cases[2]["expiry_day_time"], [1, "01:00:00"])
