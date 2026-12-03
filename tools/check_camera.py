"""Check the shared MMS Gate A package or evidence from one adapter."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require


PACKAGE = ROOT / "fixtures/mms-camera/0.2.0"


def check_camera(result_path=None):
    inputs_path = PACKAGE / "inputs.json"
    inputs = read_json(inputs_path)
    expected = read_json(PACKAGE / "expected.json")
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    validator.validate(inputs)
    Draft202012Validator({"$defs": schema["$defs"], "$ref": "#/$defs/outcomes"}).validate(expected)
    require("cameras" in inputs, "Expected camera fixture inputs")
    require(inputs["cases"].keys() == expected.keys(), "Input and expected case IDs differ")
    success_fields = {"project": "pixel", "ray": "direction", "triangulate": "enu_m"}
    for case_id, case in inputs["cases"].items():
        if "camera" in case:
            require(case["camera"] in inputs["cameras"], f"{case_id}: unknown camera")
        outcome = expected[case_id]
        require("reason" in outcome or success_fields[case["op"]] in outcome,
                f"{case_id}: expected outcome incompatible with operation")

    if result_path is not None:
        evidence = read_json(result_path)
        validator.validate(evidence)
        require("implementation" in evidence, "Expected adapter evidence")
        require(evidence["input_sha256"] == sha256(inputs_path.read_bytes()).hexdigest(),
                "Evidence input digest mismatch")
        compare(expected, evidence["cases"], "cases")
        print(f"{evidence['implementation']} {evidence['revision']} ({evidence['runtime']}): "
              f"{len(expected)} camera cases passed")
    else:
        print(f"{inputs['suite']}: {len(expected)} camera cases validated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path)
    args = parser.parse_args()
    try:
        check_camera(args.results)
    except (ValidationError, ValueError, OSError) as error:
        parser.exit(1, f"Camera validation failed: {error}\n")
