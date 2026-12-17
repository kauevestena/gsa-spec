"""Reference for original capture/offload entry, not a storage operation."""
import json
import math
from pathlib import Path
import unittest

from test_finale_sector_geometry import drive_up

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
FIELD = FIXTURES / "hist-11-sector-field/0.1.0"
GEOMETRY = FIXTURES / "hist-11-sector-geometry/0.1.0"
TRANSFER_STATES = {"accepted", "collecting", "rework"}
ACTIVE_STATES = TRANSFER_STATES | {"ready_to_process", "processing", "in_qc", "ready_to_deliver"}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def lane_at(position, sectors):
    e, n, u = position
    return next((s["id"] for s in sectors if s["start_east_m"] - 3 <= e <= s["start_east_m"] + 67
                 and abs(n - s["north_m"]) <= .85 and abs(u - drive_up(s, e)) <= 1), None)


def pad_at(position, sectors):
    for s in sectors:
        e = s["start_east_m"] + 73
        if math.dist(position, (e, s["north_m"], drive_up(s, e))) <= 5:
            return s["id"]
    return None


def is_finale(state):
    return (state["contract"], state["area"], state["product"]) == (
        "HIST-11", "sao_datum_final_corridors", "pavement_profile")


def select(action, state, position, sectors):
    if not is_finale(state) or state["mode"] != "van" or state["now_s"] > state["expires_s"]:
        return None
    pending = state["first_slice_corridor"]
    if action == "collect":
        if not state["owned"] or state["disabled"] or state["state"] not in ACTIVE_STATES                 or abs(state["speed_m_s"]) < 1:
            return None
        lane = lane_at(position, sectors)
        return lane if pending is None or pending == lane else None
    if state["state"] not in TRANSFER_STATES or abs(state["speed_m_s"]) > .5:
        return None
    if not any(state[k] > 0 for k in ("pending_lidar_returns", "pending_photos", "pending_boundary_shots")):
        return None
    pad = pad_at(position, sectors)
    return pad if pending == pad else None


class FinaleSectorField(unittest.TestCase):
    def test_collect_and_offload_entry(self):
        inputs = read(FIELD / "inputs.json")
        expected = read(FIELD / "expected.json")
        sectors = read(GEOMETRY / "inputs.json")["sectors"]
        self.assertEqual(inputs["suite"], expected["suite"])
        for op in ("collect", "offload"):
            with self.subTest(operation=op):
                output = {}
                for case in inputs[op]:
                    state = inputs["defaults"] | case
                    self.assertNotIn(case["id"], output)
                    pos = inputs["positions_enu_m"][case["at"]]
                    output[case["id"]] = select(op, state, pos, sectors)
                self.assertEqual(output, expected[op])

    def test_refused_pad_does_not_relabel_buffer(self):
        inputs = read(FIELD / "inputs.json")
        sectors = read(GEOMETRY / "inputs.json")["sectors"]
        by_id = {case["id"]: case for case in inputs["offload"]}
        pending = "final_sector_old_center"
        for pick, wanted in (("wrong-sector-pad", None), ("matched-stop", pending)):
            case = by_id[pick]
            state = inputs["defaults"] | case
            self.assertEqual(select("offload", state, inputs["positions_enu_m"][case["at"]], sectors), wanted)
            self.assertEqual(state["first_slice_corridor"], pending)
            self.assertEqual(state["pending_lidar_returns"], 24)
