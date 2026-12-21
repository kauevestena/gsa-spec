"""Sample witnesses for the original presentation shader, not sensor images."""

import json
import math
from pathlib import Path
import unittest


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/daguerreotype/0.1.0/cases.json"
BAYER = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))


def clamp(v, low=0.0, high=1.0):
    return min(high, max(low, v))


def sample(input_rgba, uv, fragment_xy, dither, sepia):
    """Original shader formula on a single existing screen sample."""
    d, s = (0.65 if dither else 0.0), (0.88 if sepia else 0.0)
    x, y = fragment_xy
    cell = BAYER[y % 4][x % 4] / 16.0 - 0.5
    quantized = [clamp(math.floor(32 * c + cell * d + 0.5) / 32) for c in input_rgba[:3]]
    colored = [c + d * (q - c) for c, q in zip(input_rgba, quantized)]
    luminance = sum(c * w for c, w in zip(colored, (0.299, 0.587, 0.114)))
    radius2 = sum((axis - 0.5) ** 2 for axis in uv)
    vignette = clamp(1 - radius2 * (0.35 * d + 0.45 * s), 0.65)
    return [vignette * (c + s * (clamp(luminance * w) - c))
            for c, w in zip(colored, (1.12, 0.94, 0.68))] + [input_rgba[3]]


class DaguerreotypeTests(unittest.TestCase):
    def test_original_screen_samples(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["suite"], "daguerreotype/0.1.0")
        self.assertEqual(data["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        cases = {case["id"]: case for case in data["cases"]}
        self.assertEqual(len(cases), 9)
        for case in cases.values():
            with self.subTest(case=case["id"]):
                result = sample(case["rgba"], case["uv"], case["fragment_xy"], case["dither"], case["sepia"])
                for value, expected in zip(result, case["expected_rgba"]):
                    self.assertAlmostEqual(value, expected, places=8)
                self.assertEqual(result[3], case["rgba"][3])
        self.assertEqual(cases["both-off"]["rgba"], cases["both-off"]["expected_rgba"])
        self.assertNotEqual(cases["both-low-cell"]["expected_rgba"], cases["both-high-cell"]["expected_rgba"])
        self.assertNotEqual(cases["sepia-center"]["expected_rgba"], cases["sepia-edge"]["expected_rgba"])


if __name__ == "__main__":
    unittest.main()
