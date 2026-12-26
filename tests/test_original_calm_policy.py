import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class OriginalCalmPolicy(unittest.TestCase):
    def test_coordinator_trace(self):
        data = json.loads((ROOT / "fixtures/original-calm-policy/0.1.0/trace.json").read_text())
        self.assertEqual(data["scope"], "original_calm_policy_coordinator_reference_only")
        self.assertEqual(data["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(data["source"]["blob"], "e55ddfcbe53d9904d7682576ea668ace3aeacf0a")
        city = contract = False
        area = None
        pending = set()
        dogs = {}
        self.assertEqual(len(data["steps"]), 18)
        for index, row in enumerate(data["steps"]):
            op, item = row["operation"], row["input"]
            result = None
            if op == "queue":
                key = item["event_id"]
                result = not (city or contract) and key not in pending
                if result:
                    pending.add(key)
            elif op == "resolve":
                result = sorted(pending) if not (city or contract) else []
                pending.clear()
            elif op == "register_dog":
                distance = item["distance_m"]
                dog = dict(dog_id=item["dog_id"], active=not(city or contract) and distance <= 30,
                           elapsed_s=0.0, distance_m=distance, pacified_by_treat=False,
                           suppressed_by_calm=city or contract, end_reason=None)
                if city or contract:
                    dog["end_reason"] = "hazard.dog.suppressed_by_calm"
                elif distance > 30:
                    dog["end_reason"] = "hazard.dog.out_of_range"
                dogs[item["dog_id"]] = dog
                result = copy.deepcopy(dog)
            elif op == "step_dog":
                dog = dogs[item["dog_id"]]
                dog["distance_m"] = item["distance_m"]
                if dog["active"]:
                    dog["elapsed_s"] += item["dt_s"]
                    if dog["distance_m"] > 40:
                        dog.update(active=False, end_reason="hazard.dog.out_of_range")
                    elif dog["elapsed_s"] >= 10:
                        dog.update(active=False, end_reason="hazard.dog.timeout")
                result = copy.deepcopy(dog)
            elif op in {"set_city", "set_contract"}:
                if op == "set_city":
                    city = item["enabled"]
                else:
                    contract = item["enabled"]
                    area = item["reserved_area_id"] if contract else None
                if city or contract:
                    pending.clear()
                    for dog in dogs.values():
                        dog.update(active=False, suppressed_by_calm=True,
                                   end_reason="hazard.dog.suppressed_by_calm")
            else:
                self.fail(op)
            actual = dict(calm_city=city, calm_contract=contract, reserved_area_id=area,
                          protection_active=city or contract,
                          indicator_key="hud.calm_protection." + ("active" if city or contract else "inactive"),
                          pending_count=len(pending), dogs=list(dogs.values()), result=result)
            self.assertEqual(row["expected"], actual, f"step {index+1}: {op}")
        self.assertIn("original-calm-policy/0.1.0/trace.json", (ROOT/"specs/gameplay.md").read_text())
