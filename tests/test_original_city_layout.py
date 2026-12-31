"""Reference road envelopes and city extent, not a claim of native playability."""
import json
import math
import unittest
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-city-layout/0.1.0/layout.json"
D = json.loads(FIXTURE.read_text(encoding="utf-8"))


def area(b):
    return (b[2] - b[0]) * (b[3] - b[1])


def clip(a, b):
    c = [max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])]
    return c if c[0] < c[2] and c[1] < c[3] else None


class OriginalCityLayoutTest(unittest.TestCase):
    def test_city_envelope_is_not_a_scale_factor(self):
        self.assertEqual(D["source_revision"], "babe171a62490d7e338d924fbfa574ca68148340")
        self.assertEqual(D["scope"], "original_authored_horizontal_reference_not_native_traversability")
        self.assertEqual(D["grid_origin_enu_m"], [500000, 7400000])
        self.assertEqual(D["sector_size_m"], 100)
        self.assertEqual(area(D["reference_bounds_enu_m"]), 8_000_000)
        self.assertEqual(area(D["old_center_mvp_bounds_enu_m"]), 250_000)
        regions = D["regions"]
        self.assertEqual([r["id"] for r in regions], ["old_center", "port", "waterfront", "serra"])
        self.assertEqual([area(r["bounds_enu_m"]) for r in regions], [1_000_000] * 4)
        self.assertEqual([r["label_key"] for r in D["western_districts"]],
                         ["district.west.market", "district.west.freight"])
        self.assertEqual([area(r["bounds_enu_m"]) for r in D["western_districts"]], [2_000_000] * 2)
        boxes = [r["bounds_enu_m"] for r in regions + D["western_districts"]]
        for i, a in enumerate(boxes):
            self.assertEqual(clip(a, D["reference_bounds_enu_m"]), a)
            for b in boxes[i + 1:]:
                self.assertIsNone(clip(a, b))
        self.assertEqual(sum(map(area, boxes)), 8_000_000)
        self.assertEqual(sum(map(area, boxes)) // 100**2, 800)

    def test_source_road_strip_and_mvp_clipping(self):
        roads = D["roads"]
        self.assertEqual(len(roads), 50)
        self.assertEqual(len({r["id"] for r in roads}), 50)
        self.assertEqual(sum(r["id"].startswith("west_") for r in roads), 19)
        for row in roads:
            e0,n0,e1,n1 = row["bounds_enu_m"]
            self.assertTrue(all(math.isfinite(x) for x in (e0,n0,e1,n1)))
            self.assertAlmostEqual(n1-n0 if row["axis"]=="east" else e1-e0, 13.5)
        by_id = {r["id"]: r["bounds_enu_m"] for r in roads}
        self.assertEqual(by_id["east_n_120"], [500000,7400109.25,501860,7400122.75])
        self.assertEqual(by_id["east_n_1080"], [500000,7401069.25,500960,7401082.75])
        self.assertEqual(by_id["east_e_0"], [499993.25,7400020,500006.75,7401780])
        self.assertEqual(by_id["east_e_1080"], [501073.25,7400000,501086.75,7400980])
        self.assertEqual(by_id["west_south_access"], [498040,7399982.25,500000,7399995.75])
        self.assertEqual(by_id["west_e_1960"], [499953.25,7399989,499966.75,7401956])
        clips = {k: c for k, b in by_id.items() if (c := clip(b, D["old_center_mvp_bounds_enu_m"]))}
        self.assertEqual(set(clips), {"east_n_120","east_n_240","east_n_360","east_n_480",
                                      "east_e_0","east_e_120","east_e_240","east_e_360","east_e_480"})
        self.assertEqual(clips["east_n_120"], [500000,7400109.25,500500,7400122.75])
        self.assertEqual(clips["east_e_0"], [500000,7400020,500006.75,7400500])

    def test_original_reference_loop_is_in_the_road_envelopes(self):
        loop = D["old_center_avenue_reference_loop_enu_m"]
        self.assertEqual(len(loop), 10)
        self.assertEqual(loop[0], [500120,7400116,100])
        distance = 0
        for a,b in zip(loop, loop[1:]+loop[:1]):
            distance += math.dist(a,b)
            self.assertEqual(math.dist(a,b), 120)
            for f in (0, .25, .5, .75, 1):
                e,n = (a[i] + f*(b[i]-a[i]) for i in (0,1))
                self.assertTrue(any(r["bounds_enu_m"][0]<=e<=r["bounds_enu_m"][2] and
                                    r["bounds_enu_m"][1]<=n<=r["bounds_enu_m"][3] for r in D["roads"]))
        self.assertEqual(distance, 1200)
        self.assertEqual(D["western_landmarks"][0]["position_enu_m"], [499272,7400329,100])
        self.assertEqual(D["western_landmarks"][1]["position_enu_m"], [498452,7401525,100])
