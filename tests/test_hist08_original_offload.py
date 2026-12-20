"""Original unload range and state machine boundary; no actual upload or game state."""
import json
from math import hypot
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures"
PACKAGE = ROOT / "hist-08-original-offload/0.1.0"


def offload(row, pads):
    pending = row["pending_returns"]
    marker = row.get("global_unload_offset")
    near = marker is not None and hypot(*marker[:2]) <= 10
    if row["pad"] is not None:
        pos = [p + d for p, d in zip(pads[row["pad"]-1], row["offset_enu_m"])]
        near |= any(hypot(*(p-q for p, q in zip(pos, pad))) <= 8 for pad in pads)
    if not row["active_contract"] or not near:
        return ["upload_location", pending]
    if not pending:
        return ["nothing_to_upload", pending]
    state = row["state_after_clock"]
    if state == "expired":
        return ["expired", pending]
    if state not in ("accepted", "collecting", "rework"):
        return ["processing_failed", pending]
    if row["custody_outcome"] not in ("executed", "idempotent_no_op"):
        return ["upload_failed", pending]
    return ["uploaded", 0]


class OriginalRainOffload(unittest.TestCase):
    def test_original_location_state_and_operation_guards(self):
        read = lambda p: json.loads(p.read_text())
        inputs = read(PACKAGE/"inputs.json")
        expected = read(PACKAGE/"expected.json")
        layout = read(ROOT/"hist-08-original-layout/0.1.0/layout.json")
        self.assertEqual(inputs["suite"], expected["suite"])
        self.assertEqual(inputs["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len(inputs["cases"]), 14)
        self.assertEqual({case["id"] for case in inputs["cases"]}, expected["results"].keys())
        for case in inputs["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(offload({**inputs["base"], **case["set"]}, layout["upload_pads_enu_m"]),
                                 expected["results"][case["id"]])
