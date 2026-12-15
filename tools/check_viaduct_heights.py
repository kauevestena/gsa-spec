"""Validate HIST-07 synthetic office height-form probes and optional evidence."""
import argparse
from hashlib import sha256
from math import isfinite
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-07-height-form/0.1.0"
TOLERANCE_M = 0.02
INCOMPLETE = "city.viaduct.incomplete_heights"
VALID = "cq.viaduct_height_reference_valid"
SWAPPED = "cq.error.vertical_reference_h_and_orthometric_H_swapped"
TOLERANCE_EXCEEDED = "cq.error.vertical_reference_tolerance_exceeded"


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def reference_probe(controls, submissions):
    def result(reason, error=None):
        return {"height_gate_passed": reason == VALID, "reason_key": reason,
                "evaluated_controls": len(submissions), "max_field_error_m": error}

    require(all(isfinite(item[k]) for item in submissions for k in ("reported_h_m", "reported_orthometric_m")),
            "Fixture submissions must contain finite parsed heights")
    identities = {(item["id"], item["bound_control"]) for item in submissions}
    if len(submissions) != len(controls) or identities != {(id_, id_) for id_ in controls}:
        return result(INCOMPLETE)

    maximum = 0.0
    swapped = False
    for item in submissions:
        control = controls[item["id"]]
        expected_h = control["h_m"]
        separation = control["n_g_m"]
        expected_orthometric = expected_h - separation
        submitted_h = item["reported_h_m"]
        submitted_orthometric = item["reported_orthometric_m"]
        maximum = max(maximum, abs(submitted_h - expected_h), abs(submitted_orthometric - expected_orthometric))
        if separation > 2 * TOLERANCE_M and (
            abs(submitted_h - expected_orthometric) <= TOLERANCE_M
            and abs(submitted_orthometric - expected_h) <= TOLERANCE_M
        ):
            swapped = True
    if swapped:
        return result(SWAPPED, maximum)
    return result(VALID if maximum <= TOLERANCE_M else TOLERANCE_EXCEEDED, maximum)


def check_viaduct_heights(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "probes")
    controls = {control["id"]: control for control in inputs["published_controls"]}
    require(set(controls) == {"V01", "V02", "V03"}, "Expected exactly the three distinct published controls")
    require(all(isfinite(control[k]) for control in controls.values() for k in ("h_m", "n_g_m")),
            "Published control heights and separations must be finite")
    cases = inputs["cases"]
    require(len({case["id"] for case in cases}) == len(cases), "Duplicate height-form case IDs")
    compare(expected, {case["id"]: reference_probe(controls, case["submissions"]) for case in cases},
            "analytical height-form checks")
    if result_path is None:
        print(f"{inputs['suite']}: {len(cases)} height-form cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Height-form input digest mismatch")
    compare(expected, evidence["probes"], "height-form probes")
    print(f"{evidence['implementation']} {evidence['revision']}: {len(cases)} height-form probes passed")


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
            check_viaduct_heights(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Viaduct height-form validation failed: {error}\n")
