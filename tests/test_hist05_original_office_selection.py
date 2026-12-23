import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-office-selection/0.1.0/cases.json"


def select(source):
    batches = sorted(
        [row for row in source["artifacts"] if row["stage"] == "Protected"
         and row["contract_id"] == source["contract_id"] and row["manifest_member"] and row["machine_protected"]],
        key=lambda row: (row["registered_at_s"], row["batch_id"]),
    )
    samples = [sample for batch in batches for sample in batch["samples"]]
    if source["prune_rejected"] and any(row["quality_pass"] for row in samples):
        samples = [row for row in samples if row["quality_pass"]]
    selected = list(dict.fromkeys(row["sample_id"] for row in samples))
    return {
        "status": "ready_for_recipe" if selected else "upload_first",
        "batch_ids": [row["batch_id"] for row in batches],
        "selected_sample_ids": selected,
    }


class OriginalOfficeSelectionTest(unittest.TestCase):
    def test_all_cases(self):
        cases = json.loads(FIXTURE.read_text())["cases"]
        self.assertEqual(len(cases), 6)
        for case in cases:
            with self.subTest(case=case["case"]):
                self.assertEqual(select(case["input"]), case["expected"])

    def test_all_failed_retained_and_pending_ignored(self):
        cases = {c["case"]: c["input"] for c in json.loads(FIXTURE.read_text())["cases"]}
        self.assertEqual(select(cases["all_fail_prune_retains"])["selected_sample_ids"], ["x", "y"])
        self.assertEqual(select(cases["pending_quality_does_not_enable_prune"])["selected_sample_ids"], ["a"])
