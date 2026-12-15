"""Check the shipped tunnel package and fail-closed adapter evidence."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_tunnel import PACKAGE, check_tunnel, input_digest, read_json


class TunnelEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_tunnel()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "3d", "pooled", "max-return",
                          "max-pair", "sparse-as-zero", "missing-case"):
                with self.subTest(fault=fault):
                    digest = input_digest()
                    probes = read_json(PACKAGE / "expected.json")
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "3d":
                        probes["horizontal-only"]["plate_rmse_m"] = [0.3, 0.3, 0.3]
                    elif fault == "pooled":
                        probes["pooled-would-pass"]["absolute_passed"] = True
                    elif fault == "max-return":
                        probes["largest-return-would-fail"]["absolute_passed"] = False
                    elif fault == "max-pair":
                        probes["largest-pair-would-fail"]["relative_rmse_m"] = 0.12
                    elif fault == "sparse-as-zero":
                        probes["sparse-middle-plate"]["relative_rmse_m"] = 0
                    elif fault == "missing-case":
                        del probes["missing-middle-plate"]
                    path.write_text(json.dumps({
                        "suite": "hist-06-vertical-qc/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "probes": probes,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_tunnel(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_tunnel(path)
