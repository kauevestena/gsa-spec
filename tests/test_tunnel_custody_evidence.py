"""Package and negative evidence checks for HIST-06 protected returns and stops."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_tunnel_custody import PACKAGE, check_tunnel_custody, input_digest, read_json


class TunnelCustodyEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_tunnel_custody()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "photo", "same-stop", "miscalibrated", "pending",
                          "wrong-contract", "offloaded-not-recognized"):
                with self.subTest(fault=fault):
                    digest = input_digest()
                    probes = read_json(PACKAGE / "expected.json")
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "photo":
                        probes["photo-only"]["format_valid"] = True
                    elif fault == "same-stop":
                        probes["same-stop-repeated"]["portal_stops_passed"] = True
                    elif fault == "miscalibrated":
                        probes["all-slices-ineligible"]["eligible_slice_ticks"] = [16]
                    elif fault == "pending":
                        probes["post-reload-east-pending"]["distinct_zupt_portals"] = [0, 1]
                    elif fault == "wrong-contract":
                        probes["post-reload-east-pending"]["protected_lidar_batch_ids"] = ["other", "west"]
                    elif fault == "offloaded-not-recognized":
                        probes["post-reload-east-offloaded"]["portal_stops_passed"] = False
                    path.write_text(json.dumps({
                        "suite": "hist-06-custody/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "probes": probes,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_tunnel_custody(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_tunnel_custody(path)
