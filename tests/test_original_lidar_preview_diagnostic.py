import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class OriginalLidarPreviewDiagnostic(unittest.TestCase):
    def test_profile_rates_and_display_only_controls(self):
        path = ROOT / "fixtures/original-lidar-preview-diagnostic/0.1.0/profiles.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_city_display_preview_not_scientific_acquisition")
        self.assertEqual(data["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["display_capacity_points"], 18000)
        self.assertEqual([(p["platform"], p["profile"], p["grade"], p["nominal_primary_rays_s"],
                           p["scheduled_preview_primary_rays_s"]) for p in data["profiles"]], [
            ("kombi", "lidar-bench", 4, 1000, 1000), ("pickup", "lidar-l5", 5, 8000, 4000),
            ("van", "lidar-l6", 6, 16000, 4000),
        ])
        for profile in data["profiles"]:
            channels, step = profile["total_channels"], profile["preview_channel_step"]
            rays_per_channel = profile["azimuths_per_scan"] * profile["scan_hz"]
            preview_channels = (channels + step - 1) // step
            self.assertEqual(channels * rays_per_channel, profile["nominal_primary_rays_s"])
            self.assertEqual(preview_channels * rays_per_channel, profile["scheduled_preview_primary_rays_s"])
        self.assertEqual({pair["id"] for pair in data["witnesses"]}, {"hide-active-preview", "show-paused-preview"})
        for pair in data["witnesses"]:
            before, after = pair["before"], pair["after"]
            self.assertNotEqual(before["cloud_visible"], after["cloud_visible"])
            self.assertEqual(before["acquisition_enabled"], after["acquisition_enabled"])
            self.assertEqual(before["buffered_display_points"], after["buffered_display_points"])
            self.assertGreaterEqual(after["buffered_display_points"], 0)
            self.assertLessEqual(after["buffered_display_points"], data["display_capacity_points"])
