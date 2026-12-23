# HIST-10 · Original Port worksite field and Office cues

The [original English][en] and [Brazilian Portuguese][pt] city strings preserve fifteen authored cues for Ghost Construction. They supplement the [localized story briefing](progression.md#hist-10--ghost-construction--briefing-handoff), not a new narrative or acceptance rule.

The [original field brief][brief] identifies the four sides of the 100 × 100 m Port site, the original LiDAR L key, red field pads and the original Office tab. The [Office help][office] says each side needs 90% coverage and a protected field upload. This describes the original interface and existing requirements; ports can differ in controls and geography. The [timing reference](hist-10-field-transfer-conformance.md) and [Office reference](hist-10-works-delivery-conformance.md) preserve the actual independent checks.

The [transfer path][transfer] emits started only after an eligible start, displays ceiling of the remaining seconds, and emits interrupted only after a failed condition clears the attempt. A completed timer requests a storage commit, not guaranteed protection. The interception cue is triggered only by the original first transfer update in the risk zone when not protected, never because a user previews a briefing or uses Calm City. The [review path][review] distinguishes missing qualifying field uploads from guidance to inspect side coverage and check errors. Its report shows each side's own covered/total cell counts, mean density, independent-panel and relative RMSE, and qualifying field uploads. Preserve the literal .NET-style placeholders and the four direction labels; use unrounded metrics for actual decisions. Do not re-evaluate or modify density, grid, time, purchase or campaign rules from these strings.

The [catalog](../fixtures/hist-10-original-field-cues/0.1.0/catalog.json) archives both languages, original source lines and cue context. Clearly distinguish a prepared reference or template from a live transfer, threat, review or approved settlement.

Run `python -m unittest discover -s tests -p test_hist10_original_field_cues.py`.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2144-L2187
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2144-L2187
[brief]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L416-L438
[office]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L633-L635
[transfer]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortWorksSurvey.cs#L29-L82
[review]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortWorksSurvey.cs#L84-L116
