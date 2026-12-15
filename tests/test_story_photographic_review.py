import copy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from check_story_photographic_review import PACKAGE, check_photographic_review, input_digest, read_json


class StoryPhotographicReviewTests(unittest.TestCase):
    def test_rejects_cross_revision_and_cross_recipe_metrics(self):
        expected = read_json(PACKAGE / "expected.json")
        evidence = {"implementation": "witness", "revision": "x", "runtime": "python",
                    "input_sha256": input_digest(), "reviews": expected}
        with TemporaryDirectory() as directory:
            path = Path(directory) / "results.json"
            path.write_text(json.dumps(evidence))
            check_photographic_review(path)
            for later_id in ("original-keep", "recollection-prune"):
                wrong = copy.deepcopy(evidence)
                target = wrong["reviews"]["recollection-keep"]
                donor = wrong["reviews"][later_id]
                for key in ("valid_photo_count", "valid_image_fraction", "valid_image_fraction_passed"):
                    target[key] = donor[key]
                self.assertTrue(all(target[key] for key in
                                    ("coverage_passed", "all_facades_passed", "valid_image_fraction_passed")))
                path.write_text(json.dumps(wrong))
                with self.subTest(donor=later_id), self.assertRaises(ValueError):
                    check_photographic_review(path)
