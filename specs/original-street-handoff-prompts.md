# Original São Datum field terminal and Survey HQ prompts

The original street presents a contextual instruction at an amber field terminal or the Survey HQ. The [bilingual catalog and prepared cases](../fixtures/original-street-handoff-prompts/0.1.0/cases.json) preserve eight authored cues and nineteen reference cases, including why a location without an eligible pending buffer cannot offer an upload.

This is the **display-selection slice** of [the original context method][prompt], after the workshop check and before unrelated street interactions. It consumes already classified proximity flags and the active contract, field and protected counts (photos, LiDAR returns and boundary shots), and Gimbalina's safe-retreat flag. It does not establish geometry, calculate offload eligibility, transfer observations, recover Gimbalina, evaluate QC, open a mission or settle a contract.

Priority matches lines 545–569: active pending data near an eligible unload location takes the offload prompt; active protected data at HQ takes the Office delivery prompt. Otherwise at HQ, a fled Gimbalina takes the recovery prompt, then active pending data takes the upload-first prompt, then open the tablet. Otherwise at the basic terminal, recovery takes precedence over the active-job collect-first or idle accept-first prompt. Outside this selected slice, return no prompt from this worksheet; other original street interactions may exist. A basic location is not automatically eligible for every mission-specific upload.

The same protected-data delivery prompt can be displayed with other observations still pending or Gimbalina having fled. It is not proof that the current survey passes or has settled. The [actual original action handler][action] may open the review tablet; this reference does **not** choose or change the Technical privacy decision or any mission-specific delivery gate. The existing [protected evidence handoff](progression.md#story-dispatch-field-offload-and-office-review) and [mascot recovery](gimbalina-recovery.md) remain authoritative for their own operations.

The exact original [English][en] and [Brazilian Portuguese][pt] strings are kept as reference text, including original controls and locations. A port may use this prepared worksheet without representing it as current state or using the original key bindings literally.

Run `python -m unittest discover -s tests -p test_original_street_handoff_prompts.py`.

[prompt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityStreetInteractions.cs#L529-L569
[action]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityStreetInteractions.cs#L686-L732
[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2357-L2418
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2357-L2418
