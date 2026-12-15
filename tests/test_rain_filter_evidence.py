"""Fail-closed evidence checks for the isolated HIST-08 filter recipe."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_rain_filter import PACKAGE, check_rain_filter, input_digest, protected_input, read_json


class RainFilterEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_rain_filter()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "clip-first", "already-filtered", "intensity-rounding",
                          "truth-label", "xy-only", "clip-as-removal", "raw-mutation", "intensity-bit"):
                with self.subTest(fault=fault):
                    inputs = read_json(PACKAGE / "inputs.json")
                    snapshots = {
                        c["id"]: protected_input(inputs["protected_uploads"], c) for c in inputs["cases"]
                    }
                    digest = input_digest()
                    reviews = read_json(PACKAGE / "expected.json")
                    first, repeat = reviews["same-upload-reprocessing"][1:3]
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "clip-first":
                        first["derived_ids"].remove("A")
                    elif fault == "already-filtered":
                        repeat["input_count"] = len(first["retained_ids"])
                    elif fault == "intensity-rounding":
                        first["retained_ids"].remove("F")
                    elif fault == "truth-label":
                        reviews["hidden-labels-irrelevant"][0]["derived_ids"].remove("D")
                    elif fault == "xy-only":
                        reviews["distance-is-3d"][0]["retained_ids"].append("D")
                    elif fault == "clip-as-removal":
                        first["removed_by_recipe"] += 3
                    elif fault == "raw-mutation":
                        snapshots["same-upload-reprocessing"][0]["position_enu_m"][0] += 1e-10
                    elif fault == "intensity-bit":
                        snapshots["same-upload-reprocessing"][5]["intensity"] = 0.24000000953674316
                    elif fault == "none":
                        snapshots["same-upload-reprocessing"][0]["intensity"] = 0.70
                    path.write_text(json.dumps({
                        "suite": "hist-08-rain-filter/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test", "input_sha256": digest,
                        "reviews": reviews, "protected_uploads_after": snapshots,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_rain_filter(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_rain_filter(path)
