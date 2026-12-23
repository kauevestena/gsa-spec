"""Original Serra boundary localized instructions, not live state."""
import hashlib
import json
from pathlib import Path
import re
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-09-original-field-cues/0.1.0/catalog.json"


class Hist09OriginalFieldCues(unittest.TestCase):
    def test_original_text_order_placeholders_and_context(self):
        d = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual((d["mission_id"], d["source_revision"], d["scope"]),
                         ("HIST-09", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
                          "original_city_cue_archive_not_event_activation"))
        ids = ["field_brief", "office_help", "capture_status", "use_station",
               "station_occluded", "storage", "shot_recorded", "pursuit",
               "vehicle_lost", "recollect", "unconfirmed", "moved", "missing_station", "result"]
        self.assertEqual([x["id"] for x in d["cues"]], ["city.boundary." + x for x in ids])
        self.assertEqual([x["source_line"] for x in d["cues"]], list(range(2096, 2136, 3)))
        templates = {"capture_status": ["0", "1", "2"], "shot_recorded": ["0", "1"],
                     "vehicle_lost": ["0", "1"], "missing_station": ["0", "1"],
                     "result": ["0", "1:F2", "2:F3", "3"]}
        kinds = ["briefing", "instruction", "status", "instruction", "conditional_feedback",
                 "conditional_feedback", "conditional_feedback", "conditional_feedback",
                 "conditional_feedback", "instruction", "review_label", "review_label",
                 "conditional_feedback", "status"]
        for i, cue in enumerate(d["cues"]):
            self.assertEqual(cue["kind"], kinds[i])
            self.assertTrue(cue["context"])
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
            for line in cue["text"].values():
                self.assertTrue(line)
                self.assertEqual(re.findall(r"\{([^{}]+)\}", line), templates.get(ids[i], []))
        self.assertIn("0.08 m", d["cues"][1]["text"]["en-US"])
        self.assertIn("1.50 m", d["cues"][1]["text"]["en-US"])
        self.assertIn("0,08 m", d["cues"][1]["text"]["pt-BR"])
        self.assertIn("1,50 m", d["cues"][1]["text"]["pt-BR"])
        self.assertIn("never a calm preview", d["cues"][7]["context"])
        self.assertIn("pending removed and protected retained", d["cues"][8]["context"])
        # Pin the exact ordered bilingual lines independently of cue metadata.
        for lang, digest in DIGESTS.items():
            text = "\n".join(c["text"][lang] for c in d["cues"])
            self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), digest)

DIGESTS = {"en-US":"b985d562f485e4b3e015bd2ffa9904031d80c3bf7de27b04c908902ffa708dac","pt-BR":"27f23fcc78618a2ae52e6a6abd371148452d5509082c8540e1e3afdf784ef631"}
