"""Pinned original city coordinates, not port world placement or pickup evidence."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures"

def fixture(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

class OriginalCollectibleCoordinates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = fixture("original-collectible-coordinates/0.1.0/catalog.json")

    def test_exact_fictional_frame_and_positions(self):
        d = self.data
        self.assertEqual(d["scope"], "original_collectible_coordinate_reference_not_port_placement")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["frame"], {
            "datum_id": "SAO_DATUM_LOCAL_V1", "units": "metres",
            "axis_order": ["east", "north", "up"], "origin_enu_m": [500000, 7400000, 100]})
        # Independently transcribed original LocalMapFrame-relative triples,
        # retaining fractional heights and negative north offsets.
        self.assertEqual([row["offset_enu_m"] for row in d["landmarks"]], [
            [250,250,.5],[120,180,.5],[680,120,0],[760,40,1],
            [150,-280,-.5],[420,-320,0],[460,820,45],[610,950,42]])
        self.assertEqual([row["offset_enu_m"] for row in d["projection_cards"]], [
            [75,125,0],[190,220,0],[315,190,0],[405,310,0],[260,430,0],[130,385,0]])
        self.assertEqual([row["offset_enu_m"] for row in d["golden_eggs"]["candidates"]], [
            [45,35,0],[155,80,0],[265,145,0],[340,270,0],
            [410,380,0],[110,420,0],[290,310,0]])
        for row in d["landmarks"] + d["projection_cards"] + d["golden_eggs"]["candidates"]:
            e,n,u = row["position_enu_m"]
            self.assertEqual(row["offset_enu_m"], [e-500000,n-7400000,u-100])

    def test_identifiers_and_unlocks_match_existing_reference(self):
        d = self.data
        landmarks = fixture("survey-landmark-catalog/0.1.0/catalog.json")["landmarks"]
        cards = fixture("projection-card-catalog/0.1.0/catalog.json")["cards"]
        unlocks = {x["id"]:x for x in fixture("geopedia-original-unlocks/0.1.0/cases.json")["entries"]}
        self.assertEqual([(x["id"], x["region"]) for x in d["landmarks"]],
                         [(x["id"], x["region"]) for x in landmarks])
        self.assertEqual([x["id"] for x in d["projection_cards"]], [x["id"] for x in cards])
        self.assertEqual([x["geopedia_entry_id"] for x in d["landmarks"]], [
            "geopedia_landmark_zero_stone","geopedia_landmark_clock_tower",
            "geopedia_datum_projection","geopedia_heights","geopedia_heights",
            "geopedia_datum_projection","geopedia_heights","geopedia_control_vs_check"])
        self.assertEqual([x["available_in_original_mvp"] for x in d["landmarks"]], [True,True]+[False]*6)
        self.assertTrue(all(x["reward_coords"] == 25 for x in d["landmarks"]))
        for card in d["projection_cards"]:
            self.assertEqual(card["geopedia_entry_id"], "geopedia_"+card["id"])
            self.assertTrue(unlocks[card["geopedia_entry_id"]]["collectible"])
            self.assertEqual(card["reward_coords"],0)

    def test_original_egg_rotation_reuses_locations_not_ids(self):
        e = self.data["golden_eggs"]
        self.assertEqual((e["slots_per_day"], e["reward_coords"]), (5,10))
        self.assertEqual(e["candidate_index_rule"], "(3 * day_index + slot) % 7")
        self.assertEqual([r["candidate_index"] for r in e["candidates"]],list(range(7)))
        self.assertEqual([r["day_index"] for r in e["rotation_witnesses"]],list(range(8)))
        all_ids = set()
        for witness in e["rotation_witnesses"]:
            day = witness["day_index"]
            slots = witness["slots"]
            expected = [{"slot":slot,"id":f"egg_day_{day:03}_slot_{slot:02}",
                         "candidate_index":(3*day+slot)%7} for slot in range(5)]
            self.assertEqual(slots, expected)
            self.assertEqual(len({s["candidate_index"] for s in slots}),5)
            all_ids.update(s["id"] for s in slots)
        self.assertEqual(len(all_ids),40)
        self.assertEqual([s["candidate_index"] for s in e["rotation_witnesses"][0]["slots"]],
                         [s["candidate_index"] for s in e["rotation_witnesses"][7]["slots"]])
        self.assertNotEqual(e["rotation_witnesses"][0]["slots"][0]["id"],
                            e["rotation_witnesses"][7]["slots"][0]["id"])
        legacy = fixture("golden-egg-ledger/0.1.0/cases.json")
        self.assertEqual(legacy["rules"]["reward_coords"],e["reward_coords"])
        self.assertEqual(legacy["rules"]["slots_per_day"],e["slots_per_day"])
        # A blocked candidate retains the same identity when reopened;
        # this coordinate reference neither selects nor resolves closures.
        day3_slot2=e["rotation_witnesses"][3]["slots"][2]
        self.assertEqual(day3_slot2["id"],legacy["cases"][1]["expected"]["egg_id"])
        self.assertEqual(day3_slot2["id"],legacy["cases"][3]["expected"]["egg_id"])
        self.assertEqual(day3_slot2["candidate_index"],4)

if __name__ == "__main__":
    unittest.main()
