# Original campaign failure, rework and Calm Route voice archive

The [original recording manifest][source] generates three bilingual cues per HIST-01 through HIST-11. The [corrected v0.1.1 fixture](../fixtures/original-campaign-response-voices/0.1.1/catalog.json) preserves the exact generated cue IDs, speaker IDs, program IDs, English and Portuguese lines and original four-second fallback duration. The [v0.1.0 fixture](../fixtures/original-campaign-response-voices/0.1.0/catalog.json) remains unchanged for reproducibility of consumers pinned to it. It archived the failure and rework suffixes rather than the complete generated recording IDs. [CreateSpec][ids] prefixes each with the mission slug: for example, `hist_01_on_fail_hist_01` and `hist_01_on_rework_hist_01`. Calm intro IDs, speakers, text and all other fields are unchanged. New consumers should use 0.1.1 for exact recording identity, not invent new aliases or change any cue text.

- Inspector Bia's failure cue is a generic QC debrief, not evidence that a particular live review failed or an exhaustive list of acceptance rules.
- Engineer Arnaldo's rework cue preserves custody and suggests correcting gaps. The existing evaluator, privacy review, recollection, calibration, weather, time, and protected-input rules still determine what must be corrected.
- Dona Clara's Calm Route cue promises municipal protection and equal payout and QC goals. It is the original recording line, not a new commitment that weather, territory meters, or timing change. The mission-specific Calm City rules in progression remain authoritative, including HIST-02 dry acquisition, HIST-08 retained rain, and the original tunnel rules.

These recordings can be reproduced in a read-only catalogue or played when the existing campaign state justifies them. Previewing a line is not an actual failure, a request to recollect, activation of Calm City, a change of reward, or an unlock. This archive does not settle any disputed title, location, measurement, or acceptance gate.

Run `python -m unittest discover -s tests -p test_original_campaign_response_voices.py`.

[source]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L611-L655

[ids]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L340-L341
