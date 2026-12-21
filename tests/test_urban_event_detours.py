"""Prepared graph/state examples, not a live street scheduler."""
import json
import unittest
from collections import deque
from pathlib import Path


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/urban-event-detours/0.1.0/cases.json"


def detour(graph, entry, destination, closed):
    if entry not in graph or destination not in graph or entry in closed or destination in closed:
        return None
    queue = deque([[entry]])
    seen = {entry}
    while queue:
        path = queue.popleft()
        if path[-1] == destination:
            return path
        for next_segment in graph[path[-1]]:
            if next_segment not in closed and next_segment not in seen:
                seen.add(next_segment)
                queue.append(path + [next_segment])
    return None


class UrbanEventDetours(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_exact_directed_routes_and_limits(self):
        self.assertEqual(self.fixture["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        graph = self.fixture["directed_segments"]
        self.assertEqual(set(graph), {"seg_entry", "seg_main", "seg_detour_in", "seg_detour_out",
                                     "seg_unique_bridge", "seg_loop_back"})
        cases = self.fixture["route_cases"]
        self.assertEqual(len(cases), 7)
        self.assertEqual({c["kind"] for c in cases}, {"trio-eletrico", "street-marathon", "pigeon-flock"})
        for row in cases:
            with self.subTest(id=row["id"]):
                blocked = set(row["active_closures"] + row["proposed_closures"])
                path = detour(graph, row["entry"], row["destination"], blocked)
                self.assertEqual(path, row["expected_route"])
                self.assertEqual(row["warning_lead_s"], 15 if path is not None else None)
                self.assertEqual(row["expected_duration_s"],
                                 min(120, row["requested_duration_s"]) if path is not None else None)

    def test_exact_end_calm_flags_and_shared_closures(self):
        self.assertEqual(len(self.fixture["timing_cases"]), 4)
        for row in self.fixture["timing_cases"]:
            with self.subTest(id=row["id"]):
                active = [event for event in row["events"] if row["elapsed_s"] < event["duration_s"]]
                self.assertEqual([event["id"] for event in active], row["expected_active"])
                closed = {part for event in active for part in event["closed"]}
                self.assertEqual(sorted(closed), row["expected_closures"])
        self.assertEqual(len(self.fixture["calm_cases"]), 3)
        for row in self.fixture["calm_cases"]:
            with self.subTest(id=row["id"]):
                calm = row["calm_city"] or row["calm_contract"]
                self.assertEqual([row["spectacle_only"], row["threat"], row["hostile_stress"]],
                                 [calm, not calm, not calm])
                self.assertEqual(row["elapsed_s"], 21)
