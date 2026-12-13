"""Validate proposed HIST-01 progression replay and optional adapter evidence."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-01-progression/0.1.0"


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def check_progression(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "probes")
    probes = [step["probe"] for step in inputs["steps"]]
    require(len(probes) == len(set(probes)), "Duplicate probe IDs")
    for variant in inputs["variants"]:
        require(set(probes) == expected[variant].keys(), f"{variant}: probe mismatch")
    compare(expected["ordinary"], expected["calm"], "calm equivalence")
    if result_path is None:
        print(f"{inputs['suite']}: {len(probes)} probes in each variant validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Progression input digest mismatch")
    compare(expected, evidence["probes"], "probes")
    print(f"{evidence['implementation']} {evidence['revision']}: {2 * len(probes)} progression probes passed")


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
            check_progression(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Progression validation failed: {error}\n")
