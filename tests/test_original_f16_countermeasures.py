import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-f16-countermeasures/0.1.0/cases.json"


class OriginalF16CountermeasureReferenceTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text())
        self.assertEqual(self.data["scope"], "original_f16_nonviolent_attention_and_community_authorization_reference")
        self.assertEqual(self.data["source"]["revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")

    def test_attention_multiplier(self):
        self.assertEqual(self.data["constants"], {
            "escort_multiplier": .5, "disguise_multiplier": .5, "offpeak_multiplier": .5,
            "cumulative_floor": .25, "legitimate_community_id": "associacao_bairro",
        })
        seen = set()
        for c in self.data["attention_cases"]:
            with self.subTest(case=c["id"]):
                self.assertNotIn(c["id"], seen)
                seen.add(c["id"])
                suppress = c["calm_protection_active"] or c["community_authorization_active"]
                factor = 1.
                if c["escort_active"]:
                    factor *= .5
                if c["disguise_active"] and not c["disguise_broken"]:
                    factor *= .5
                if c["offpeak_active"]:
                    factor *= .5
                self.assertEqual(c["expected"], {
                    "attention_gain_multiplier": 0. if suppress else max(.25, factor),
                    "suppress_threats": suppress,
                })
        self.assertEqual(len(seen), 19)

    def test_legitimate_counterpart_and_prepared_service(self):
        seen = set()
        for c in self.data["authorization_cases"]:
            with self.subTest(case=c["id"]):
                self.assertNotIn(c["id"], seen)
                seen.add(c["id"])
                ok = service = False
                if c["counterpart_id"] != "associacao_bairro":
                    reason = "authorization.error.bribery_not_allowed"
                elif c["negotiation_rank"] < c["required_hostility_rank"]:
                    reason = "authorization.error.negotiation_skill_insufficient"
                elif c["calm_protection_active"]:
                    ok, reason = True, "calm.zero_fee"
                else:
                    service = True
                    ok = c["prepared_service_succeeded"]
                    reason = ("authorization.community_granted" if ok else
                              c["prepared_service_rejection_reason"] or "ledger.error.insufficient_funds")
                self.assertEqual(c["expected"], {
                    "succeeded": ok, "community_authorization_granted": ok,
                    "reason_key": reason, "service_consulted": service,
                })
        self.assertEqual(len(seen), 9)
        self.assertIn("original-f16-countermeasures/0.1.0/cases.json",
                      (ROOT / "specs/original-f16-countermeasures.md").read_text())
