import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-skill-tree/0.1.0/cases.json"
TRACKS = {
    "DefensiveDriving": "skill.defensive_driving.impact_fine_reduction",
    "Navigation": "skill.navigation.autonomy_efficiency",
    "Calibration": "skill.calibration.fee_reduction",
    "Processing": "skill.processing.time_reduction",
    "Negotiation": "skill.negotiation.service_discount",
    "NightShift": "skill.night_shift.night_stamina_bonus",
}


def inspect_request(xp, ranks, track):
    earned = max(0, xp) // 500
    spent = sum(ranks.values())
    available = max(0, earned - spent)
    current = ranks[track]
    reason = None
    if current >= 3:
        reason = "progression.error.track_maxed"
    elif available <= 0:
        reason = "progression.error.insufficient_skill_points"
    return {
        "earned": earned, "spent": spent, "available": available,
        "success": reason is None,
        "new_rank": current + int(reason is None),
        "reason_key": reason,
    }


class OriginalSkillTreeReferenceTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_exact_original_tracks_and_budget(self):
        d = self.data
        self.assertEqual(d["scope"], "original_core_skill_budget_reference_only")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["xp_per_skill_point"], 500)
        self.assertEqual(d["max_rank"], 3)
        self.assertEqual(d["benefit_per_rank"], .1)
        self.assertEqual(d["non_scientific_guarantee_key"], "skill.guarantee.no_qc_mutation")
        self.assertEqual([(t["id"], t["effect_key"]) for t in d["tracks"]], list(TRACKS.items()))
        ids = set()
        for case in d["cases"]:
            with self.subTest(case=case["id"]):
                self.assertNotIn(case["id"], ids)
                ids.add(case["id"])
                self.assertEqual(set(case["ranks"]), set(TRACKS))
                self.assertTrue(all(type(r) is int and 0 <= r <= 3 for r in case["ranks"].values()))
                before = dict(case["ranks"])
                outcome = inspect_request(case["total_xp"], case["ranks"], case["request_track"])
                self.assertEqual(outcome, case["expected"])
                self.assertEqual(case["ranks"], before)
                if outcome["success"]:
                    self.assertLess(outcome["new_rank"] - 1, 3)
                    self.assertGreater(outcome["available"], 0)
        self.assertEqual(len(ids), 14)

    def test_original_seven_point_sequence_and_report_guard(self):
        seq = self.data["original_test_sequence"]
        self.assertEqual(seq["total_xp"], 3500)
        self.assertEqual(seq["requests"], list(TRACKS) + ["DefensiveDriving"])
        ranks = dict.fromkeys(TRACKS, 0)
        for track in seq["requests"]:
            outcome = inspect_request(seq["total_xp"], ranks, track)
            self.assertTrue(outcome["success"])
            ranks[track] = outcome["new_rank"]
        self.assertEqual(ranks, seq["final_ranks"])
        result = inspect_request(seq["total_xp"], ranks, "Negotiation")
        for field in ("earned", "spent", "available"):
            self.assertEqual(result[field], seq[field])
        self.assertEqual((seq["earned"], seq["spent"], seq["available"]), (7, 7, 0))
        guard = self.data["quality_comparison"]
        self.assertEqual(guard["numeric_absolute_tolerance"], 1e-12)
        self.assertTrue(guard["ordered_metrics"])
        self.assertEqual(guard["compares"], [
            "passed", "unique_sample_count", "valid_sample_count", "matched_feature_count",
            "matched_checkpoint_count", "metrics_count", "metric_id", "metric_status",
            "metric_boolean_value", "metric_numeric_presence", "metric_numeric_value",
        ])
        self.assertNotIn("reward", self.data)
        self.assertIn("original-skill-tree/0.1.0/cases.json", (ROOT / "specs/original-fleet-quotes.md").read_text())
