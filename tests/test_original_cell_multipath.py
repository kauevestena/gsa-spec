import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-cell-multipath/0.1.0/cases.json"
MASK = (1 << 64) - 1


def reference(seed, cell, amplitude, factor):
    if (not cell.strip() or not math.isfinite(amplitude) or amplitude < 0
            or not math.isfinite(factor) or factor < 1
            or not math.isfinite(amplitude * factor)):
        raise ValueError("invalid original cell bias")
    length = amplitude * factor
    if length == 0:
        return None, None, None, None, [0., 0., 0.], 0.
    h = 14695981039346656037
    for byte in cell.encode("utf-8"):
        h = ((h ^ byte) * 1099511628211) & MASK
    z = ((seed ^ h) + 0x9E3779B97F4A7C15) & MASK
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
    sample = z ^ (z >> 31)
    uniform = ((sample >> 12) + .5) / 4503599627370496.
    angle = 2 * math.pi * uniform
    return (f"{h:016x}", f"{sample:016x}", uniform, angle,
            [length*math.cos(angle), length*math.sin(angle), 0.], length)


class OriginalCellMultipathTest(unittest.TestCase):
    def test_pinned_source(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "7d8c773a9888412af3609ba78936f4a4de440288")
        self.assertEqual(d["source"]["random_blob"], "d93faf5c924f00b008a252ec9de241e3e7fc59ac")
        self.assertEqual(d["source"]["tests_blob"], "e4aaed4f8755b10fb890606228ca045cbdf5ed0d")
        self.assertEqual(len(d["cases"]), 12)

    def test_original_unsigned_stream_and_horizontal_bias(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        results = {}
        valid = invalid = 0
        for row in d["cases"]:
            with self.subTest(case=row["id"]):
                self.assertRegex(row["seed_hex"], r"^[0-9a-f]{16}$")
                args = (int(row["seed_hex"], 16), row["cell_id"],
                        row["amplitude_m"], row["facade_factor"])
                e = row["expected"]
                if not e["accepted"]:
                    with self.assertRaises(ValueError):
                        reference(*args)
                    self.assertIsNone(e["multipath_enu_m"])
                    invalid += 1
                    continue
                h, sample, uniform, angle, vector, norm = reference(*args)
                self.assertEqual(h, e["fnv1a_hex"])
                self.assertEqual(sample, e["splitmix_first_hex"])
                self.assertEqual(uniform, e["prepared_open_uniform"])
                if uniform is not None:
                    self.assertGreater(uniform, 0)
                    self.assertLess(uniform, 1)
                    self.assertAlmostEqual(angle, e["angle_rad"], places=13)
                else:
                    self.assertIsNone(e["angle_rad"])
                self.assertEqual(norm, e["horizontal_norm_m"])
                self.assertEqual(vector[2], 0)
                self.assertAlmostEqual(math.hypot(*vector[:2]), norm, places=12)
                for x, y in zip(vector, e["multipath_enu_m"]):
                    self.assertAlmostEqual(x, y, places=12)
                results[row["id"]] = vector
                valid += 1
        self.assertEqual((valid, invalid), (8, 4))
        self.assertEqual(results["unicode_first"], results["unicode_repeat"])
        for x, y in zip(results["amplified"], results["normal"]):
            self.assertAlmostEqual(x, 3*y, places=12)
        self.assertNotEqual(results["normal"], results["different_cell"])
        self.assertNotEqual(results["normal"], results["different_seed"])
        for args in [(0, "cell", float("nan"), 1), (0, "cell", 1, float("inf"))]:
            with self.assertRaises(ValueError):
                reference(*args)
