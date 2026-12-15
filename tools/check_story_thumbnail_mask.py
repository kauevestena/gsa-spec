"""Check exact RGB8 masking of explicitly authorized synthetic regions."""
import argparse
from hashlib import sha256
from math import ceil, floor, isfinite
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

from check import ROOT, compare, read_json, require

PACKAGE = ROOT / "fixtures/hist-01-authorized-thumbnail-mask/0.1.0"
MASK_RGB = bytes((32, 32, 32))


def input_digest():
    return sha256((PACKAGE / "inputs.json").read_bytes()).hexdigest()


def raw_thumbnail(inputs):
    width, height = inputs["thumbnail_px"]
    return bytes(inputs["raw_rgb"]) * (width * height)


def authorized_thumbnail(inputs, source):
    width, height = inputs["thumbnail_px"]
    image_width, image_height = inputs["image_px"]
    sx, sy = width / image_width, height / image_height
    derived = bytearray(source)
    for u0, v0, u1, v1 in inputs["authorized_regions_uv"]:
        require(all(map(isfinite, (u0, v0, u1, v1))) and u0 <= u1 and v0 <= v1,
                "Authorized rectangle must be finite and ordered")
        x0, x1 = [min(width - 1, max(0, x)) for x in (floor(u0 * sx), ceil(u1 * sx))]
        y0, y1 = [min(height - 1, max(0, y)) for y in (floor(v0 * sy), ceil(v1 * sy))]
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                offset = 3 * (y * width + x)
                derived[offset:offset + 3] = MASK_RGB
    return bytes(derived)


def describe_pass(inputs, source):
    before = bytes(source)
    derived = authorized_thumbnail(inputs, source)
    require(before == bytes(source), "Masking mutated the source RGB")
    return {
        "source_sha256": sha256(source).hexdigest(),
        "derived_sha256": sha256(derived).hexdigest(),
        "changed_pixel_indices": [i // 3 for i in range(0, len(before), 3)
                                  if before[i:i + 3] != derived[i:i + 3]],
    }


def check_story_thumbnail_mask(result_path=None):
    schema = read_json(PACKAGE / "schema.json")
    Draft202012Validator.check_schema(schema)

    def validated(path, kind):
        data = read_json(path)
        Draft202012Validator({"$defs": schema["$defs"], "$ref": f"#/$defs/{kind}"}).validate(data)
        return data

    inputs = validated(PACKAGE / "inputs.json", "inputs")
    expected = validated(PACKAGE / "expected.json", "run")
    source = bytearray(raw_thumbnail(inputs))
    compare([expected, expected], [describe_pass(inputs, source), describe_pass(inputs, source)],
            "analytical masking and replay")
    if result_path is not None:
        evidence = validated(result_path, "evidence")
        require(evidence["input_sha256"] == input_digest(), "Thumbnail mask input digest mismatch")
        compare([expected, expected], evidence["runs"], "thumbnail mask adapter evidence")
    print(f"{inputs['suite']}: exact {len(expected['changed_pixel_indices'])}-pixel mask and unchanged source on replay")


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
            check_story_thumbnail_mask(args.results)
    except (ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Story thumbnail mask validation failed: {error}\n")
