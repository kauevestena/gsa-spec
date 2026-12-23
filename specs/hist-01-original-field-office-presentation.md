# HIST-01 · Original field status and Office rework presentation

The [original bilingual cue catalog and six prepared display cases](../fixtures/hist-01-original-field-office-presentation/0.1.0/cases.json) preserve how Commerce Street explains collection and rework without changing the existing [coverage and required-ID gates](hist-01-image-coverage-conformance.md), [reviewed-image fraction](hist-01-review-image-conformance.md) or [same-revision Office review](hist-01-photographic-review-conformance.md).

The [original field HUD][hud] floors the covered-cell percentage, displays the current found-target count, and counts pending plus protected photos. This provisional field display is not an Office selection. The [original Office report][report] displays matched required targets, the valid selected photos and the selected-image denominator, evaluated coverage and minimum, and any incomplete surface names. A prepared Office row is separate evidence from the field HUD. A reviewed image count is not the raw field count.

For example, prepared field evidence of 20/20 targets and 72/80 cells with four pending and ten protected photos displays 90% and 14 photos. A separate protected Office selection can have only 19/20 targets, 71/80 cells and 8/10 valid photos. An Office percentage is a presentation format, not an acceptance test. A field aggregate of 90% cannot substitute for that Office evidence. The six cases use prepared counts and an already reported primary failure key; they do not compute coverage, select photographs, decide priority among failed gates, or infer a complete product or payment.

The original [framing feedback][capture] is conditional and local to the original Commerce Street layout. Its approximate nine-metre curb suggestion is preserved as authored, not a required distance or port map rule. The [briefing][brief] and [Office instructions][collect] explain whole south-face coverage. The [display mapping of primary failure][feedback] distinguishes missing target IDs, area gaps and invalid photographs. Retain the upstream reported reason, not a new order of QC failures. This scoped fixture deliberately leaves the separate privacy and format decisions untouched; a case with no selected feedback is not approved delivery.

Run `python -m unittest discover -s tests -p test_hist01_original_field_office_presentation.py`.

[brief]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L416-L438
[collect]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L598-L609
[hud]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L888-L899
[capture]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1783-L1805
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L159-L182
[feedback]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L358-L380
