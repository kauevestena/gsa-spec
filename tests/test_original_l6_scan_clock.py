import json
import unittest
from pathlib import Path
F=json.loads((Path(__file__).resolve().parents[1]/"fixtures/original-l6-scan-clock/0.1.0/cases.json").read_text())

def nearest(t, snaps):
    best,skew=None,float("inf")
    for key,stamp in snaps:
        delta=abs(stamp-t)
        if delta<=0.05+1e-9 and delta<skew:
            best,skew=key,delta
    return best

def schedule(r):
    fps=r["render_fps"];duration=r["duration_s"];lo,hi=r["trajectory_window"]
    count=round(duration*fps);times=[];t=0.0;expired=0
    for tick in range(count):
        while t<duration-1e-9 and t<=(tick+1)*(1/fps)+1e-9:
            if not lo<=t<=hi:break
            if r["snapshots"] and nearest(t,r["snapshots"]) is None:expired+=1
            times.append(round(t,6));t+=1/5
    return dict(render_ticks=count,scan_times_s=times,scan_count=len(times),scheduled_primary_rays=len(times)*3200,expired_snapshot_epochs=expired)

class OriginalL6Clock(unittest.TestCase):
    def test_profile(self):
        p=F["profile"]
        self.assertEqual(p["sensor_units"]*p["channels_each"]*p["azimuths_per_scan"],p["primary_rays_per_scan"])
        self.assertEqual(p["primary_rays_per_scan"]*p["scan_hz"],16000)

    def test_schedules(self):
        rows=[schedule(r) for r in F["schedule_cases"]]
        for r,a in zip(F["schedule_cases"],rows):
            self.assertEqual(a,r["expected"],r["id"])
        self.assertEqual([x["render_ticks"] for x in rows[:3]],[40,120,240])
        for r in rows[:3]:
            self.assertEqual((r["scan_count"],r["scheduled_primary_rays"],r["expired_snapshot_epochs"]),(10,32000,10))
        self.assertEqual(rows[0]["scan_times_s"],rows[1]["scan_times_s"])
        self.assertEqual(rows[0]["scan_times_s"],rows[2]["scan_times_s"])

    def test_snapshots(self):
        for r in F["snapshot_cases"]:
            selected=nearest(r["query_s"],r["snapshots"])
            self.assertEqual(dict(selected=selected,dropped=int(selected is None)),r["expected"],r["id"])
