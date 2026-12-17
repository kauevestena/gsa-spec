"""Pin the sample membership of the original HIST-10 scientific input query."""
from copy import deepcopy
import json
import struct
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures/hist-10-works-office-window/0.1.0"


def binary32(x):
    return struct.unpack(">f", struct.pack(">f", x))[0]


def eligible(sample):
    road = 99.575
    bounds = ((500220 - 2, 500320 + 2), (7401360 - 2, 7401460 + 2), (road - 0.4, road + 0.4))
    return (all(lo <= coord <= hi for coord, (lo, hi) in zip(sample["enu_m"], bounds, strict=True))
            and binary32(sample["intensity"]) >= binary32(0.22))


class PortWorksOfficeWindow(unittest.TestCase):
    def test_exact_membership_does_not_use_display_or_rain_flag(self):
        data = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        saved = deepcopy(data)
        actual = sorted(p["id"] for p in data["samples"] if eligible(p))
        expected = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(data, saved)
        self.assertEqual(expected["suite"], data["suite"])
        self.assertEqual(actual, expected["included_ids"])
        self.assertEqual(len({p["id"] for p in data["samples"]}), len(data["samples"]))
        for point in data["samples"]:
            if point["id"].startswith("outside_"):
                narrowed = dict(point, enu_m=[binary32(x) if i < 2 else x for i, x in enumerate(point["enu_m"])])
                # At least the East/North nextafter sentinels would become false positives
                # if map coordinates were first narrowed to binary32.
                if "_up_" not in point["id"]:
                    self.assertTrue(eligible(narrowed), point["id"])
                self.assertFalse(eligible(point), point["id"])
