"""Reject evidence from the wrong subset or a modified protected photo list."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_story_image_fraction import PACKAGE, check_story_image_fraction, input_digest, protected_snapshot, read_json


class StoryImageFractionEvidenceTest(unittest.TestCase):
    def test_package(self):
        check_story_image_fraction()

    def test_evidence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            for fault in ("none", "digest", "threshold", "facade-only", "repeat-inflation",
                          "pending-enters", "silent-pruning", "derived-reuse", "empty-pass", "flag-mutation"):
                with self.subTest(fault=fault):
                    digest = input_digest()
                    reviews = read_json(PACKAGE / "expected.json")
                    inputs = read_json(PACKAGE / "inputs.json")
                    snapshots = {c["id"]: protected_snapshot(inputs["photos"], c) for c in inputs["cases"]}
                    boundary = reviews["inclusive-boundary"][0]
                    keep, prune, restored = reviews["reprocess-original-uploads"]
                    if fault == "digest":
                        digest = "0" * 64
                    elif fault == "threshold":
                        boundary["fraction_passed"] = False
                    elif fault == "facade-only":
                        boundary["valid_photo_count"] = 3
                    elif fault == "repeat-inflation":
                        keep["valid_photo_count"] = 8
                    elif fault == "pending-enters":
                        keep["selected_photo_ids"].append("G")
                    elif fault == "silent-pruning":
                        keep.update(prune, recipe="keep-all")
                    elif fault == "derived-reuse":
                        restored.update(prune, recipe="keep-all")
                    elif fault == "empty-pass":
                        reviews["pending-only-no-review"][0]["fraction_passed"] = True
                    elif fault == "flag-mutation":
                        snapshots["reprocess-original-uploads"]["validity_by_photo_id"]["F"] = True
                    path.write_text(json.dumps({
                        "suite": "hist-01-reviewed-images/0.1.0", "implementation": "gsa-spec",
                        "revision": "a" * 40, "runtime": "checker self-test",
                        "input_sha256": digest, "reviews": reviews, "protected_after": snapshots,
                    }), encoding="utf-8")
                    if fault == "none":
                        check_story_image_fraction(path)
                    else:
                        with self.assertRaises((ValueError, ValidationError)):
                            check_story_image_fraction(path)
