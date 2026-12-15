"""Validate independent coverage/density gates and exact recollection locations."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_tunnel_coverage import PACKAGE, check_tunnel_coverage, input_digest, read_json


class TunnelCoverageEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_tunnel_coverage()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "area-weighted", "covered-only-density",
                          "mirrored-location", "unclipped-centroid", "missing-location"):
                with self.subTest(fault=fault):
                    digest = input_digest()
                    probes = read_json(PACKAGE / "expected.json")
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "area-weighted":
                        probes["count-not-area"]["coverage_fraction"] = 33 / 37
                    elif fault == "covered-only-density":
                        probes["coverage-only-passes"]["mean_density_pts_per_m2"] = 5
                    elif fault == "mirrored-location":
                        probes["west-gap"]["recollection_areas"] = probes["east-gap"]["recollection_areas"]
                    elif fault == "unclipped-centroid":
                        probes["clipped-gap-centroid"]["recollection_areas"]["tunnel_road:c_9_0"]["center_enu_m"][0] = 500699
                    elif fault == "missing-location":
                        del probes["west-gap"]["recollection_areas"]["tunnel_road:c_1_0"]
                    else:
                        west = probes["west-gap"]["recollection_areas"]
                        west["tunnel_road:c_0_0"]["center_enu_m"][0] += 5e-7
                        probes["west-gap"]["recollection_areas"] = dict(reversed(list(west.items())))
                    path.write_text(json.dumps({
                        "suite": "hist-06-coverage-qc/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "probes": probes,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_tunnel_coverage(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_tunnel_coverage(path)
