"""Validate HIST-06 synthetic protected-batch and portal-stop probes."""
import argparse
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-06-custody/0.1.0"


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def reference_probe(mission, case):
    artifacts = case["artifacts"]
    unique_ids = {batch["id"] for batch in artifacts}
    require(len(unique_ids) == len(artifacts), f"{case['id']}: duplicate artifact ID")
    accepted_ids = set(case["machine_protected_batch_ids"]) & set(case["manifest_batch_ids"])
    batches = [batch for batch in artifacts
               if batch["id"] in accepted_ids and batch["contract"] == mission
               and batch["stage"] == "protected" and batch["lidar_slices"]]
    eligible = [slice_ for batch in batches for slice_ in batch["lidar_slices"]
                if slice_["tunnel_ranges"] and slice_["rack_calibrated"]]
    ticks = sorted(slice_["tick"] for slice_ in eligible)
    require(len(ticks) == len(set(ticks)), f"{case['id']}: duplicate fixture slice tick")
    portals = sorted({slice_["zupt_portal"] for slice_ in eligible if slice_["zupt_portal"] is not None})
    return {
        "protected_lidar_batch_ids": sorted(batch["id"] for batch in batches),
        "eligible_slice_ticks": ticks,
        "distinct_zupt_portals": portals,
        "format_valid": bool(eligible) if batches else None,
        "portal_stops_passed": portals == [0, 1] if batches else None,
    }


def check_tunnel_custody(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "probes")
    cases = inputs["cases"]
    require(len({case["id"] for case in cases}) == len(cases), "Duplicate custody case IDs")
    compare(expected, {case["id"]: reference_probe(inputs["mission"], case) for case in cases},
            "analytical custody checks")
    if result_path is None:
        print(f"{inputs['suite']}: {len(cases)} custody cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Custody input digest mismatch")
    compare(expected, evidence["probes"], "protected batches and ZUPT probes")
    print(f"{evidence['implementation']} {evidence['revision']}: {len(cases)} custody probes passed")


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
            check_tunnel_custody(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Tunnel custody validation failed: {error}\n")
