import copy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from check_bus_face_scope import PACKAGE, check_bus_face_scope, input_digest, read_json


class BusFaceScopeTests(unittest.TestCase):
    def test_evidence_rejects_using_wrong_population(self):
        expected = read_json(PACKAGE / "expected.json")
        evidence = {"implementation": "witness", "revision": "x", "runtime": "python",
                    "input_sha256": input_digest(), "reviews": expected}
        with TemporaryDirectory() as directory:
            path = Path(directory) / "results.json"
            path.write_text(json.dumps(evidence))
            check_bus_face_scope(path)
            for field, wrong_face in [("fraction_face_ids", "x-close"),
                                      ("full_selected_sweep_ids", "x-non-target")]:
                wrong = copy.deepcopy(evidence)
                ids = wrong["reviews"]["inclusive-limit"][field]
                if wrong_face in ids:
                    ids.remove(wrong_face)
                else:
                    ids.append(wrong_face)
                path.write_text(json.dumps(wrong))
                with self.subTest(field=field), self.assertRaises(ValueError):
                    check_bus_face_scope(path)
