"""Negative controls for the Gate B evaluator."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_facade import PACKAGE, check_facade, input_digest, read_json


class FacadeEvidenceTest(unittest.TestCase):
    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "probe", "blur accepted", "reference leaked", "double paid"):
                with self.subTest(fault=fault):
                    probes = read_json(PACKAGE / "expected.json")
                    digest = input_digest()
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "probe":
                        del probes["partial-reload"]
                    elif fault == "blur accepted":
                        probes["blurred-pass"]["observations"] += 1
                    elif fault == "reference leaked":
                        probes["recollection"]["rmse_m"] = 0.0
                    elif fault == "double paid":
                        probes["repeat-delivery"]["ledger"] *= 2
                    path.write_text(json.dumps({
                        "implementation": "gsa-mta", "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "suite": "mms-facade/0.3.0", "probes": probes,
                    }))
                    if fault == "none":
                        check_facade(path)
                    else:
                        with self.assertRaises(ValueError):
                            check_facade(path)
