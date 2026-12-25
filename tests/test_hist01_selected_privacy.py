"""Prepared selected-record privacy and internal format gates; no raster or settlement."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

FIXTURE = json.loads((Path(__file__).resolve().parents[1] /
                      "fixtures/hist-01-selected-privacy/0.1.0/cases.json").read_text())
FACADES = {f"facade_{i:02}" for i in range(1, 21)}
CELLS = {f"coverage/{facade}/{col}/0" for facade in FACADES for col in range(4)}


def source_for(case):
    source = deepcopy(FIXTURE["protected"])
    if case.get("all_rejected"):
        for record in source:
            record.update(valid=False, facades=[], cells=[])
    for record in source:
        record.update(case["overrides"].get(record["id"], {}))
    return source


def evaluate(source, recipe, submission):
    # Distinct protected ID order is stable. The first matching record is retained.
    records = {}
    for record in source:
        records.setdefault(record["id"], record)
    valid = [r for r in records.values() if r["valid"]]
    selection = valid if recipe == "prune-rejected" and valid else list(records.values())
    assert selection
    usable = [r for r in selection if r["valid"]]
    covered = {c for r in usable for c in r["cells"]} & CELLS
    observed = {f for r in usable for f in r["facades"]} & FACADES
    privacy = all(all(m["applied"] for m in r["masks"]) and
                  set(r["privacy_required_targets"]) <= {m["target"] for m in r["masks"] if m["applied"]}
                  for r in selection)
    fmt = (submission["schema_version"] == 1 and submission["delivery_format"] == "gsa_bundle_v1"
           and not submission["full_texture_persisted"] and not submission["corrupt_sample_errors"]
           and all(not r["full_texture_persisted"] and not r["thumbnail_full_texture_persisted"]
                   for r in selection))
    return {
        "selected_photo_ids": [r["id"] for r in selection],
        "valid_photo_count": len(usable), "reviewed_photo_count": len(selection),
        "coverage_cells": len(covered), "required_facade_count": len(observed),
        "area_passed": len(covered) >= 72, "all_facades_passed": observed == FACADES,
        "valid_fraction_passed": 5 * len(usable) >= 4 * len(selection),
        "privacy_redacted": privacy, "format_valid": fmt,
    }


class SelectedPrivacyTests(unittest.TestCase):
    def test_original_prepared_selection_cases(self):
        frozen = deepcopy(FIXTURE)
        self.assertEqual(len(FIXTURE["protected"]), 26)
        self.assertEqual(len(FIXTURE["cases"]), 6)
        for case in FIXTURE["cases"]:
            source = source_for(case)
            before = deepcopy(source)
            for recipe, expected in case["expected"].items():
                with self.subTest(case=case["id"], recipe=recipe):
                    self.assertEqual(evaluate(source, recipe, FIXTURE["source_format"]), expected)
                    self.assertEqual(source, before)
            self.assertEqual(FIXTURE, frozen)

    def test_privacy_and_format_do_not_follow_quality(self):
        cases = {c["id"]: c for c in FIXTURE["cases"]}
        good = evaluate(source_for(cases["rejected-unmasked"]), "prune-rejected", FIXTURE["source_format"])
        bad = evaluate(source_for(cases["retained-unmasked"]), "prune-rejected", FIXTURE["source_format"])
        self.assertEqual(good["selected_photo_ids"], bad["selected_photo_ids"])
        self.assertTrue(good["valid_fraction_passed"] and bad["valid_fraction_passed"])
        self.assertTrue(good["privacy_redacted"])
        self.assertFalse(bad["privacy_redacted"])
        rejected = evaluate(source_for(cases["all-rejected"]), "prune-rejected", FIXTURE["source_format"])
        self.assertEqual(rejected["reviewed_photo_count"], 26)
        self.assertFalse(rejected["valid_fraction_passed"] or rejected["privacy_redacted"])
        fmt = evaluate(source_for(cases["retained-format-failure"]), "prune-rejected", FIXTURE["source_format"])
        self.assertTrue(fmt["privacy_redacted"] and fmt["valid_fraction_passed"])
        self.assertFalse(fmt["format_valid"])
        self.assertNotIn("approved", fmt)

    def test_selection_distinct_and_format_submission_independent(self):
        source = source_for(FIXTURE["cases"][0])
        self.assertEqual(evaluate(source + [deepcopy(source[0])], "keep-all", FIXTURE["source_format"]),
                         evaluate(source, "keep-all", FIXTURE["source_format"]))
        altered = dict(FIXTURE["source_format"], schema_version=2)
        self.assertFalse(evaluate(source, "prune-rejected", altered)["format_valid"])


if __name__ == "__main__":
    unittest.main()
