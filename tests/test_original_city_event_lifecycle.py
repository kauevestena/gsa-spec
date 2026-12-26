"""Source-pinned lifecycle, not a live event scheduler or sensor model."""
import json
import unittest
from pathlib import Path
from test_urban_event_detours import detour

ROOT = Path(__file__).resolve().parents[1]


class OriginalCityEventLifecycle(unittest.TestCase):
    def test_exact_calm_and_expiry_record_trace(self):
        data = json.loads((ROOT / "fixtures/original-city-event-lifecycle/0.1.0/trace.json").read_text())
        self.assertEqual(data["source"]["revision"], "1f7aa32c804eb4b7e59c6071059f27b480e4560a")
        self.assertEqual(data["source"]["blob"], "97e220a07d8bf24a9295573a9f573d916bee89fa")
        graph = json.loads((ROOT / "fixtures" / data["graph_fixture"]).read_text())["directed_segments"]
        events = {}
        city = False

        def closures():
            return sorted({segment for record in events.values() if record["active"] for segment in record["closed"]})

        self.assertEqual(len(data["steps"]), 10)
        for index, row in enumerate(data["steps"]):
            op, inputs = row["operation"], row["input"]
            result = None
            if op == "start":
                blocked = set(closures()) | set(inputs["closed"])
                route = detour(graph, data["entry"], data["destination"], blocked)
                if route is None:
                    result = "event.rejected.seals_unique_contract_route"
                else:
                    calm = city or inputs["calm_contract"]
                    events[inputs["id"]] = dict(id=inputs["id"], active=True, elapsed_s=0,
                        duration_s=min(120, inputs["duration_s"]), spectacle_only=calm,
                        threat=not calm, hostile_stress=not calm,
                        pigeon_clutter_rate=0.035 if inputs["kind"] == "pigeon-flock" else 0,
                        end_reason=None, closed=inputs["closed"], route=route)
                    result = "event.started"
            elif op == "set_city":
                city = inputs["enabled"]
                if city:
                    for event in events.values():
                        if event["active"]:
                            event.update(spectacle_only=True, threat=False, hostile_stress=False)
            elif op == "step":
                for event in events.values():
                    if event["active"]:
                        event["elapsed_s"] += inputs["dt_s"]
                        if event["elapsed_s"] >= event["duration_s"]:
                            event.update(active=False, elapsed_s=event["duration_s"], threat=False,
                                         hostile_stress=False, end_reason="event.ended.duration_completed")
            else:
                self.fail(op)
            with self.subTest(step=index + 1):
                self.assertEqual(row["result"], result)
                self.assertEqual(row["city"], city)
                self.assertEqual(row["active"], [key for key, event in events.items() if event["active"]])
                self.assertEqual(row["closures"], closures())
                self.assertEqual(row["records"], [[event[column] for column in data["record_columns"]]
                                                  for event in events.values()])
        self.assertIn("original-city-event-lifecycle/0.1.0/trace.json",
                      (ROOT / "specs/urban-event-detours.md").read_text())
