"""Original city photo-only offload: state, range and protected transfer."""
import json
import math
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-photo-offload/0.1.0/cases.json"


class BusPhotoOffload(unittest.TestCase):
    def test_original_upload_guards_and_resources(self):
        d = json.loads(FIXTURE.read_text())
        self.assertEqual(d["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["horizontal_radius_m"], 10)
        classes = {"office_entry", "unload_point", "wifi_hotspot"}
        ids = {"office_entry", "unload_point", "unload_point_north"}
        self.assertEqual(set(d["allowed_classes"]), classes)
        self.assertEqual(set(d["allowed_ids"]), ids)
        self.assertEqual(len(d["cases"]), 13)
        self.assertEqual(len({r["id"] for r in d["cases"]}), 13)
        for r in d["cases"]:
            with self.subTest(case=r["id"]):
                e,n,_ = r["position_enu"]
                nearby = any(
                    (a["object_class"] in classes or a["object_id"] in ids)
                    and math.hypot(e-a["position_enu"][0], n-a["position_enu"][1]) <= 10
                    for a in r["anchors"]
                )
                if not r["active_contract"] or not nearby:
                    result = "upload_location"
                elif not r["pending_sample_ids"]:
                    result = "nothing_to_upload"
                elif r["state_after_clock"] == "Expirado":
                    result = "expired"
                elif r["state_after_clock"] not in {"Aceito", "Coletando", "Retrabalho"}:
                    result = "processing_failed"
                elif r["custody_result"] not in {"Executed", "IdempotentNoOp"}:
                    result = "upload_failed"
                else:
                    result = "uploaded"
                success = result == "uploaded"
                actual = {
                    "result": result,
                    "pending_sample_ids": [] if success else r["pending_sample_ids"],
                    "protected_sample_ids": r["protected_sample_ids"] + (r["pending_sample_ids"] if success else []),
                    "storage_units_used": 0 if success else r["storage_units_used"],
                    "remaining_autonomy_s": r["remaining_autonomy_s"],
                    "gimbalina_fled": r["gimbalina_has_fled_to_safety"] if success else r["gimbalina_fled"],
                    "pending_transfer_completed": success,
                }
                self.assertEqual(actual, r["expected"])


if __name__ == "__main__":
    unittest.main()
