"""Package and negative evidence controls for the separate HIST-07 height form."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_viaduct_heights import PACKAGE, check_viaduct_heights, input_digest, read_json


class ViaductHeightEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_viaduct_heights()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "exclusive-limit", "wrong-reason",
                          "only-h", "duplicate", "unbound", "omitted-probe"):
                with self.subTest(fault=fault):
                    digest = input_digest()
                    probes = read_json(PACKAGE / "expected.json")
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "exclusive-limit":
                        probes["inclusive-separate-limits"]["height_gate_passed"] = False
                    elif fault == "wrong-reason":
                        probes["one-control-swapped"]["reason_key"] = probes["ellipsoidal-outside"]["reason_key"]
                    elif fault == "only-h":
                        probes["orthometric-outside"] = probes["correct"]
                    elif fault == "duplicate":
                        probes["duplicate-id"] = probes["correct"]
                    elif fault == "unbound":
                        probes["wrong-binding"] = probes["correct"]
                    elif fault == "omitted-probe":
                        del probes["missing-control"]
                    path.write_text(json.dumps({
                        "suite": "hist-07-height-form/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "probes": probes,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_viaduct_heights(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_viaduct_heights(path)
