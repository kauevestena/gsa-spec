"""Exercise the evidence gate with evaluator-owned examples."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_camera import PACKAGE, check_camera, read_json


class CameraEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.path = Path(self.folder.name) / "candidate.json"
        self.example = {
            "suite": "mms-camera/0.2.0", "implementation": "gsa-ota",
            "revision": "a" * 40, "runtime": "checker self-test",
            "input_sha256": sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest(),
            "cases": read_json(PACKAGE / "expected.json"),
        }

    def evaluate(self, candidate):
        self.path.write_text(json.dumps(candidate), encoding="utf-8")
        check_camera(self.path)

    def test_tolerance(self):
        self.example["cases"]["large-enu"]["enu_m"][1] += 0.5e-6
        self.evaluate(self.example)
        self.example["cases"]["large-enu"]["enu_m"][1] += 2e-6
        with self.assertRaisesRegex(ValueError, "large-enu"):
            self.evaluate(self.example)

    def test_reject_invalid_evidence(self):
        for fault in ("digest", "suite", "missing", "extra", "wrong sign", "reason", "boolean"):
            with self.subTest(fault=fault):
                candidate = deepcopy(self.example)
                cases = candidate["cases"]
                if fault == "digest":
                    candidate["input_sha256"] = "0" * 64
                elif fault == "suite":
                    candidate["suite"] = "control/0.1.0"
                elif fault == "missing":
                    del cases["parallel"]
                elif fault == "extra":
                    cases["unknown"] = cases["parallel"]
                elif fault == "wrong sign":
                    cases["inverse-k2-down"]["direction"][1] *= -1
                elif fault == "reason":
                    cases["behind-ray"]["reason"] = "outside_image"
                else:
                    cases["image-origin"]["pixel"][0] = False
                with self.assertRaises((ValueError, ValidationError)):
                    self.evaluate(candidate)
