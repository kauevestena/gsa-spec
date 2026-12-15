"""Validate the HIST-06 vertical QC fixture and optional adapter probes."""
import argparse
from hashlib import sha256
from math import isfinite, sqrt
from pathlib import Path
from statistics import mean

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-06-vertical-qc/0.1.0"
ABSOLUTE_LIMIT_M = 0.20
RELATIVE_LIMIT_M = 0.10
MIN_RELATIVE_RETURNS = 5
GATE_ROUNDOFF_M = 1e-12


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def rms(values):
    return sqrt(mean(value * value for value in values))


def reference_probe(case):
    # Each group has already passed geometric support selection and de-duplication.
    # The plate normals are vertical: east offsets are not part of the residual.
    plates = case["plate_residuals_m"]
    require(isfinite(case["east_offset_m"]) and all(isfinite(r) for plate in plates for r in plate),
            f"{case['id']}: expected finite offsets and residuals")
    absolute = [rms(plate) if plate else None for plate in plates]
    relative = None
    if all(len(plate) >= MIN_RELATIVE_RETURNS for plate in plates):
        biases = [mean(plate) for plate in plates]
        relative = rms([biases[1] - biases[0], biases[2] - biases[1]])
    return {
        "plate_rmse_m": absolute,
        "absolute_passed": all(r is not None and r <= ABSOLUTE_LIMIT_M + GATE_ROUNDOFF_M for r in absolute),
        "relative_rmse_m": relative,
        "relative_passed": relative is not None and relative <= RELATIVE_LIMIT_M + GATE_ROUNDOFF_M,
    }


def check_tunnel(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "probes")
    cases = inputs["cases"]
    ids = [case["id"] for case in cases]
    require(len(ids) == len(set(ids)), "Duplicate tunnel case IDs")
    compare(expected, {case["id"]: reference_probe(case) for case in cases}, "analytical tunnel checks")
    if result_path is None:
        print(f"{inputs['suite']}: {len(cases)} vertical QC cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Tunnel input digest mismatch")
    compare(expected, evidence["probes"], "tunnel probes")
    print(f"{evidence['implementation']} {evidence['revision']}: {len(cases)} tunnel probes passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.add_mutually_exclusive_group()
    args.add_argument("--results", type=Path)
    args.add_argument("--input-digest", action="store_true")
    parsed = parser.parse_args()
    try:
        if parsed.input_digest:
            print(input_digest())
        else:
            check_tunnel(parsed.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Tunnel validation failed: {error}\n")
