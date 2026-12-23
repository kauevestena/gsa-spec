import itertools
import json
from pathlib import Path
import unittest

CATALOG = json.loads((Path(__file__).resolve().parents[1] / "fixtures/original-street-handoff-prompts/0.1.0/cases.json").read_text(encoding="utf-8"))
PREFIX = "city.street."


def prompt(case):
    pending = any(count > 0 for count in case["pending"])
    protected = any(count > 0 for count in case["protected"])
    active = case["active"]
    if active:
        if pending and case["eligible_unload"]:
            return PREFIX + "offload_prompt"
        if protected and case["office"]:
            return PREFIX + "office_prompt"
    if case["office"]:
        if case["fled"]:
            return PREFIX + "office_recover_gimbalina"
        if active and pending:
            return PREFIX + "office_upload_first_prompt"
        return PREFIX + "office_open_prompt"
    if case["basic_unload"]:
        if case["fled"]:
            return PREFIX + "unload_recover_gimbalina"
        return PREFIX + ("unload_collect_first_prompt" if active else "unload_idle_prompt")
    return None


class OriginalStreetHandoffPrompts(unittest.TestCase):
    def test_pinned_bilingual_catalog(self):
        self.assertEqual(CATALOG["source_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(CATALOG["scope"], "prepared_context_prompt_only_no_action")
        self.assertEqual(CATALOG["count_order"], ["photos", "lidar_returns", "boundary_shots"])
        self.assertEqual(len(CATALOG["cues"]), 8)
        self.assertEqual({c["id"] for c in CATALOG["cues"]}, {PREFIX + name for name in (
            "offload_prompt", "office_prompt", "office_recover_gimbalina", "office_upload_first_prompt",
            "office_open_prompt", "unload_recover_gimbalina", "unload_collect_first_prompt", "unload_idle_prompt")})
        self.assertEqual({c["source_line"] for c in CATALOG["cues"]}, {2357, 2360, 2402, 2405, 2408, 2411, 2414, 2417})
        for cue in CATALOG["cues"]:
            self.assertEqual(set(cue["text"]), {"en-US", "pt-BR"})
            self.assertEqual(cue["source_line"], cue["pt_source_line"])
            self.assertTrue(all(cue["text"].values()))

    def test_prepared_witnesses(self):
        cases = CATALOG["cases"]
        self.assertEqual(len(cases), 19)
        self.assertEqual(len({c["case_id"] for c in cases}), 19)
        for case in cases:
            with self.subTest(case=case["case_id"]):
                for key in ("pending", "protected"):
                    self.assertEqual(len(case[key]), 3)
                    self.assertTrue(all(type(v) is int and v >= 0 for v in case[key]))
                self.assertEqual(prompt(case), case["expected"])
        self.assertEqual({c["expected"] for c in cases}, {None, *(c["id"] for c in CATALOG["cues"])})

    def test_all_three_modalities_preserve_prompt(self):
        for i in range(3):
            counts = [0, 0, 0]
            counts[i] = 3
            common = dict(active=True, pending=counts, protected=[0, 0, 0],
                          fled=False, office=False, eligible_unload=True, basic_unload=False)
            self.assertEqual(prompt(common), PREFIX + "offload_prompt")
            common.update(pending=[0, 0, 0], protected=counts, office=True, eligible_unload=False)
            self.assertEqual(prompt(common), PREFIX + "office_prompt")

    def test_data_prompt_precedence_without_mutation(self):
        for pending, protected, fled in itertools.product((False, True), repeat=3):
            case = dict(active=True, pending=[int(pending), 0, 0], protected=[int(protected), 0, 0],
                        fled=fled, office=True, eligible_unload=False, basic_unload=False)
            before = json.dumps(case, sort_keys=True)
            expected = ("office_prompt" if protected else "office_recover_gimbalina" if fled else
                        "office_upload_first_prompt" if pending else "office_open_prompt")
            self.assertEqual(prompt(case), PREFIX + expected)
            self.assertEqual(json.dumps(case, sort_keys=True), before)


if __name__ == "__main__":
    unittest.main()
