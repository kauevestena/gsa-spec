"""Replay the original field transfer decision without writing a save."""
from copy import deepcopy
from decimal import Decimal
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-10-field-transfer/0.1.0"


def replay(defaults, actions):
    events = []
    transfer = None
    for update in actions:
        sample = defaults | update
        stopped = abs(sample["speed_mps"]) <= Decimal("0.5") and sample["mms_mode"]
        if sample["op"] == "begin":
            if transfer is not None:
                event = "already_running"
            elif sample["pending"] == 0:
                event = "nothing_pending"
            elif not stopped:
                event = "stop_required"
            elif sample["contract_state"] == "expired":
                event = "expired"
            elif sample["contract_state"] not in ("accepted", "collecting", "rework"):
                event = "invalid_state"
            else:
                assert sample["pad"] in (0, 1)
                transfer = (sample["pad"], Decimal(4))
                event = "started"
        elif transfer is None:
            event = "idle"
        else:
            pad, remaining = transfer
            if (sample["pad"] != pad or not stopped or sample["pending"] == 0
                    or not sample["active_snapshot"] or sample["now_s"] > sample["expires_s"]):
                transfer = None
                event = "interrupted"
            elif (remaining := remaining - sample["dt_s"]) > Decimal("0.000001"):
                transfer = (pad, remaining)
                event = "running"
            else:
                transfer = None
                event = f"request_commit:{pad}"
        events.append(event)
    return events


class PortWorksFieldTransfer(unittest.TestCase):
    def test_replays_all_original_boundaries_without_mutation(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text(), parse_float=Decimal)
        unmodified = deepcopy(inputs)
        outcomes = {}
        for case in inputs["cases"]:
            self.assertNotIn(case["id"], outcomes)
            self.assertTrue(all(action["op"] in ("begin", "tick") for action in case["actions"]))
            outcomes[case["id"]] = replay(inputs["defaults"], case["actions"])
        expected = json.loads((FIXTURE / "expected.json").read_text())
        self.assertEqual(inputs, unmodified)
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(outcomes, expected["events"])
