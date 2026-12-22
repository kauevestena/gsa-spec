import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


class OriginalLocalizedRadioTest(unittest.TestCase):
    def test_actual_keys_exact_text_and_order(self):
        archive = read("fixtures/original-radio-locales/0.1.0/catalog.json")
        self.assertEqual(archive["scope"], "read_only_localization_archive_not_campaign_broadcast")
        self.assertEqual(archive["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(archive["off_label"]["key"], "radio.station.off")
        self.assertEqual(len(archive["stations"]), 3)
        self.assertEqual([s["label"]["key"] for s in archive["stations"]], [
            "radio.station.geodesia", "radio.station.multicaminho", "radio.station.onda",
        ])
        for station, tag in zip(archive["stations"], ("geodesia", "multi", "onda"), strict=True):
            self.assertEqual([c["key"] for c in station["cues"]], [f"radio.{tag}.line{i}" for i in range(1, 4)])
            for entry in [station["label"], *station["cues"]]:
                self.assertEqual(set(entry), {"key", "text"})
                self.assertEqual(set(entry["text"]), {"en-US", "pt-BR"})
                self.assertTrue(all(entry["text"].values()))
        exact = json.dumps(archive, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(exact.encode("utf-8")).hexdigest(), "fb702e656c7e88d7f9584430da076ee53a77d75fbaa3f00d3fcef0d8d9d3e977")

    def test_localized_geodesy_is_not_the_helena_broadcast(self):
        localized = read("fixtures/original-radio-locales/0.1.0/catalog.json")["stations"][0]
        recording = read("fixtures/geodesy-fm-original/0.1.0/catalog.json")
        self.assertEqual(localized["label"]["text"], recording["station"])
        self.assertTrue(all("speaker_id" not in cue for cue in localized["cues"]))
        self.assertTrue(all(cue["speaker_id"] == "host_prof_helena" for cue in recording["cues"]))
        self.assertFalse({c["text"]["en-US"] for c in localized["cues"]}
                         & {c["text"]["en-US"] for c in recording["cues"]})
