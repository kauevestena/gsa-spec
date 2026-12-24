import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/original-ppk-control-gate/0.1.0/cases.json"


class OriginalPpkControlGateTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text())
        self.assertEqual(self.data["scope"], "original_core_ppk_control_gate_reference_before_filter_update")
        self.assertEqual(self.data["source"]["revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")

    def test_prepared_gate(self):
        self.assertEqual(self.data["constants"], {
            "axis_standardized_residual_limit": 3, "mahalanobis_distance_limit": 3.76,
        })
        seen = set()
        for c in self.data["cases"]:
            with self.subTest(case=c["id"]):
                self.assertNotIn(c["id"], seen)
                seen.add(c["id"])
                checkpoint = c["is_checkpoint"] or c["point_id"] in c["reserved_ids"]
                outlier = False
                distance = 0.
                if checkpoint:
                    reason = "CQ_CHECKPOINT_FORBIDDEN_IN_ESTIMATION"
                else:
                    sigma = c["declared_sigma_m"]
                    self.assertTrue(math.isfinite(sigma) and sigma > 0)
                    p = c["prior_position_covariance_m2"]
                    r = c["residual_enu_m"]
                    s = [[p[i][j] + (sigma ** 2 if i == j else 0)
                          for j in range(3)] for i in range(3)]
                    # Independent Cholesky solve S=L L^T; ||L^-1 r|| is D.
                    l = [[0.0] * 3 for _ in range(3)]
                    for i in range(3):
                        for j in range(i + 1):
                            self.assertEqual(s[i][j], s[j][i])
                            v = s[i][j] - sum(l[i][k] * l[j][k] for k in range(j))
                            l[i][j] = math.sqrt(v) if i == j else v / l[j][j]
                    y = []
                    for i in range(3):
                        y.append((r[i] - sum(l[i][j] * y[j] for j in range(i))) / l[i][i])
                    distance = math.hypot(*y)
                    axis = any(abs(r[i]) / math.sqrt(s[i][i]) > 3 for i in range(3))
                    outlier = axis or distance > 3.76
                    reason = "CONTROL_OUTLIER_3SIGMA" if outlier else "CONTROL_APPLIED"
                expected = c["expected"]
                self.assertAlmostEqual(distance, expected["mahalanobis_distance"], places=10)
                self.assertEqual(checkpoint, expected["rejected_as_cq_checkpoint"])
                self.assertEqual(outlier, expected["flagged_as_outlier"])
                self.assertEqual(not checkpoint and not outlier, expected["applied"])
                self.assertEqual(reason, expected["reason_key"])
        self.assertEqual(len(seen), 13)

    def test_invalid_non_reserved_sigma(self):
        c = self.data["invalid_non_reserved_sigma"]
        self.assertFalse(c["is_checkpoint"])
        self.assertNotIn(c["point_id"], c["reserved_ids"])
        self.assertLessEqual(c["declared_sigma_m"], 0)
        self.assertEqual(c["expected"], "ArgumentOutOfRangeException_before_filter_update")
        self.assertIn("original-ppk-control-gate/0.1.0/cases.json",
                      (ROOT / "specs/original-ppk-control-gate.md").read_text())
