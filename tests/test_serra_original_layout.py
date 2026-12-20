"""Check original fictional stations, historical prism heights, and upload pads."""
import json
from pathlib import Path
import unittest

LAYOUT = Path(__file__).resolve().parent.parent / "fixtures/hist-09-original-layout/0.1.0/layout.json"


def ground(east, north):
    def clip(value):
        return min(1.0, max(0.0, value))
    return 100.0 + 28.0 * (clip((east - 501000) / 1000) + clip((north - 7401000) / 1000))


class SerraOriginalLayout(unittest.TestCase):
    def test_six_original_marks_and_two_ground_pads(self):
        layout = json.loads(LAYOUT.read_text(encoding="utf8"))
        self.assertEqual(layout["suite"], "hist-09-original-layout/0.1.0")
        self.assertEqual(len(layout["sites"]), 6)
        for index, site in enumerate(layout["sites"], start=1):
            with self.subTest(index=index):
                east = 501260 + 85 * index
                north = 7401620 + 35 * (index % 2)
                self.assertEqual(site["id"], f"serra_divisa_marco_{index:02d}")
                for key, e, n, height in (
                    ("published_prism_enu_m", east, north, 0.70),
                    ("station_a_ground_enu_m", east - 4, north - 8, 0.0),
                    ("station_b_ground_enu_m", east + 4, north - 8, 0.0),
                ):
                    actual = site[key]
                    self.assertEqual(actual[:2], [e, n])
                    self.assertAlmostEqual(actual[2], ground(e, n) + height, places=9)
        pads = layout["upload_pad_ground_enu_m"]
        self.assertEqual([p[:2] for p in pads], [[501305, 7401608], [501810, 7401608]])
        for e, n, z in pads:
            self.assertAlmostEqual(z, ground(e, n), places=9)
        first = layout["sites"][0]
        self.assertAlmostEqual(first["station_a_ground_enu_m"][2] + 1.45, 129.114, places=9)
        self.assertAlmostEqual(first["station_b_ground_enu_m"][2] + 1.45, 129.338, places=9)
