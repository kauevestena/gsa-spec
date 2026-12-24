import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-auto-camera-stereo/0.1.0/cases.json"


class OriginalAutoCameraStereoTest(unittest.TestCase):
    def test_pinned_sources(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "dfe6c3843297f13eecbed8ae7d44f122e8db542f")
        self.assertEqual(d["source"]["tests_blob"], "70326c21afd19e36511f51a3dd43b9547532e648")
        self.assertEqual(d["constants"], dict(default_required_views=2, min_trigger_baseline_m=2.2,
                                              recorded_view_spacing_factor=.75))

    def test_prepared_stereo_trace(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        def dist(a,b):
            return math.hypot(a[0]-b[0], a[1]-b[1])
        count = 0
        for seq in d["sequences"]:
            manual, cooldown, blocked, views = False, 0, False, {}
            def record(ids, pos, allowed):
                for target in ids:
                    if target.startswith("coverage/") or (allowed is not None and target not in allowed):
                        continue
                    prior = views.setdefault(target, [])
                    if all(dist(v,pos) >= 2.2*.75 for v in prior):
                        prior.append(pos)
            for s in seq["steps"]:
                with self.subTest(sequence=seq["id"], step=count):
                    count += 1
                    trigger = None
                    op = s["operation"]
                    if op == "manual":
                        manual = s["manual"]
                    elif op == "reset":
                        cooldown, blocked, views = 0, False, {}
                    elif op == "record":
                        if s["passed"]:
                            record(s["observed_target_ids"], s["position_enu"], s["relevant_target_ids"])
                        else:
                            cooldown = 2
                            if s["lens_exceeded"]:
                                blocked = True
                    elif op == "rebuild":
                        views = {}
                        for sample in s["samples"]:
                            if sample["passed"]:
                                record(sample["observed_target_ids"], sample["estimated_position_enu"], None)
                    elif op == "step":
                        if s["dt_s"] > 0 and cooldown > 0:
                            cooldown = max(0, cooldown-s["dt_s"])
                        if blocked and s["lens_obstruction"] <= .2:
                            blocked = False
                    elif op == "probe":
                        trigger = not manual and cooldown <= 0 and not blocked and any(
                            not views.get(target) or
                            (len(views[target]) < s["required_views_per_target"] and
                             all(dist(v,s["position_enu"]) >= 2.2 for v in views[target]))
                            for target in s["visible_target_ids"])
                    else:
                        self.fail("unknown operation")
                    expected = s["expected"]
                    self.assertEqual(set(expected), {"manual", "cooldown_s", "lens_blocked", "trigger", "view_counts"})
                    self.assertIs(manual, expected["manual"])
                    self.assertAlmostEqual(cooldown, expected["cooldown_s"], places=12)
                    self.assertIs(blocked, expected["lens_blocked"])
                    self.assertIs(trigger, expected["trigger"])
                    self.assertEqual({k:len(v) for k,v in views.items()}, expected["view_counts"])
        self.assertEqual(len(d["sequences"]), 4)
        self.assertEqual(count, 36)
