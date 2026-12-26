import hashlib
import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "fixtures/original-m0-regions/0.1.0"
FILES = {
    "old-center.json": ("76091ad45b5d76a1ad5cf72b678e7e1da7dbf0cd", "old_center", 6, 60),
    "port.json": ("cf47ecc878737303413ad1b1e897ec49488f5d9c", "port", 3, 6),
    "waterfront.json": ("c27150f39e9458a4e5e5db4bb643cd57db5d4586", "waterfront", 2, 5),
}


class OriginalM0RegionsTest(unittest.TestCase):
    def test_exact_source_and_counts(self):
        for filename, (digest, region_id, areas, features) in FILES.items():
            with self.subTest(region=region_id):
                raw = (ROOT / filename).read_bytes()
                self.assertEqual(hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest(), digest)
                d = json.loads(raw)
                self.assertEqual((d["schema_version"], d["id"]), (1, region_id))
                self.assertEqual((len(d["areas"]), len(d["surfaces"]), len(d["features"])),
                                 (areas, areas, features))
                self.assertEqual([b-a for a,b in zip(d["bounds_enu"]["min"], d["bounds_enu"]["max"])],
                                 [1000, 1000, 60])

    def test_proxy_ids_and_region_references(self):
        seen = {key: set() for key in ("areas", "surfaces", "features")}
        for filename in FILES:
            d = json.loads((ROOT / filename).read_text(encoding="utf-8"))
            lo, hi = d["bounds_enu"]["min"], d["bounds_enu"]["max"]
            for key, ids in seen.items():
                for row in d[key]:
                    self.assertNotIn(row["id"], ids)
                    ids.add(row["id"])
            areas = {row["id"]: row for row in d["areas"]}
            surfaces = {row["id"]: row for row in d["surfaces"]}
            for area in areas.values():
                self.assertGreaterEqual(len(set(map(tuple, area["polygon_enu"]))), 3)
                for point in area["polygon_enu"]:
                    self.assertTrue(all(math.isfinite(v) and a <= v <= b for v,a,b in zip(point,lo,hi)))
            for surface in surfaces.values():
                self.assertIn(surface["area_id"], areas)
            for feature in d["features"]:
                self.assertIn(feature["area_id"], areas)
                self.assertEqual(surfaces[feature["surface_id"]]["area_id"], feature["area_id"])
                self.assertTrue(all(math.isfinite(v) and a <= v <= b
                                    for v,a,b in zip(feature["position_enu"],lo,hi)))
                self.assertTrue(feature["class"] and feature["material"] and feature["tags"])
                self.assertIs(feature["dynamic"], False)
        self.assertEqual(len(seen["features"]), 71)
