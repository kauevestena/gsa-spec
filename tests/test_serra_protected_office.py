import json
import math
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/hist-09-protected-office/0.1.0"
RECOLLECT = "city.boundary.recollect"
UNCONFIRMED = "city.boundary.unconfirmed"


def office_review(fixture, case):
    receipt = set(case["receipted_batch_ids"])
    eligible = [
        batch for batch in case["protected_batches"]
        if batch["contract"] == case["active_contract"]
        and batch["batch_id"] in receipt and fixture["shot_sets"][batch["shot_set"]]
    ]
    if not eligible:
        return {"id": case["id"], "reviewed": False, "feedback_key": "city.office.upload_first"}
    shots = [shot for batch in eligible for shot in fixture["shot_sets"][batch["shot_set"]]]
    last = {}
    for shot in shots:
        key = shot["site_id"], shot["station"]
        if key not in last or shot["physics_tick"] > last[key]["physics_tick"]:
            last[key] = shot
    pairs, resolved, displaced = 0, 0, 0
    repeat_values, gaps = [], []
    for row in fixture["references"]:
        key = row["id"]
        a, b = [last.get((key, station)) for station in ("A", "B")]
        moved = False
        reason = RECOLLECT
        if a is not None and b is not None:
            pairs += 1
            av, bv = a["observed_enu_m"], b["observed_enu_m"]
            repeat = math.dist(av, bv)
            repeat_values.append(repeat)
            if repeat <= 0.08:
                resolved += 1
                mean = [(x + y) / 2 for x, y in zip(av, bv, strict=True)]
                horizontal = math.dist(mean[:2], row["published_prism_enu_m"][:2])
                moved = horizontal >= 1.50
                displaced += int(moved)
                reason = UNCONFIRMED
        if not moved:
            gaps.append({"site_id": key, "reason_key": reason})
    required = len(fixture["references"])
    status = "insufficient_data" if pairs < required else ("passed" if resolved == required else "failed")
    failures = ([] if status == "passed" else [RECOLLECT]) + ([] if displaced == required else [UNCONFIRMED])
    return {"id": case["id"], "reviewed": True, "protected_shots_reviewed": len(shots),
            "paired_marks": pairs, "resolved_marks": resolved, "displaced_marks": displaced,
            "maximum_repeat_m": round(max(repeat_values), 12) if repeat_values else None,
            "repeat_status": status, "quality_passed": not failures,
            "failure_keys": failures, "recollect": gaps}


class SerraProtectedOfficeTest(unittest.TestCase):
    def test_original_protected_six_mark_checks(self):
        fixture = json.loads((FIXTURE / "inputs.json").read_text())
        expected = json.loads((FIXTURE / "expected.json").read_text())
        layout = json.loads((ROOT / "fixtures/hist-09-original-layout/0.1.0/layout.json").read_text())
        self.assertEqual(fixture["references"], [
            {k: row[k] for k in ("id", "published_prism_enu_m")} for row in layout["sites"]
        ])
        self.assertEqual(len(fixture["references"]), 6)
        saved = json.dumps(fixture, sort_keys=True)
        self.assertEqual([office_review(fixture, case) for case in fixture["cases"]], expected["results"])
        self.assertEqual(json.dumps(fixture, sort_keys=True), saved)
        for case, want in zip(fixture["cases"], expected["results"], strict=True):
            with self.subTest(case=case["id"]):
                reordered = dict(case, protected_batches=list(reversed(case["protected_batches"])))
                self.assertEqual(office_review(fixture, reordered), want)
