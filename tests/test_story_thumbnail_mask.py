import copy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from check_story_thumbnail_mask import (PACKAGE, authorized_thumbnail, check_story_thumbnail_mask,
                                       input_digest, raw_thumbnail, read_json)


class StoryThumbnailMaskTests(unittest.TestCase):
    def test_exact_edges_and_neighbours(self):
        inputs = read_json(PACKAGE / "inputs.json")
        source = bytearray(raw_thumbnail(inputs))
        before = bytes(source)
        derived = authorized_thumbnail(inputs, source)

        def pixel(x, y):
            offset = (y * 256 + x) * 3
            return derived[offset:offset + 3]

        for x, y in [(10, 10), (12, 12), (254, 142), (255, 143)]:
            self.assertEqual(pixel(x, y), bytes((32, 32, 32)))
        for x, y in [(9, 10), (10, 9), (13, 12), (12, 13), (253, 142), (254, 141), (0, 143)]:
            self.assertEqual(pixel(x, y), bytes((150, 100, 55)))
        self.assertEqual(source, before)

    def test_adapter_evidence_rejects_source_or_raster_drift(self):
        expected = read_json(PACKAGE / "expected.json")
        result = {"implementation": "witness", "revision": "x", "runtime": "python",
                  "input_sha256": input_digest(), "runs": [expected, expected]}
        with TemporaryDirectory() as directory:
            report = Path(directory) / "results.json"
            report.write_text(json.dumps(result))
            check_story_thumbnail_mask(report)
            for key, bad_value in [("source_sha256", "0" * 64), ("derived_sha256", "0" * 64),
                                   ("changed_pixel_indices", expected["changed_pixel_indices"][:-1])]:
                contaminated = copy.deepcopy(result)
                contaminated["runs"][1][key] = bad_value
                report.write_text(json.dumps(contaminated))
                with self.subTest(key=key), self.assertRaises(ValueError):
                    check_story_thumbnail_mask(report)
