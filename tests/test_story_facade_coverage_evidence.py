"""Fail-closed evidence checks for HIST-01 image coverage and required IDs."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_story_facade_coverage import PACKAGE, check_story_facade_coverage, input_digest, read_json


class StoryFacadeCoverageEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_story_facade_coverage()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "area-implies-completeness", "cell-less-id",
                          "double-count", "invalid-views", "exclusive-boundary"):
                with self.subTest(fault=fault):
                    digest = input_digest()
                    probes = read_json(PACKAGE / "expected.json")
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "area-implies-completeness":
                        probes["area-passes-id-missing"]["all_facades_passed"] = True
                    elif fault == "cell-less-id":
                        probes["all-ids-but-close"]["missing_facade_ids"] = ["facade_20"]
                    elif fault == "double-count":
                        probes["repeats-do-not-fill"]["covered_cell_count"] = 80
                    elif fault == "invalid-views":
                        probes["invalid-does-not-fill"] = probes["wider-views-recover"]
                    elif fault == "exclusive-boundary":
                        probes["wider-views-recover"]["coverage_passed"] = False
                    path.write_text(json.dumps({
                        "suite": "hist-01-image-coverage/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "probes": probes,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_story_facade_coverage(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_story_facade_coverage(path)
