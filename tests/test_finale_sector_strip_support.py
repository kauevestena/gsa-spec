"""Replay the original HIST-11 centre-strip support gate, before the wide fit."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-strip-support/0.1.0"


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def support(case, index):
    def in_bin(record):
        return index <= record["chainage_m"] < index + 1

    lidar = [p for p in case["lidar"] if in_bin(p) and not p["synthetic_rain"]
             and abs(p["offset_m"]) <= .125 + 1e-6]
    cameras = [c for c in case["camera"] if in_bin(c) and c["strip_index"] == 0]
    usable = [c for c in cameras if not c["occluded"] and c["lens_obstruction"] <= .20 + 1e-9]
    count = len(lidar) + len(usable)
    gap = None
    rut = None
    if count < 4 or not lidar or not usable:
        if any(c["lens_obstruction"] > .20 for c in cameras):
            gap = "pavement.gap.lens_obstructed"
        elif any(c["occluded"] for c in cameras):
            gap = "pavement.gap.occluded"
        else:
            gap = "pavement.gap.insufficient_samples"
    else:
        rut = sum(c["rut_mm"] for c in usable) / len(usable)
    return dict(id=case["id"], section_chainage_m=index + .5, lidar_count=len(lidar),
                usable_camera_count=len(usable), support_count=count, gap_reason=gap, rut_mm=rut)


class FinaleStripSupport(unittest.TestCase):
    def test_original_support_and_gap_reasons(self):
        i, e = read("inputs.json"), read("expected.json")
        self.assertEqual(i["suite"], e["suite"])
        self.assertEqual(len(i["cases"]), 9)
        for case, expected in zip(i["cases"], e["results"], strict=True):
            with self.subTest(case=case["id"]):
                self.assertEqual(support(case, i["station_index"]), expected)
