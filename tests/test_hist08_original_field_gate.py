"""Source-pinned historical acquisition gates, not a live route or raycast."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "fixtures"
PACKAGE = ROOT / "hist-08-original-field-gate/0.1.0"


def is_night(hour):
    return hour >= 20 or hour < 6


def field_gate(row, lane):
    east,north,up = row["enu_m"]
    horizontal = (lane["west_east_m"] <= east <= lane["east_east_m"]
                  and abs(north-lane["center_north_m"]) <= lane["half_width_m"])
    vertical = lane["min_up_m"] < up < lane["max_up_m"]
    capture = (row["mission"] == "HIST-08" and row["product"] == "point_cloud" and row["enabled"]
               and row["platform"] in ("pickup","van") and row["owned"] and not row["disabled"]
               and row["rain"] and is_night((row["now_s"] % 86400)/3600)
               and row["active"] and row["now_s"] <= row["expires_at_s"] and horizontal and vertical)
    return [capture, capture and not row["rack_needs_calibration"]]


def scheduled_slice(tick, profile):
    slots = round(profile["physics_hz"]/profile["scan_rate_hz"])
    phase = tick % slots
    begin = phase*profile["azimuth_samples"]//slots
    end = (phase+1)*profile["azimuth_samples"]//slots
    pulses = (end-begin)*profile["sensor_count"]*profile["channels_per_sensor"]
    return dict(tick=tick,slice=phase,azimuth_begin=begin,azimuth_end_exclusive=end,pulse_slots=pulses)


class OriginalRainFieldGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs = json.loads((PACKAGE/"inputs.json").read_text())
        cls.expected = json.loads((PACKAGE/"expected.json").read_text())
        layout = json.loads((ROOT/"hist-08-original-layout/0.1.0/layout.json").read_text())
        west,east = layout["centerline_enu_m"]
        extension = layout["approach_extension_each_end_m"]
        lower,upper = layout["survey_lane_open_height_m"]
        cls.lane = dict(west_east_m=west[0]-extension,east_east_m=east[0]+extension,
                        center_north_m=west[1],half_width_m=layout["survey_lane_half_width_m"],
                        min_up_m=lower,max_up_m=upper)

    def test_original_gates_and_clock(self):
        inp, out = self.inputs,self.expected
        self.assertEqual(inp["suite"],out["suite"])
        self.assertEqual(inp["source_revision"],"bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(len(inp["probes"]),21)
        self.assertEqual(out["accepted_start_hour"],21)
        self.assertEqual(out["due_after_calendar_s"],21600)
        self.assertEqual(out["expires_after_calendar_s"],27000)
        self.assertEqual(out["rain_intensity"],.8)
        base = inp["baseline"]
        self.assertEqual(base["now_s"],out["accepted_start_hour"]*3600)
        self.assertEqual(base["expires_at_s"]-base["now_s"],out["expires_after_calendar_s"])
        self.assertEqual([is_night(hour) for hour in inp["night_probes_hour"]],out["is_night"])
        self.assertEqual(field_gate({**base, "now_s": 108000, "expires_at_s": 110000}, self.lane),
                         [False,False], "daylight must independently reject an artificially unexpired case")
        for case in inp["probes"]:
            self.assertEqual(field_gate({**base,**case["set"]},self.lane),out["gates"][case["id"]],case["id"])

    def test_original_scan_partition(self):
        p=self.expected["field"]
        self.assertEqual((p["profile"],p["sensor_count"],p["channels_per_sensor"],p["scan_rate_hz"],
                          p["azimuth_samples"],p["physics_hz"],p["channel_step"]),("lidar-l5",2,8,5,100,60,1))
        self.assertEqual((p["max_measured_range_m"],p["vehicle_speed_cap_mps"],p["mount_pitch_degrees"],
                          p["pickup_mount_up_m"],p["van_mount_up_m"]),(6,8,90,2,2.4))
        self.assertEqual([scheduled_slice(t,p) for t in self.inputs["sample_ticks"]],self.expected["slices"])
        self.assertEqual(sum(scheduled_slice(t,p)["pulse_slots"] for t in range(12)),1600)
        self.assertEqual([x for x in self.inputs["measured_ranges_m"] if x<=p["max_measured_range_m"]],
                         self.expected["ranges_kept_m"])
