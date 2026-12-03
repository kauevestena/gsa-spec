"""Validate the shared facade contract replay and optionally one adapter's evidence."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require


PACKAGE = ROOT / "fixtures/mms-facade/0.3.0"


def input_digest():
    hashes = [sha256((PACKAGE / name).read_bytes()).digest() for name in ("inputs.json", "evaluation.json")]
    return sha256(b"".join(hashes)).hexdigest()


def check_facade(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        document = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(document)
        return document

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    validated(PACKAGE / "evaluation.json", "panels")
    expected = validated(PACKAGE / "expected.json", "probes")
    probes = [step["probe"] for step in inputs["steps"] if "probe" in step]
    require(len(probes) == len(set(probes)) and set(probes) == expected.keys(),
            "The trace and expected data must declare the same unique probes")
    if result_path is None:
        print(f"{inputs['suite']}: {len(inputs['steps'])} steps, {len(probes)} probes validated")
        return

    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Facade input digest mismatch")
    compare(expected, evidence["probes"], "probes")
    print(f"{evidence['implementation']} {evidence['revision']} ({evidence['runtime']}): "
          f"{len(probes)} facade probes passed")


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
            check_facade(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Facade validation failed: {error}\n")
