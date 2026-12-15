"""Validate the HIST-01 image-product coverage/required-facade fixture."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-01-image-coverage/0.1.0"
COVERAGE_MINIMUM = 0.90


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def reference_probe(inputs, case):
    required = set(inputs["required_facade_ids"])
    allowed = set(inputs["allowed_cell_ids"])
    photos = set()
    observed = set()
    covered = set()
    for group_id in case["photo_groups"]:
        require(group_id in inputs["photo_groups"], f"{case['id']}: unknown photo group {group_id}")
        group = inputs["photo_groups"][group_id]
        for index in range(group["first_facade"], group["last_facade"] + 1):
            facade = f"facade_{index:02d}"
            photo_id = (group_id, facade)
            if photo_id in photos:
                continue
            photos.add(photo_id)
            if not group["photo_valid"]:
                continue
            observed.add(facade)
            covered.update(f"coverage/{facade}/{column}/0" for column in group["projected_columns"])
    require(covered <= allowed, "Projected cells outside the fixed fixture support")
    covered_area = len(covered) * inputs["cell_area_m2"]
    fraction = covered_area / (len(allowed) * inputs["cell_area_m2"])
    missing = sorted(required - observed)
    return {
        "covered_cell_count": len(covered),
        "covered_area_m2": covered_area,
        "coverage_fraction": fraction,
        "coverage_passed": fraction + 1e-12 >= COVERAGE_MINIMUM,
        "observed_facade_count": len(observed & required),
        "missing_facade_ids": missing,
        "all_facades_passed": not missing,
    }


def check_story_facade_coverage(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "probes")
    facades = {f"facade_{i:02d}" for i in range(1, 21)}
    require(set(inputs["required_facade_ids"]) == facades and
            set(inputs["allowed_cell_ids"]) == {f"coverage/{f}/{c}/0" for f in facades for c in range(4)},
            "Expected the twenty original south faces, four cells each")
    require(all(g["first_facade"] <= g["last_facade"] for g in inputs["photo_groups"].values()),
            "Reversed facade range in photo group")
    cases = inputs["cases"]
    require(len({case["id"] for case in cases}) == len(cases), "Duplicate story facade case IDs")
    compare(expected, {c["id"]: reference_probe(inputs, c) for c in cases}, "analytical story facade checks")
    if result_path is None:
        print(f"{inputs['suite']}: {len(cases)} image coverage cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Story facade input digest mismatch")
    compare(expected, evidence["probes"], "story facade image coverage probes")
    print(f"{evidence['implementation']} {evidence['revision']}: {len(cases)} image coverage probes passed")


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
            check_story_facade_coverage(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Story facade validation failed: {error}\n")
