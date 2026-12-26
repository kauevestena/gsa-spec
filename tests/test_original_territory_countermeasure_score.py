import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
TRACE = ROOT / "fixtures/original-territory-countermeasure-score/0.1.0/trace.json"

class OriginalCountermeasureScore(unittest.TestCase):
    def test_joined_score_projection(self):
        data = json.loads(TRACE.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_countermeasure_score_projection_only")
        self.assertEqual(data["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(data["source"]["tracker_blob"], "5541f92d766a5f6a7485dcb22b16a40527af2a10")
        self.assertEqual(data["source"]["coordinator_blob"], "c8239a3683aff3bf93739db1c4204fd7166bfaab")
        zones=data["zones"]
        score=[0.0]*len(zones);idle=[0.0]*len(zones)
        self.assertEqual(len(data["steps"]),12)
        for row in data["steps"]:
            flags=row["countermeasures"]
            suppressed=flags["calm_protection_active"] or flags["community_authorization_active"]
            gain=0.0 if suppressed else max(0.25, 0.5**sum([flags["escort_active"],flags["disguise_active"] and not flags["disguise_broken"],flags["offpeak_active"]]))
            dt=row["dt_s"];current=zones.index(row["zone"])
            for i in range(len(zones)):
                if i!=current:
                    score[i]=max(0,score[i]-2*dt);idle[i]=0
                elif suppressed:
                    score[i]=max(0,score[i]-2*dt)
                elif row["active_capture"]:
                    idle[i]=0;score[i]=min(100,score[i]+dt*gain)
                else:
                    idle[i]+=dt
                    if idle[i]>=10:score[i]=max(0,score[i]-2*dt)
            expected=dict(gain_multiplier=gain,suppressed=suppressed,scores=score.copy(),idle_s=idle.copy(),displayed_level=sum(score[current]>=edge for edge in (20,40,60,80,100)))
            self.assertEqual(expected,row["expected"])
        self.assertIn("original-territory-countermeasure-score/0.1.0/trace.json",(ROOT/"specs/gameplay.md").read_text(encoding="utf-8"))
