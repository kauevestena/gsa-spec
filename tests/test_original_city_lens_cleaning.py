import json
from pathlib import Path
import unittest

TRACE = Path(__file__).resolve().parents[1] / "fixtures/original-city-lens-cleaning/0.1.0/trace.json"

class OriginalCityLensCleaningTest(unittest.TestCase):
    def test_received_city_events(self):
        d=json.loads(TRACE.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_received_events_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "babe171a62490d7e338d924fbfa574ca68148340")
        self.assertEqual(d["source"]["faction_blob"], "551cbdace6f920fadc0134a7934fe31a035120d7")
        self.assertEqual(d["source"]["early_blob"], "6ef3d9ba2f79de51e7251a9f55fafad3563c73f2")
        amounts=dict(mud=.28,flyer=.35,pigeon=.16,paint=.45)
        self.assertEqual(d["constants"], dict(splatter_fraction=amounts,stopped_speed_exclusive_mps=.1,required_seconds=3,epsilon_s=1e-9))
        count=0
        for seq in d["sequences"]:
            obstruction=seq["initial_obstruction"]
            elapsed=0
            requested=False
            for s in seq["steps"]:
                cleaned=False
                count+=1
                if s["operation"]=="request":
                    requested=True
                elif s["operation"]=="splatter":
                    obstruction=min(1,obstruction+amounts[s["event"]])
                    elapsed=0
                else:
                    self.assertEqual(s["operation"],"tick")
                    if s["warning"] or obstruction<=0 or not (requested or s["held"]) or abs(s["speed_mps"])>=.1:
                        elapsed=0
                    else:
                        elapsed+=s["dt_s"]
                        if elapsed+1e-9>=3:
                            obstruction,elapsed,requested,cleaned=0,3,False,True
                with self.subTest(sequence=seq["id"],step=count):
                    self.assertAlmostEqual(obstruction,s["expected"][0],places=12)
                    self.assertAlmostEqual(elapsed,s["expected"][1],places=12)
                    self.assertIs(requested,s["expected"][2])
                    self.assertIs(cleaned,s["expected"][3])
        self.assertEqual(count,23)
        self.assertEqual(d["tracker_round_trip"],dict(initial_obstruction=.45,elapsed_before_export_s=2,obstruction_after_import=.45,elapsed_after_import_s=0))

if __name__=="__main__":unittest.main()
