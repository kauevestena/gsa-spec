"""Original Ghost Construction city cues, not live transfer state."""
import hashlib
import json
from pathlib import Path
import re
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-10-original-field-cues/0.1.0/catalog.json"


class Hist10OriginalFieldCues(unittest.TestCase):
    def test_original_text_order_placeholders_and_context(self):
        d = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual((d["mission_id"], d["source_revision"], d["scope"]),
                         ("HIST-10", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
                          "original_city_cue_archive_not_event_activation"))
        ids = ["field_brief", "office_help", "stop_for_upload", "upload_started",
               "upload_progress", "upload_interrupted", "interception", "field_required",
               "side_gap", "side_report", "quality_report", "side.south",
               "side.east", "side.north", "side.west"]
        self.assertEqual([x["id"] for x in d["cues"]], ["city.works." + x for x in ids])
        self.assertEqual([x["source_line"] for x in d["cues"]], list(range(2144, 2187, 3)))
        formats = {"upload_progress": ["0:N0"], "side_report": ["0", "1", "2", "3:P0"],
                   "quality_report": ["0:F1", "1", "2", "3"]}
        kinds = ["briefing", "instruction", "conditional_feedback", "conditional_feedback", "status",
                 "conditional_feedback", "conditional_feedback", "instruction", "instruction", "status",
                 "status", "direction_label", "direction_label", "direction_label", "direction_label"]
        for i, cue in enumerate(d["cues"]):
            self.assertEqual(cue["kind"], kinds[i])
            self.assertTrue(cue["context"])
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
            for line in cue["text"].values():
                self.assertTrue(line)
                self.assertEqual(re.findall(r"\{([^{}]+)\}", line), formats.get(ids[i], []))
        self.assertIn("four seconds", d["cues"][3]["text"]["en-US"])
        self.assertIn("quatro segundos", d["cues"][3]["text"]["pt-BR"])
        self.assertIn("90% coverage on every side", d["cues"][1]["text"]["en-US"])
        self.assertIn("90% de cobertura em cada lado", d["cues"][1]["text"]["pt-BR"])
        self.assertIn("never a calm preview", d["cues"][6]["context"])
        self.assertIn("not evidence of commit", d["cues"][4]["context"])
        for lang, digest in DIGESTS.items():
            data = "\n".join(c["text"][lang] for c in d["cues"])
            self.assertEqual(hashlib.sha256(data.encode()).hexdigest(), digest)

DIGESTS = {"en-US":"9e123a1b79e6e6d67120ed2d97f7ed2e229cc396d70be4f9fd2cb0e00a7653e5","pt-BR":"3b168a370225078f7cb0a9cf9c85b68966e5dda6f5e02efeeffd5c0022068dca"}
