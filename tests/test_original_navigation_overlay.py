from collections import deque
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class OriginalNavigationOverlay(unittest.TestCase):
    def test_bounded_trace_and_display_only_controls(self):
        path = ROOT / "fixtures/original-navigation-overlay/0.1.0/cases.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(record["scope"], "original_city_transient_navigation_display_not_product_or_mission")
        self.assertEqual(record["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(record["initial_state"], "estimator_already_initialized_from_observations")
        self.assertEqual(record["limits"], {"capacity": 600, "trail_interval_ms": 100, "imu_interval_ms": 10})
        window, hidden, reload = record["cases"]
        self.assertEqual([row["id"] for row in record["cases"]], ["chronological-window",
            "hide-trace-without-stopping-sensors", "reload-career-without-replaying-trace"])
        self.assertEqual(window["physical_duration_ms"], 65000)
        step = record["limits"]["trail_interval_ms"]
        points = deque(range(step, window["physical_duration_ms"] + 1, step), maxlen=600)
        self.assertEqual((len(points), points[0], points[-1]), (window["retained_points"],
            window["first_retained_ms"], window["last_retained_ms"]))
        self.assertEqual((len(points), points[0], points[-1]), (600, 5100, 65000))
        self.assertFalse(hidden["overlay_visible"])
        self.assertEqual(hidden["displayed_points"], 0)
        self.assertEqual(len(points), hidden["retained_points_before"])
        self.assertEqual(hidden["physical_duration_ms"], 100)
        self.assertEqual(hidden["new_imu_epochs"], hidden["physical_duration_ms"] // record["limits"]["imu_interval_ms"])
        self.assertEqual(hidden["new_trail_samples"], hidden["physical_duration_ms"] // step)
        points.append(points[-1] + step)
        self.assertEqual((len(points), points[0], points[-1]), (hidden["retained_points_after"], 5200, 65100))
        self.assertEqual(reload["retained_points_before"], len(points))
        self.assertEqual(reload["retained_points_after"], 0)
        self.assertEqual(reload["saved_acquisition_changes"], 0)
        self.assertTrue(reload["estimator_reinitialization_required"])
