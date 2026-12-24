import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-auto-camera-coverage/0.1.0/cases.json"


class OriginalAutoCameraCoverageTest(unittest.TestCase):
    def test_pinned_sources(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "dfe6c3843297f13eecbed8ae7d44f122e8db542f")
        self.assertEqual(d["source"]["tests_blob"], "70326c21afd19e36511f51a3dd43b9547532e648")
        self.assertEqual(d["constants"], dict(min_move_m=1.75, min_turn_rad=.24,
                                              failure_cooldown_s=2, max_lens_obstruction=.2))

    def test_prepared_coverage_trace(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        count = 0
        for seq in d["sequences"]:
            manual, last, heading, cooldown, blocked = False, None, 0, 0, False
            for s in seq["steps"]:
                with self.subTest(sequence=seq["id"], step=count):
                    count += 1
                    trigger = None
                    op = s["operation"]
                    if op == "manual":
                        manual = s["manual"]
                    elif op == "reset":
                        last, heading, cooldown, blocked = None, 0, 0, False
                    elif op == "record":
                        last, heading = s["position_enu"], s["heading_rad"]
                        if not s["passed"]:
                            cooldown = 2
                            if s["lens_exceeded"]:
                                blocked = True
                    elif op == "step":
                        if s["dt_s"] > 0 and cooldown > 0:
                            cooldown = max(0, cooldown-s["dt_s"])
                        if blocked and s["lens_obstruction"] <= .2:
                            blocked = False
                    elif op == "probe":
                        trigger = (not manual and s["incomplete_target_in_view"]
                                   and cooldown <= 0 and not blocked)
                        if trigger and last is not None:
                            p = s["position_enu"]
                            distance = math.hypot(p[0]-last[0], p[1]-last[1])
                            yaw = abs(math.remainder(s["heading_rad"]-heading, math.tau))
                            trigger = distance >= 1.75 or yaw >= .24
                    else:
                        self.fail("unknown operation")
                    expected = s["expected"]
                    self.assertEqual(set(expected), {"manual", "has_last_shot", "cooldown_s", "lens_blocked", "trigger"})
                    self.assertIs(manual, expected["manual"])
                    self.assertIs(last is not None, expected["has_last_shot"])
                    self.assertAlmostEqual(cooldown, expected["cooldown_s"], places=12)
                    self.assertIs(blocked, expected["lens_blocked"])
                    self.assertIs(trigger, expected["trigger"])
        self.assertEqual(len(d["sequences"]), 4)
        self.assertEqual(count, 32)
