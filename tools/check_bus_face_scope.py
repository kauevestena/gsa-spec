"""Check the scoped valid-image fraction for the HIST-05 intermediate inventory."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-05-intermediate-face-scope/0.1.0"
STOP_IDS = {f"bus_stop_{district}_{i:02d}"
            for district in ("port", "waterfront") for i in range(1, 4)}


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def review(faces, selected):
    sweep = set(selected)
    require(sweep <= faces.keys(), "Unknown selected camera face")
    eligible = set()
    for id_ in sweep:
        face = faces[id_]
        if (face["sensor_id"].startswith("camera-360-")
                and 10 * 3600 <= face["second_of_day"] < 16 * 3600
                and not STOP_IDS.isdisjoint(face["observed_ids"])):
            eligible.add(id_)
    require(bool(eligible), "This witness requires a nonempty scoped image population")
    valid = sum(faces[id_]["valid"] for id_ in eligible)
    fraction = valid / len(eligible)
    return {
        "fraction_face_ids": sorted(eligible),
        "full_selected_sweep_ids": sorted(sweep),
        "valid_face_count": valid,
        "valid_image_fraction": fraction,
        "valid_image_fraction_passed": fraction + 1e-12 >= 0.90,
    }


def check_bus_face_scope(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        value = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(value)
        return value

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "reviews")
    require(set(inputs["required_stop_ids"]) == STOP_IDS, "Unexpected HIST-05 stop IDs")
    compare(expected, {id_: review(inputs["faces"], selected) for id_, selected in inputs["cases"].items()},
            "analytical intermediate panoramic face reviews")
    if result_path is not None:
        evidence = validated(result_path, "evidence")
        require(evidence["input_sha256"] == input_digest(), "Bus face-scope input digest mismatch")
        compare(expected, evidence["reviews"], "intermediate panoramic face adapter reviews")
    print(f"{inputs['suite']}: {len(expected)} scoped fraction reviews validated")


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
            check_bus_face_scope(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Bus face-scope validation failed: {error}\n")
