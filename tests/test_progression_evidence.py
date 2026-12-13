"""Package and negative controls for HIST-01 progression evidence."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_progression import PACKAGE, check_progression, input_digest, read_json


class ProgressionEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_progression()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "training unlock", "early reward",
                          "lost unlock", "double pay", "vehicle unlock", "calm mismatch", "missing probe"):
                with self.subTest(fault=fault):
                    probes = read_json(PACKAGE / "expected.json")
                    digest = input_digest()
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "training unlock":
                        probes["ordinary"]["training"]["unlocked"] = ["HIST-02"]
                    elif fault == "early reward":
                        probes["ordinary"]["failed-qc"]["story_coords"] = 400
                    elif fault == "lost unlock":
                        probes["ordinary"]["accepted-reload"]["unlocked"] = []
                    elif fault == "double pay":
                        probes["ordinary"]["repeat"]["story_coords"] = 800
                    elif fault == "vehicle unlock":
                        probes["ordinary"]["accepted"]["vehicle_unlocks"] = ["bicycle"]
                    elif fault == "calm mismatch":
                        probes["calm"]["accepted"]["story_xp"] = 0
                    elif fault == "missing probe":
                        del probes["ordinary"]["skip"]
                    path.write_text(json.dumps({
                        "suite": "hist-01-progression/0.1.0", "implementation": "gsa-mta",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "probes": probes,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_progression(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_progression(path)
