import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "fixtures/original-camera-quality/0.1.0/cases.json"


class OriginalCameraQualityTest(unittest.TestCase):
    def test_pinned_sources(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertEqual(d["scope"], "original_synthesis_reference_not_mission_gate")
        self.assertEqual(d["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(d["source"]["implementation_blob"], "c640507953599f75001fc6b872a81d23f2bc0f90")
        self.assertEqual(d["source"]["profile_blob"], "f784bedfdaca081644c11ba1ccf0de1f366a9b63")
        self.assertEqual(d["source"]["tests_blob"], "8e5f059fcc2688d2553f766f4b9b13d2bb0057f5")
        self.assertEqual(d["profile"], dict(id="camera-initial", day_exposure_s=1/500,
                         night_exposure_s=1/60, readout_s=.01, max_blur_px=3,
                         max_clipping_fraction=.2, max_lens_obstruction_fraction=.2,
                         glare_threshold_deg=10, glare_max_penalty=.45,
                         day_noise_sigma_px=.5, night_noise_sigma_px=1.5))

    def test_original_prepared_quality_flags(self):
        d = json.loads(CASES.read_text(encoding="utf-8"))
        accepted = []
        for c in d["cases"]:
            with self.subTest(case=c["id"]):
                theta = c["sun_angle_deg"] * math.pi / 180
                limit = 10 * math.pi / 180
                glare = .45 * (1-theta/limit) if theta < limit else 0
                clipping = max(0, min(1, c["base_clipping_fraction"]+glare))
                blur = c["prepared_max_blur_px"]
                obstruction = c["lens_obstruction_fraction"]
                flags = dict(blur_exceeded=blur>3, clipping_exceeded=clipping>.2,
                             lens_obstruction_exceeded=obstruction>.2,
                             insufficient_visible_features=c["visible_feature_count"]<=0)
                wanted = dict(exposure_s=1/60 if c["is_night"] else 1/500,
                              motion_blur_px=blur, clipping_fraction=clipping,
                              lens_obstruction_fraction=obstruction,
                              noise_sigma_px=1.5 if c["is_night"] else .5,
                              **flags, passed=not any(flags.values()))
                e = c["expected"]
                self.assertEqual(set(wanted), set(e))
                for k,v in wanted.items():
                    if isinstance(v,bool):
                        self.assertIs(e[k],v)
                    else:
                        self.assertAlmostEqual(e[k],v,places=12)
                if wanted["passed"]:
                    accepted.append(c["id"])
        self.assertEqual(len(d["cases"]),11)
        self.assertEqual(accepted,["all_limits_inclusive","night_same_quality","glare_just_outside"])
