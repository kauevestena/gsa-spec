"""Check original rain range-only capture and pose, without knowing the capture truth during solve."""
from copy import deepcopy
import json
import math
from pathlib import Path
import unittest

from test_port_works_range import AXES, FIELDS, measure

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
REPLAY = FIXTURES / "hist-08-original-range-replay/0.1.0"
STATIONS = FIXTURES / "hist-08-original-range-stations/0.1.0"


def recover(raw, time_s, site):
    station = raw["station"]
    if raw["corridor"] != site["area_id"] or raw.get("zupt_portal") is not None:
        return None
    if not 0 <= station < len(site["stations"]):
        return None
    origin = site["stations"][station]
    antennas = []
    for side in ("front", "rear"):
        distances = raw[side]
        if any(not 0 < distances[k] < 25 for k in FIELDS):
            return None
        r2 = distances["origin"] ** 2
        antennas.append([base + (r2 - distances[k] ** 2 + offset ** 2) / (2 * offset)
                         for base, k, offset in zip(origin, FIELDS[1:], AXES, strict=True)])
    axis = [a - b for a, b in zip(*antennas, strict=True)]
    if not 1.5 <= math.hypot(*axis) <= 1.7:
        return None
    e, n, u = [(a + b) * .5 for a, b in zip(*antennas, strict=True)]
    if not (501341.9 <= e <= 501658.1 and abs(n - 7400836) <= 2.1 and 97.9 <= u <= 103.1):
        return None
    return {"position_enu_m": (e, n, u), "heading_rad": math.atan2(axis[1], axis[0]), "time_s": time_s}


class RainRangeReplay(unittest.TestCase):
    def test_synthetic_replay_without_capture_truth(self):
        src = json.loads((STATIONS / "stations.json").read_text())
        data = json.loads((REPLAY / "inputs.json").read_text())
        refs = json.loads((REPLAY / "expected.json").read_text())
        self.assertEqual((data["area_id"], data["source_revision"]), (src["corridor"], src["source_revision"]))
        self.assertEqual(data["suite"], refs["suite"])
        anchor = src["anchors"][0]["enu_m"]
        step = src["station_spacing_m"]
        last = src["station_ids_inclusive"][1]
        site = {"area_id": src["corridor"], "stations":
                [[anchor[0] + j * step, *anchor[1:]] for j in range(last + 1)]}
        self.assertEqual(len(data["cases"]), 6)
        self.assertEqual(len(refs["cases"]), 6)
        for q in data["cases"]:
            with self.subTest(case=q["id"]):
                reference = refs["cases"][q["id"]]
                raw = reference["observation"]
                station = max(0, min(last, round((q["pose_enu_m"][0] - anchor[0]) / step)))
                obs = measure(q, site, station)
                self.assertEqual((obs["station"], obs["corridor"]), (raw["station"], raw["corridor"]))
                for side in ("front", "rear"):
                    for k in FIELDS:
                        self.assertAlmostEqual(obs[side][k], raw[side][k], delta=2e-9)
                computed = recover(raw, q["time_s"], site)
                solved = reference["solve"]
                if solved is None:
                    self.assertIsNone(computed)
                    continue
                self.assertEqual(computed["time_s"], solved["time_s"])
                self.assertAlmostEqual(computed["heading_rad"], solved["heading_rad"], delta=1e-8)
                for observed, known in zip(computed["position_enu_m"], solved["position_enu_m"], strict=True):
                    self.assertAlmostEqual(observed, known, delta=1e-7)
        valid = refs["cases"]["nominal-lane"]["observation"]
        self.assertIsNotNone(recover(valid, 1, site))
        for mutation in ({"station": -1}, {"station": 31}, {"corridor": "port_tunnel"},
                         {"zupt_portal": 0}, {"rear": valid["front"]}):
            self.assertIsNone(recover({**valid, **mutation}, 1, site))
        for distance in (0, 25):
            bad = deepcopy(valid)
            bad["rear"]["up"] = distance
            self.assertIsNone(recover(bad, 1, site))
