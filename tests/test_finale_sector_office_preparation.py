"""Select the original per-sector Office inputs without performing QC."""
import json
from pathlib import Path
import unittest

from test_finale_sector_geometry import surface

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
OFFICE = FIXTURES / "hist-11-sector-office-preparation/0.1.0"
GEOMETRY = FIXTURES / "hist-11-sector-geometry/0.1.0"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def prepare(batches, sector):
    uploaded = [s for batch in batches if batch["sector"] == sector["id"] for s in batch["slices"]]
    calibrated = [s for s in uploaded if not s["rack_needs_calibration"]]
    retained = []
    bins = {}
    for sl in calibrated:
        for sample in sl["samples"]:
            e, n, u = sample["position_enu_m"]
            if sample["synthetic_rain"] or abs(u - surface(sector, e, n)) > .4:
                continue
            retained.append(sample["id"])
            chainage = e - sector["start_east_m"]
            if 0 <= chainage < 64 and abs(n - sector["north_m"]) <= 1.25:
                bins.setdefault(int(chainage), []).append(sample["id"])
    return {
        "uploaded": bool(uploaded),
        "cloud_input_ids": retained,
        "frame_ids": [s["frame_id"] for s in calibrated if s.get("frame_id") is not None],
        "station_bins": [{"chainage_m": c, "ids": bins[c]} for c in sorted(bins)],
    }


class FinaleOfficePreparation(unittest.TestCase):
    def test_protected_sector_filter_and_profile_bin_boundaries(self):
        i = read(OFFICE / "inputs.json")
        e = read(OFFICE / "expected.json")
        sectors = read(GEOMETRY / "inputs.json")["sectors"]
        self.assertEqual(i["suite"], e["suite"])
        before = json.dumps(i, sort_keys=True)
        actual = {s["id"]: prepare(i["protected_batches"], s) for s in sectors}
        self.assertEqual(actual, e["sectors"])
        self.assertEqual(json.dumps(i, sort_keys=True), before)

    def test_upload_presence_does_not_imply_calibrated_or_protected_points(self):
        i = read(OFFICE / "inputs.json")
        sectors = {s["id"]: s for s in read(GEOMETRY / "inputs.json")["sectors"]}
        port, waterfront = (sectors["final_sector_port"], sectors["final_sector_waterfront"])
        self.assertTrue(prepare(i["protected_batches"], port)["uploaded"])
        self.assertFalse(prepare(i["protected_batches"], port)["cloud_input_ids"])
        self.assertFalse(prepare(i["protected_batches"], waterfront)["uploaded"])
        self.assertTrue(prepare(i["protected_batches"] + i["pending_batches"], waterfront)["uploaded"])
