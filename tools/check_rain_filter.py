"""Validate HIST-08 synthetic rain-filter processing and optional adapter evidence."""
import argparse
from hashlib import sha256
from math import isfinite
from pathlib import Path
from struct import pack, unpack

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-08-rain-filter/0.1.0"
MAX_DISTANCE_SQUARED_M2 = 0.45 * 0.45 + 1e-12
MIN_NEIGHBORS = 2


def binary32(value):
    return unpack(">f", pack(">f", value))[0]


MIN_INTENSITY = binary32(0.24)


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def protected_input(uploads, case):
    require(case["upload"] in uploads, f"{case['id']}: unknown protected upload")
    points = uploads[case["upload"]]
    if case["variant"] == "reverse":
        return list(reversed(points))
    if case["variant"] == "invert-hidden-labels":
        return [dict(p, hidden_rain=not p["hidden_rain"]) for p in points]
    return points


def process_review(raw, recipe, clip):
    def has_support(i, point):
        if binary32(point["intensity"]) < MIN_INTENSITY:
            return False
        p = point["position_enu_m"]
        # The small synthetic oracle uses exact exhaustive search, not the original grid.
        return sum(i != j and sum((a - b) ** 2 for a, b in zip(p, q["position_enu_m"])) <= MAX_DISTANCE_SQUARED_M2
                   for j, q in enumerate(raw)) >= MIN_NEIGHBORS

    retained = raw if recipe == "unfiltered" else [p for i, p in enumerate(raw) if has_support(i, p)]
    derived = [
        p["id"] for p in retained
        if all(lo <= x <= hi for lo, x, hi in zip(clip["min_enu_m"], p["position_enu_m"], clip["max_enu_m"]))
    ]
    return {
        "recipe": recipe, "input_count": len(raw), "removed_by_recipe": len(raw) - len(retained),
        "retained_ids": [p["id"] for p in retained], "derived_ids": derived,
    }


def check_rain_filter(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "reviews")
    clip = inputs["synthetic_clip"]
    require(all(isfinite(a) and isfinite(b) and a <= b for a, b in zip(clip["min_enu_m"], clip["max_enu_m"])),
            "Invalid synthetic clip bounds")
    uploads = inputs["protected_uploads"]
    for id_, points in uploads.items():
        require(len({p["id"] for p in points}) == len(points), f"{id_}: duplicate return ID")
        require(all(isfinite(p["intensity"]) and all(map(isfinite, p["position_enu_m"])) for p in points),
                f"{id_}: return coordinates and intensity must be finite")
    cases = inputs["cases"]
    require(len({case["id"] for case in cases}) == len(cases), "Duplicate rain-filter case IDs")
    snapshots = {case["id"]: protected_input(uploads, case) for case in cases}
    compare(expected, {
        case["id"]: [process_review(snapshots[case["id"]], recipe, clip) for recipe in case["recipes"]]
        for case in cases
    }, "analytical rain-filter checks")
    count = sum(map(len, expected.values()))
    if result_path is None:
        print(f"{inputs['suite']}: {count} reviews in {len(cases)} cases validated")
        return
    evidence = validated(result_path, "evidence")
    require(evidence["input_sha256"] == input_digest(), "Rain-filter input digest mismatch")
    compare(expected, evidence["reviews"], "rain-filter reviews")
    def as_acquired(uploads):
        # Serializers may emit a shorter decimal for the same binary32 intensity.
        return {id_: [dict(p, intensity=binary32(p["intensity"])) for p in points]
                for id_, points in uploads.items()}

    require(as_acquired(evidence["protected_uploads_after"]) == as_acquired(snapshots),
            "Protected upload data or order changed")
    print(f"{evidence['implementation']} {evidence['revision']}: {count} rain-filter reviews passed")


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
            check_rain_filter(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Rain-filter validation failed: {error}\n")
