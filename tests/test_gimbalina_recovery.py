"""Conformance for original prepared stress/recovery; no live hazard or camera changes."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/gimbalina-recovery/0.1.0/cases.json"


class GimbalinaRecovery(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.rules = self.data["rules"]

    def test_original_parameters_and_steps(self):
        self.assertEqual(self.data["schema_version"], "0.1.0")
        self.assertEqual(self.data["scope"], "original_prepared_gimbalina_recovery")
        self.assertEqual(self.data["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(self.rules["startle_delta"], {"horn":10,"pothole":15,"dog":20,"fireworks":25})
        self.assertEqual([self.rules[k] for k in ("maximum_stress","rest_per_s","corn_points","cooldown_s","escape_hold_s")],
                         [100,5,30,10,5])
        self.assertEqual(sum(len(case["steps"]) for case in self.data["cases"]), 21)

    def test_cooldown_interrupted_hold_restore_and_safe_return(self):
        rules = self.rules
        for case in self.data["cases"]:
            state = dict(case["initial"])
            for row in case["steps"]:
                with self.subTest(case=case["id"], step=row["id"]):
                    op = row["op"]
                    fed = None
                    if op == "startle":
                        if not state["fled"]:
                            state["stress"] = min(rules["maximum_stress"],
                                                  state["stress"] + rules["startle_delta"][row["kind"]])
                    elif op == "corn":
                        fed = not state["fled"] and state["cooldown_s"] == 0
                        if fed:
                            state["stress"] = max(0, state["stress"] - rules["corn_points"])
                            if state["stress"] < rules["maximum_stress"]:
                                state["max_hold_s"] = 0
                            state["cooldown_s"] = rules["cooldown_s"]
                    elif op == "tick":
                        elapsed = row["elapsed_s"]
                        state["cooldown_s"] = max(0, state["cooldown_s"] - elapsed)
                        if not state["fled"]:
                            if row["resting"]:
                                state["stress"] = max(0, state["stress"] - rules["rest_per_s"] * elapsed)
                            if state["stress"] >= rules["maximum_stress"] - rules["epsilon"]:
                                state["max_hold_s"] += elapsed
                                if state["max_hold_s"] >= rules["escape_hold_s"] - rules["epsilon"]:
                                    state["fled"] = True
                                    state["retreat_count"] += 1
                            else:
                                state["max_hold_s"] = 0
                    elif op == "restore":
                        state = json.loads(json.dumps(state))
                    else:
                        self.assertEqual(op, "office")
                        state.update(stress=0, cooldown_s=0, max_hold_s=0, fled=False)
                    result = dict(state)
                    if fed is not None:
                        result["fed"] = fed
                    self.assertEqual(result, row["expected"])
                    self.assertFalse(state["injured"])
