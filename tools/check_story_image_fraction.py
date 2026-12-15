"""Validate the HIST-01 selected protected-photo validity fraction."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-01-reviewed-images/0.1.0"
VALID_IMAGE_MINIMUM = 0.80


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def protected_snapshot(photos, case):
    protected = case["protected_photo_ids"]
    require((set(protected) | set(case["pending_photo_ids"])) <= photos.keys(),
            f"{case['id']}: unknown raw photo ID")
    return {"photo_ids": protected, "validity_by_photo_id": {id_: photos[id_]["valid"] for id_ in protected}}


def reference_review(snapshot, recipe):
    validity = snapshot["validity_by_photo_id"]
    valid_ids = {id_ for id_, passed in validity.items() if passed}
    selected = valid_ids if recipe == "prune-rejected" and valid_ids else validity.keys()
    fraction = len(valid_ids) / len(selected) if selected else None
    return {
        "recipe": recipe,
        "selected_photo_ids": sorted(selected),
        "valid_photo_count": len(valid_ids),
        "valid_image_fraction": fraction,
        "fraction_passed": None if fraction is None else fraction + 1e-12 >= VALID_IMAGE_MINIMUM,
    }


def check_story_image_fraction(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "reviews")
    cases = inputs["cases"]
    require(len({case["id"] for case in cases}) == len(cases), "Duplicate reviewed-image case IDs")
    snapshots = {case["id"]: protected_snapshot(inputs["photos"], case) for case in cases}
    compare(expected, {
        case["id"]: [reference_review(snapshots[case["id"]], recipe) for recipe in case["recipes"]]
        for case in cases
    }, "analytical reviewed-image checks")
    count = sum(map(len, expected.values()))
    if result_path is None:
        print(f"{inputs['suite']}: {count} reviews in {len(cases)} cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Reviewed-image input digest mismatch")
    compare(expected, evidence["reviews"], "reviewed image evidence")
    compare(snapshots, evidence["protected_after"], "unchanged protected photo metadata")
    print(f"{evidence['implementation']} {evidence['revision']}: {count} reviewed-image probes passed")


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
            check_story_image_fraction(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Story image fraction validation failed: {error}\n")
