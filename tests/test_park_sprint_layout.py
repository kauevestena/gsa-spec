import json
from pathlib import Path
import unittest


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


class ParkSprintLayoutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.layout = json.loads((FIXTURES / "park-sprint-layout/0.1.0/layout.json").read_text())
        cls.replay = json.loads((FIXTURES / "park-sprint-replay/0.1.0/cases.json").read_text())

    def test_markings_preserve_the_scored_crossings(self):
        l, r = self.layout, self.replay
        self.assertEqual(l["suite"], "park-sprint-layout/0.1.0")
        self.assertEqual(l["source_revision"], r["source_revision"])
        self.assertEqual(l["grid_offset_enu_m"], [r["grid_east_m"], 0, 0])
        self.assertEqual(r["gates"][0], [0, 0])
        self.assertEqual(r["gates"][-1], [200, -1.4])
        self.assertEqual(l["sprint_retreat_limit_east_m"], r["retreat_limit_east_m"])
        self.assertEqual(l["corridor_north_limit_m"], r["max_north_deviation_m"])
        self.assertAlmostEqual(l["gate_post_half_span_m"] - r["gate_half_width_m"], 0.18)
        self.assertAlmostEqual(l["course_paint_width_m"] - 2 * r["gate_half_width_m"], 0.70)
        self.assertIs(l["course_markings_collide"], False)

    def test_south_stalls_stay_out_of_the_valid_corridor(self):
        l = self.layout
        self.assertEqual([x["label"] for x in l["south_stalls"]],
                         ["CALDO DE CANA", "CAFÉ DO PARQUE", "OFICINA PEDAL"])
        self.assertEqual([x["offset_enu_m"][0] for x in l["south_stalls"]], [22, 102, 161])
        for stall in l["south_stalls"]:
            e, n, u = stall["offset_enu_m"]
            width, depth, height = l["south_stall_obstacle_dimensions_enu_m"]
            with self.subTest(stall["label"]):
                self.assertLess(n + depth / 2, -l["corridor_north_limit_m"])
                self.assertGreater(e - width / 2, 0)
                self.assertLess(e + width / 2, 200)
                self.assertAlmostEqual(u - height / 2, 0)
