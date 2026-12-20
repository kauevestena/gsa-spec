"""Reproduce the observed original save/resume order on prepared evidence."""
from copy import deepcopy
import unittest

from test_hist08_original_cumulative_office import expand, load, run


class OriginalRainResumeSettlement(unittest.TestCase):
    def test_recipe_recovery_and_single_credit(self):
        fixture = load("hist-08-original-resume-settlement")
        witness = load("hist-08-original-resume-settlement", "expected")
        assert fixture["suite"] == witness["suite"]
        cumulative = load("hist-08-original-cumulative-office")
        self.assertEqual(fixture["source_revision"], cumulative["source_revision"])
        density = load("hist-08-original-office-density")
        panels = load("hist-08-original-office-panels")
        crop = load("hist-08-original-office-crop", "support")
        catalog = {name: expand(batch, density, panels) for name, batch in cumulative["batches"].items()}
        initial = fixture["initial"]
        self.assertEqual(initial["mission"], "HIST-08")
        preserved = deepcopy(catalog)
        active = initial["contract_state"]
        filter_selected = initial["filter"]
        rain, night = initial["rain"], initial["night"]
        protected = initial["protected_batches"][:]
        completed, credits, shown = False, 0, None
        self.assertEqual(protected, cumulative["cases"]["full_filter_off"]["protected"])
        actual = []
        for action in fixture["actions"]:
            if action == "review_and_deliver":
                if active is None:
                    outcome = "city.office.no_contract"
                else:
                    case = {"protected": protected, "filter": filter_selected}
                    evaluation = run(case, catalog, density, panels, crop)
                    shown = "filtered" if filter_selected else "unfiltered"
                    if evaluation[-2]:
                        self.assertTrue(filter_selected and evaluation[1] > 0)
                        active, completed, credits = None, True, credits + 1
                        outcome = "settled"
                    else:
                        active, outcome = "rework", evaluation[-1]
            elif action == "toggle_filter":
                self.assertIsNotNone(active)
                filter_selected = not filter_selected
                outcome = "filter_toggled"
            elif action == "save_and_reload":
                # World/custody/career are persisted, the Office report is not.
                snapshot = deepcopy((active, completed, credits, active is not None and filter_selected,
                                     protected, rain, night))
                active, completed, credits, filter_selected, protected, rain, night = snapshot
                shown = None
                outcome = "restored"
            elif action == "start_same_story":
                self.assertTrue(completed)
                outcome = "city.story.completed"
            else:
                self.fail(f"unknown fixture action: {action}")
            actual.append([active, completed, credits, active is not None and filter_selected,
                           shown, outcome, len(protected), rain, night])
            self.assertEqual(protected, initial["protected_batches"])
            self.assertEqual(catalog, preserved)
        self.assertEqual(actual, witness["steps"])
