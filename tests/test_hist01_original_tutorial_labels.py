import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Hist01OriginalTutorialLabelsTest(unittest.TestCase):
    def test_archive_is_bilingual_ordered_and_not_a_progression_fixture(self):
        receipt = json.loads((ROOT / "fixtures/hist-01-original-tutorial-labels/0.1.0/steps.json").read_text(encoding="utf-8"))
        briefing = json.loads((ROOT / "fixtures/hist-01-original-briefing/0.1.0/card.json").read_text(encoding="utf-8"))
        self.assertEqual(set(receipt), {"version", "mission", "scope", "original_revision", "source", "steps"})
        self.assertEqual(receipt["mission"], briefing["mission"])
        self.assertEqual(receipt["original_revision"], briefing["original_revision"])
        self.assertEqual(receipt["scope"], "original_tutorial_step_labels_only")
        self.assertEqual([row["key"] for row in receipt["steps"]], [
            "tutorial.step.collect",
            "tutorial.step.unload_and_process",
            "tutorial.step.correct_rework",
            "tutorial.step.deliver_and_pay",
        ])
        for locale, word in (("en-US", "Step"), ("pt-BR", "Passo")):
            self.assertEqual(receipt["source"][locale], briefing["locales"][locale]["source"])
            for number, row in enumerate(receipt["steps"], start=1):
                self.assertEqual(set(row), {"key", "text"})
                self.assertEqual(set(row["text"]), set(briefing["locales"]))
                self.assertTrue(row["text"][locale].startswith(f"{word} {number}: "))
        original = json.dumps(receipt["steps"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(original.encode("utf-8")).hexdigest(), "3bf66ba3482c5fc7311d8f788093be57e5374bb997ad1e5083d3c69c75138ff2")
