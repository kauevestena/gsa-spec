import hashlib
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-05-original-photo-recovery/0.1.0/cases.json"


def evaluate(source):
    e = dict(source["entry"])
    m = source["manifest"]
    retained = m is not None
    lost = 0
    if source["action"] == "recover":
        retained = (m is not None and m["id"] == e["id"] and m["sha256"] == e["payload_sha256"]
                    and hashlib.sha256(e["payload_text"].encode("utf-8")).hexdigest() == e["payload_sha256"])
        e["staged_chunk_text"] = None
        if retained:
            e["stage"] = "Protected"
            if e["protected_at_s"] is None:
                e["protected_at_s"] = m["committed_at_s"]
        elif e["stage"] != "Lost":
            e.update(stage="Buffered", offload_started_s=None, protected_at_s=None)
    elif source["action"] == "vehicle_loss" and e["stage"] in ("Buffered", "Offloading") and not retained:
        e.update(stage="Lost", lost_at_s=source["event_time_s"], staged_chunk_text=None)
        lost = 1
    return {
        "stage": e["stage"], "manifest_retained": retained, "protected_at_s": e["protected_at_s"],
        "offload_started_s": e["offload_started_s"], "lost_at_s": e["lost_at_s"],
        "staged_chunk_present": e["staged_chunk_text"] is not None, "lost_count": lost,
    }


class PhotoRecoveryTest(unittest.TestCase):
    def test_all_cases(self):
        cases = json.loads(FIXTURE.read_text())["cases"]
        self.assertEqual(len(cases), 13)
        for case in cases:
            with self.subTest(case=case["case"]):
                self.assertEqual(evaluate(case["input"]), case["expected"])

    def test_actual_utf8_digest_check(self):
        cases = {c["case"]: c for c in json.loads(FIXTURE.read_text())["cases"]}
        valid = cases["committed_after_crash"]["input"]
        corrupt = cases["payload_corrupted_after_commit"]["input"]
        self.assertEqual(valid["entry"]["payload_sha256"], corrupt["entry"]["payload_sha256"])
        self.assertNotEqual(valid["entry"]["payload_text"], corrupt["entry"]["payload_text"])
        self.assertTrue(evaluate(valid)["manifest_retained"])
        self.assertFalse(evaluate(corrupt)["manifest_retained"])
