"""Original streamed sidewalk geometry, separate from observed survey evidence."""
from decimal import Decimal
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent / "fixtures"
FIXTURE = ROOT / "proc-calcadas-runtime-geometry/0.1.0/segments.json"
OFFERS = ROOT / "proc-calcadas-offers/0.1.0/offers.json"


class RuntimeSidewalkGeometry(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads(FIXTURE.read_text(), parse_float=Decimal)
        self.segments = {row["id"]: row for row in self.fixture["segments"]}

    def test_original_streamed_corridor_and_offer_join(self):
        self.assertEqual(self.fixture["sidewalk_north_m"], 7400310)
        self.assertEqual(self.fixture["pavement_up_m"], 100)
        self.assertEqual(len(self.fixture["segments"]), 8)
        self.assertEqual(set(self.segments), {f"sidewalk_seg_{i:02}" for i in range(1, 9)})
        for i in range(1, 9):
            row = self.segments[f"sidewalk_seg_{i:02}"]
            self.assertEqual(row["center_enu_m"][:2], [500040 + 52 * (i - 1), 7400310])
        offers = json.loads(OFFERS.read_text())
        self.assertEqual(self.fixture["source_revision"], offers["source_revision"])
        seed_three = next(offer for offer in offers["offers"] if offer["seed"] == 3)
        self.assertEqual([self.segments[i]["center_enu_m"][0] for i in seed_three["target_ids"]],
                         [500248, 500352, 500404])
        for offer in offers["offers"]:
            self.assertTrue(self.segments.keys() >= set(offer["target_ids"]))

    def test_controls_are_not_checkpoints_and_height_is_separate_from_width(self):
        for i, row in enumerate(self.fixture["segments"], 1):
            east, north, up = row["center_enu_m"]
            length, width, height = row["size_enu_m"]
            fit = row["published_controls_enu_m"]
            check = row["held_out_reference_enu_m"]
            self.assertEqual((length, width, height), (20, Decimal("2.50") + i % 4 * Decimal(".25"),
                                                       Decimal(".12") + i % 4 * Decimal(".04")))
            self.assertEqual(up - height / 2, 100)
            self.assertEqual(set(fit), {"control_a", "control_b", "control_c"})
            self.assertEqual(set(check), {"curb", "back", "foot"})
            self.assertTrue(set(fit).isdisjoint(check))
            self.assertTrue({tuple(p) for p in fit.values()}.isdisjoint(tuple(p) for p in check.values()))
            near, far = north - width / 2, north + width / 2
            self.assertEqual(check["curb"], [east, near, 100 + height + Decimal(".14")])
            self.assertEqual(check["back"], [east, far, check["curb"][2]])
            self.assertEqual(check["foot"], [east + Decimal(".55"), near - Decimal(".25"), Decimal("100.14")])
            self.assertEqual((check["back"][1] - check["curb"][1], check["curb"][2] - check["foot"][2]),
                             (width, height))
            self.assertEqual(fit["control_a"], [east - Decimal("1.25"), near, Decimal("100.44")])
            self.assertEqual(fit["control_b"], [east + Decimal("1.55"), near - Decimal(".40"), Decimal("100.38")])
            self.assertEqual(fit["control_c"], [east + Decimal(".85"), far, 100 + height + Decimal(".68")])
