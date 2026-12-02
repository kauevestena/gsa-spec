#!/usr/bin/env python3
"""Validate the GSA package and compare a submitted engine result."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import sys

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
INPUT_PATHS = (
    "fixtures/inputs.json",
    "content/profile.json",
    "content/mission.json",
    "content/evaluation.json",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def finite_float(raw):
    value = float(raw)
    require(math.isfinite(value), f"Non-finite JSON value {raw}")
    return value


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object,
                          parse_float=finite_float, parse_constant=finite_float)
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error


def validate(schemas, name, path):
    document = read_json(path)
    errors = list(schemas[name].iter_errors(document))
    if errors:
        error = errors[0]
        while error.context:
            error = max(error.context, key=lambda item: len(item.absolute_path))
        raise ValueError(f"{path} {error.json_path}: {error.message}")
    return document


def compare(expected, actual, path, field=""):
    if isinstance(expected, dict):
        require(isinstance(actual, dict), f"{path}: expected object")
        missing = expected.keys() - actual.keys()
        extra = actual.keys() - expected.keys()
        require(not (missing or extra), f"{path}: missing {sorted(missing)}, extra {sorted(extra)}")
        for key, value in expected.items():
            compare(value, actual[key], f"{path}.{key}", key)
    elif isinstance(expected, list):
        require(isinstance(actual, list) and len(actual) == len(expected), f"{path}: array shape mismatch")
        for index, value in enumerate(expected):
            compare(value, actual[index], f"{path}[{index}]", field)
    elif isinstance(expected, float):
        tolerance = 1e-6 if field.endswith("_m") else 1e-8
        require(type(actual) in (int, float) and abs(actual - expected) <= tolerance,
                f"{path}: expected {expected} ± {tolerance}, got {actual!r}")
    else:
        require(type(expected) is type(actual) and expected == actual,
                f"{path}: expected {expected!r}, got {actual!r}")


def check_links():
    for path in ROOT.rglob("*.md"):
        body = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^ )]+)\)", body):
            if "://" not in target and not target.startswith("#"):
                require((path.parent / target.split("#")[0]).is_file(),
                        f"{path.relative_to(ROOT)}: broken link {target}")


def input_digest():
    components = (sha256((ROOT / path).read_bytes()).digest() for path in INPUT_PATHS)
    return sha256(b"".join(components)).hexdigest()


def check_package(schemas):
    profile = validate(schemas, "profile", ROOT / "content/profile.json")
    mission = validate(schemas, "mission", ROOT / "content/mission.json")
    evaluation = validate(schemas, "evaluation", ROOT / "content/evaluation.json")
    observations = validate(schemas, "observations", ROOT / "content/observations.example.json")
    inputs = validate(schemas, "fixture-input", ROOT / "fixtures/inputs.json")
    expected = validate(schemas, "results", ROOT / "fixtures/expected.json")
    check_links()
    require(inputs["spec_version"] == expected["spec_version"], "Fixture version mismatch")
    require("implementation" not in expected, "Expected fixtures are not submitted evidence")
    require(profile["unavailable_below"] < profile["float_min_openness"] < profile["fix_min_openness"],
            "Profile thresholds must be strictly increasing")
    require(profile["fix_sigma_m"] < profile["float_sigma_m"] < profile["autonomous_sigma_m"],
            "Profile sigma must improve in each corrected regime")
    require(mission["profile_id"] == observations["profile_id"] == profile["id"], "Profile ID mismatch")
    require(mission["datum_id"] == observations["datum_id"] == evaluation["datum_id"], "Datum ID mismatch")
    require(evaluation["mission_id"] == mission["id"], "Evaluation mission ID mismatch")
    marks = mission["checkpoint_ids"]
    ref_ids = [entry["mark_id"] for entry in evaluation["references"]]
    require(len(ref_ids) == len(marks) and set(ref_ids) == set(marks), "Checkpoint references mismatch")
    require(mission["base_mark_id"] not in marks, "Known base cannot be a checkpoint")
    require(set(mission["exposed_checkpoint_ids"]) <= set(marks), "Unknown exposed checkpoint")
    require(mission["id"] != mission["unlock_id"] and not mission["prerequisites"],
            "The prototype entry mission requires no prerequisites and unlocks a successor")
    ids = [item["id"] for item in inputs["cases"]]
    require(len(ids) == len(set(ids)) and set(ids) == expected["cases"].keys(),
            "Case IDs must be unique and match expected outputs")
    for item in inputs["cases"]:
        label, data = item["id"], item["input"]
        require(set(item["probes"]) == expected["cases"][label].keys(), f"{label}: probes mismatch")
        require(data.get("mission_id", mission["id"]) == mission["id"], f"{label}: unknown mission")
        require(data.get("profile_id", profile["id"]) == profile["id"], f"{label}: unknown profile")
        epochs = data.get("epochs", data.get("events", []))
        ticks = [entry["tick"] for entry in epochs]
        require(ticks == sorted(set(ticks)), f"{label}: ticks must be strictly increasing")
        if item["kind"] == "mission_trace":
            probes = [entry["probe"] for entry in epochs if entry["probe"] is not None]
            require(probes == item["probes"], f"{label}: mission trace probes mismatch")
            for entry in epochs:
                args = entry["data"]
                if entry["op"] == "begin_shot":
                    require(set(args) == {"mark_id"} and args["mark_id"] in marks,
                            f"{label}: invalid mark in shot event")
                elif entry["op"] == "finish_shot":
                    require(set(args) == {"shot_id", "east_observation_error_m"}
                            and isinstance(args["shot_id"], str)
                            and type(args["east_observation_error_m"]) in (int, float),
                            f"{label}: invalid finish_shot data")
                else:
                    require(not args, f"{label}: unexpected event data for {entry['op']}")
    return inputs, expected


def check_results(schemas, path, inputs, expected):
    result = validate(schemas, "results", path)
    require("implementation" in result, "Provide adapter evidence with implementation metadata")
    require(result["spec_version"] == inputs["spec_version"], "Result spec version mismatch")
    require(result["input_sha256"] == input_digest(), "Result input digest mismatch")
    required = {item["id"] for item in inputs["cases"] if item["gate"] == "required"}
    entries = result["cases"]
    missing = required - entries.keys()
    unknown = entries.keys() - expected["cases"].keys()
    require(not (missing or unknown), f"Missing cases {sorted(missing)}, unknown cases {sorted(unknown)}")
    for case_id, actual in entries.items():
        compare(expected["cases"][case_id], actual, case_id)
    print(f"{result['implementation']} at {result['revision']}: {len(entries)} cases passed")


def main():
    parser = ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--results", type=Path)
    options.add_argument("--input-digest", action="store_true")
    args = parser.parse_args()
    try:
        schemas = {}
        for schema_file in sorted((ROOT / "schemas").glob("*.schema.json")):
            schema = read_json(schema_file)
            Draft202012Validator.check_schema(schema)
            schemas[schema_file.name.removesuffix(".schema.json")] = Draft202012Validator(schema)
        inputs, expected = check_package(schemas)
        if args.results:
            check_results(schemas, args.results, inputs, expected)
        elif args.input_digest:
            print(input_digest())
        else:
            print(f"Package valid: {len(schemas)} schemas, {len(inputs['cases'])} fixture cases")
    except (ValueError, OSError) as error:
        parser.exit(1, f"Validation failed: {error}\n")


if __name__ == "__main__":
    main()
