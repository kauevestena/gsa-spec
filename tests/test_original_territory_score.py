import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACE = ROOT / "fixtures/original-territory-score/0.1.0/trace.json"


class OriginalTerritoryScore(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(TRACE.read_text(encoding="utf-8"))

    def test_scope_and_pinned_original(self):
        t = self.data
        self.assertEqual(t["scope"], "original_score_and_idle_state_only")
        self.assertEqual(t["source"], {
            "revision": "1f7aa32c804eb4b7e59c6071059f27b480e4560a7b",
            "path": "src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs",
            "blob": "5541f92d766a5f6a7485dcb22b16a40527af2a10",
            "method": "TerritoryAttentionTracker.Step",
        })
        self.assertEqual(t["zones"], ["zone_old_center_ring", "zone_old_center_marco"])
        self.assertEqual(t["rates"], {
            "active_points_per_second": 1, "decay_points_per_second": 2,
            "idle_threshold_seconds": 10, "minimum_score": 0, "maximum_score": 100,
        })
        self.assertIn("original-territory-score/0.1.0/trace.json",
                      (ROOT / "specs/gameplay.md").read_text(encoding="utf-8"))

    def test_original_sample_order_and_exact_score_witnesses(self):
        t = self.data
        self.assertEqual(len(t["steps"]), 17)
        scores, idle = [0, 0], [0, 0]
        # Extract only the score and idle-clock projection, not events.
        for row in t["steps"]:
            dt = row["dt_s"]
            self.assertGreater(dt, 0)
            self.assertGreaterEqual(row["gain_multiplier"], 0)
            self.assertLessEqual(row["gain_multiplier"], 1)
            for i, zone in enumerate(t["zones"]):
                if zone != row["zone"]:
                    scores[i], idle[i] = max(0, scores[i] - 2 * dt), 0
                elif row["suppressed"]:
                    scores[i] = max(0, scores[i] - 2 * dt)
                elif row["active_capture"]:
                    idle[i] = 0
                    scores[i] = min(100, scores[i] + dt * row["gain_multiplier"])
                else:
                    idle[i] += dt
                    if idle[i] >= 10:
                        scores[i] = max(0, scores[i] - 2 * dt)
            self.assertEqual(row["expected"], {"scores": scores, "idle_s": idle})
        self.assertEqual([row["expected"]["scores"] for row in t["steps"]], [
            [20, 0], [20, 0], [19.5, 0], [17.5, 0], [19.5, 0],
            [19.5, 0], [15.5, 0], [1.5, 0], [21.5, 0], [11.5, 5],
            [11.5, 3], [7.5, 0], [100, 0], [98, 0], [100, 0],
            [100, 0], [0, 0],
        ])
