"""Check the three HIST-01 photographic metrics for one Office selection per review."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require
from check_story_facade_coverage import COVERAGE_MINIMUM
from check_story_image_fraction import VALID_IMAGE_MINIMUM

PACKAGE = ROOT / "fixtures/hist-01-photographic-review/0.1.0"
FACADES = frozenset(range(1, 21))
SUPPORTED_CELL_COUNT = 4 * len(FACADES)


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def review_photos(photos, protected, recipe):
    require(set(protected) <= photos.keys(), "Unknown protected photo")
    valid = {photo_id for photo_id in protected if photos[photo_id]["valid"]}
    selected = valid if recipe["recipe"] == "prune-rejected" and valid else set(protected)
    require(bool(selected), "Expected an Office review with a nonempty selection")
    qualified = [photos[photo_id] for photo_id in selected & valid]
    observed = {facade for photo in qualified for facade in photo["facades"]}
    covered = {(facade, column) for photo in qualified
               for facade in photo["facades"] for column in photo["columns"]}
    fraction = len(qualified) / len(selected)
    return {
        "source": recipe["source"],
        "selected_photo_ids": sorted(selected),
        "valid_photo_count": len(qualified),
        "valid_image_fraction": fraction,
        "valid_image_fraction_passed": fraction + 1e-12 >= VALID_IMAGE_MINIMUM,
        "covered_cell_count": len(covered),
        "coverage_passed": len(covered) / SUPPORTED_CELL_COUNT + 1e-12 >= COVERAGE_MINIMUM,
        "missing_facade_ids": [f"facade_{facade:02}" for facade in sorted(FACADES - observed)],
        "all_facades_passed": FACADES <= observed,
    }


def check_photographic_review(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "results")
    photos, protected, recipes = (inputs[key] for key in ("photos", "protected", "reviews"))
    require(set(protected["A"]) < set(protected["B"]), "Later protected view must extend the earlier view")
    require(all(photo["valid"] or not photo["columns"] for photo in photos.values()),
            "Original capture cannot attach cell evidence to failed frames")
    require(len({recipe["id"] for recipe in recipes}) == len(recipes), "Duplicate review ID")
    compare(expected, {recipe["id"]: review_photos(photos, protected[recipe["source"]], recipe)
                       for recipe in recipes}, "analytical same-selection reviews")
    if result_path is not None:
        evidence = validated(result_path, "evidence")
        require(evidence["input_sha256"] == input_digest(), "Photographic review input digest mismatch")
        compare(expected, evidence["reviews"], "same-selection adapter reviews")
    print(f"{inputs['suite']}: {len(recipes)} same-selection reviews validated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--results", type=Path)
    actions.add_argument("--input-digest", action="store_true")
    args = parser.parse_args()
    try:
        if args.input_digest:
            print(input_digest())
        else:
            check_photographic_review(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Story photographic review failed: {error}\n")
