"""Independent axis-aligned ray witnesses for the original viaduct collision subset."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-07-viaduct-surface/0.1.0"


def centered(center, dimensions):
    return tuple((v - size / 2, v + size / 2) for v, size in zip(center, dimensions))


def from_vertical_bounds(east, north, bottom, top, width):
    return (centered((east, north), (width, width)) + ((bottom, top),))


def cast(origin, direction, limit, boxes):
    # These prepared witnesses use cardinal rays. Check each leading face
    # against the other two bounds rather than sharing any runtime slab solve.
    axis, = (i for i, step in enumerate(direction) if step)
    step = direction[axis]
    assert step in {-1, 1}
    hits = []
    for name, box in boxes.items():
        if any(not low <= origin[i] <= high for i, (low, high) in enumerate(box) if i != axis):
            continue
        leading = box[axis][0 if step > 0 else 1]
        t = (leading - origin[axis]) / step
        if 0 <= t <= limit:
            normal = tuple(-step if i == axis else 0 for i in range(3))
            hits.append((t, name, normal))
    return min(hits) if hits else None


class ViaductSurfaces(unittest.TestCase):
    def test_original_collision_subset(self):
        d = json.loads((FIXTURE / "inputs.json").read_text(encoding="utf-8"))
        want = json.loads((FIXTURE / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(d["suite"], want["suite"])
        self.assertEqual([ray["id"] for ray in d["rays"]], list(want["rays"]))
        boxes = {
            "PortViaductDeck": centered(d["deck_center_enu_m"], d["deck_dimensions_m"]),
            "PortLidarDeck": centered(d["floor_center_enu_m"], d["floor_dimensions_m"]),
        }
        for i, e in enumerate(d["piers"]["east_m"]):
            for side, n in zip((-1, 1), d["piers"]["north_m"]):
                boxes[f"PortViaductPier{i}_{side}"] = centered(
                    (e, n, d["piers"]["center_up_m"]), d["piers"]["dimensions_m"])
        panels = d["check_panels"]
        for i, (e, bottom) in enumerate(zip(panels["east_m"], panels["bottom_up_m"])):
            boxes[f"ViaductCheckPanel{i}"] = from_vertical_bounds(
                e, panels["north_m"], bottom, panels["top_up_m"], panels["width_m"])
        controls = d["form_controls"]
        for i, (e, n, top) in enumerate(controls["top_enu_m"], 1):
            boxes[f"PortViaductControlV{i:02}"] = from_vertical_bounds(
                e, n, controls["bottom_up_m"], top, controls["width_m"])
        for ray in d["rays"]:
            with self.subTest(ray=ray["id"]):
                result = cast(ray["origin_enu_m"], ray["direction"], ray["limit_m"], boxes)
                expected = want["rays"][ray["id"]]
                if expected is None:
                    self.assertIsNone(result)
                else:
                    self.assertIsNotNone(result)
                    distance, name, normal = result
                    self.assertEqual(name, expected[0])
                    self.assertAlmostEqual(distance, expected[1], places=7)
                    self.assertEqual(list(normal), expected[2])
