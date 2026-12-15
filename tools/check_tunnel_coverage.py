"""Validate HIST-06 synthetic coverage, density and recollection probes."""
import argparse
from hashlib import sha256
from math import isfinite
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-06-coverage-qc/0.1.0"
COVERAGE_MINIMUM = 0.90
DENSITY_MINIMUM = 5.0
GATE_ROUNDOFF = 1e-12


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def reference_probe(surface_id, cells, counts):
    # Counts and clipped areas are inputs, not outputs of a rasterizer or raycast.
    gaps = {}
    for cell, count in zip(cells, counts, strict=True):
        if count == 0 or count / cell["area_m2"] + GATE_ROUNDOFF < DENSITY_MINIMUM:
            gap_id = f"{surface_id}:c_{cell['east_index']}_{cell['north_index']}"
            gaps[gap_id] = {"center_enu_m": cell["center_enu_m"]}
    count = sum(counts)
    coverage = (len(cells) - len(gaps)) / len(cells)
    density = count / sum(cell["area_m2"] for cell in cells)
    return {
        "coverage_fraction": coverage,
        "coverage_passed": count > 0 and coverage + GATE_ROUNDOFF >= COVERAGE_MINIMUM,
        "mean_density_pts_per_m2": density,
        "density_passed": count > 0 and density + GATE_ROUNDOFF >= DENSITY_MINIMUM,
        "recollection_areas": gaps,
    }


def check_tunnel_coverage(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "probes")
    cells = inputs["full_cells"]
    clipped = inputs["clipped_last_cell"]
    indices = [(c["east_index"], c["north_index"]) for c in cells]
    require(len(set(indices)) == len(indices), "Duplicate coverage cell indices")
    require((clipped["east_index"], clipped["north_index"]) == indices[-1],
            "Clipped cell must retain the last full cell's indices")
    require(all(isfinite(c["area_m2"]) and all(map(isfinite, c["center_enu_m"])) for c in [*cells, clipped]),
            "Coverage cells need finite areas and centroids")
    cases = inputs["cases"]
    require(len({case["id"] for case in cases}) == len(cases), "Duplicate coverage case IDs")
    supports = {"full": cells, "east-clipped": [*cells[:-1], clipped]}
    compare(expected, {
        case["id"]: reference_probe(inputs["surface_id"], supports[case["support"]], case["distinct_valid_counts"])
        for case in cases
    }, "analytical coverage checks")
    if result_path is None:
        print(f"{inputs['suite']}: {len(cases)} coverage cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Coverage input digest mismatch")
    compare(expected, evidence["probes"], "coverage and recollection probes")
    print(f"{evidence['implementation']} {evidence['revision']}: {len(cases)} coverage probes passed")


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
            check_tunnel_coverage(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Tunnel coverage validation failed: {error}\n")
