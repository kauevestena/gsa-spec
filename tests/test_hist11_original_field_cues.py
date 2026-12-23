"""Original Great Survey city cues, not actual completion or an unlock."""
import hashlib
import json
from pathlib import Path
import re
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-original-field-cues/0.1.0/catalog.json"


class Hist11OriginalFieldCues(unittest.TestCase):
    def test_original_text_order_placeholders_and_context(self):
        d = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual((d["mission_id"], d["source_revision"], d["scope"]),
                         ("HIST-11", "bb4b6fc15fde66c893e6b1059a47b3425388e0f4",
                          "original_city_cue_archive_not_event_activation"))
        ids = ["field_brief", "office_help", "collection", "empty_buffer", "sector_report",
               "passed", "rework", "waiting_upload", "upload_first", "upload_required",
               "review_required", "point_view", "due", "expiry"]
        self.assertEqual([x["id"] for x in d["cues"]], ["city.finale." + x for x in ids])
        self.assertEqual([x["source_line"] for x in d["cues"]], list(range(2195, 2235, 3)))
        formats = {"collection": ["0", "1", "2"], "sector_report": [str(i) for i in range(10)],
                   "due": ["0"], "expiry": ["0"]}
        kinds = ["briefing", "instruction", "status", "status_label", "status",
                 "review_label", "review_label", "review_label", "instruction",
                 "instruction", "instruction", "display_label", "status", "status"]
        for i, cue in enumerate(d["cues"]):
            self.assertEqual(cue["kind"], kinds[i])
            self.assertTrue(cue["context"])
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
            for line in cue["text"].values():
                self.assertTrue(line)
                self.assertEqual(re.findall(r"\{([^{}]+)\}", line), formats.get(ids[i], []))
        self.assertIn("24 in-game hours", d["cues"][0]["text"]["en-US"])
        self.assertIn("30 hours", d["cues"][0]["text"]["en-US"])
        self.assertIn("24 horas do jogo", d["cues"][0]["text"]["pt-BR"])
        self.assertIn("30 horas", d["cues"][0]["text"]["pt-BR"])
        self.assertIn("optional single-sector commission remains distinct", d["cues"][9]["context"])
        self.assertIn("no unlock", d["cues"][11]["context"])
        for lang, digest in DIGESTS.items():
            data = "\n".join(c["text"][lang] for c in d["cues"])
            self.assertEqual(hashlib.sha256(data.encode()).hexdigest(), digest)

DIGESTS = {"en-US":"dc8a438c3d44aaa188efbbb43224397c7dca1197a6c9cb109bf2d9c3c16bc166","pt-BR":"57d3227634ec9e758987d914cdb9e86dcbd31a6d1f39ecbbb9dd1cd70385bf10"}
