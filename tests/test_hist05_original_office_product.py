import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-office-product/0.1.0/cases.json"


def recipe_and_product(source):
    eligible = [b for b in source["artifacts"] if b["stage"] == "Protected"
                and b["contract_id"] == source["contract_id"]
                and b["manifest_member"] and b["machine_protected"]]
    registration_order = sorted(eligible, key=lambda b: (b["registered_at_s"], b["batch_id"]))
    rows = [s for b in registration_order for s in b["samples"]]
    prune = source["prune_rejected"] and any(s["quality_pass"] for s in rows)
    selected = list(dict.fromkeys(s["sample_id"] for s in rows if not prune or s["quality_pass"]))
    confirmation = {}
    if source["mode"] == "Technical" and source["privacy_masks_applied"]:
        for s in rows:
            if s["sample_id"] not in confirmation:
                targets = [f["target_id"] for f in s["observed_features"] if f["requires_privacy_review"]]
                targets += [m["target_id"] for m in s["privacy_masks"]]
                confirmation[s["sample_id"]] = list(dict.fromkeys(targets))
    product = {}
    for b in sorted(eligible, key=lambda b: (b["start_time_s"], b["batch_id"])):
        for s in b["samples"]:
            if s["sample_id"] in selected and s["sample_id"] not in product:
                product[s["sample_id"]] = {"batch_id": b["batch_id"], "sample_id": s["sample_id"]}
    return {"status": "ready_for_recipe" if rows else "upload_first",
            "batch_ids": [b["batch_id"] for b in registration_order],
            "selected_sample_ids": selected, "confirmed_masks_by_sample_id": confirmation,
            "product_samples": list(product.values())}


class OriginalOfficeProductTest(unittest.TestCase):
    def test_all_cases(self):
        cases = json.loads(FIXTURE.read_text())["cases"]
        self.assertEqual(len(cases), 5)
        for case in cases:
            with self.subTest(case=case["case"]):
                self.assertEqual(recipe_and_product(case["input"]), case["expected"])

    def test_distinct_orders_and_pruned_mask_metadata(self):
        case = json.loads(FIXTURE.read_text())["cases"][0]
        result = recipe_and_product(case["input"])
        self.assertEqual(result["confirmed_masks_by_sample_id"]["same"], ["face-a", "plate-a"])
        self.assertIn("fail-only", result["confirmed_masks_by_sample_id"])
        self.assertNotIn("fail-only", result["selected_sample_ids"])
        self.assertEqual(result["product_samples"][0], {"batch_id": "B", "sample_id": "same"})
