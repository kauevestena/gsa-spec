# HIST-11 · Original Great Survey field and Office cues

The [original English][en] and [Brazilian Portuguese][pt] strings record fourteen authored city cues for The Great Survey. They supplement the [localized finale briefing](progression.md#hist-11--the-great-survey--finale-handoff), never start or finish the finale.

The [original field briefing][brief] describes the Van, yellow lines, S/U markings, original L control and automatic downward camera, then each district's own upload pad. This is reference text for the original application, not a claim about key bindings or route geometry in a port. The 24-hour due and 30-hour expiry labels describe the in-game calendar window; use the [exact shared window](hist-11-calendar-window.md) for the original inclusive boundary and penalty semantics rather than deciding from rounded display text. The [Office help][office] requests both engineering reviews at every uploaded sector.

The [original status/review methods][report] distinguish uploaded districts from a pending buffer, missing uploads from uploaded-but-failing sectors, and passed cloud and pavement results. The report displays LiDAR coverage/density and checkpoint RMSE separately from profile coverage, elevation, crossfall, rut depth and simulated roughness. Preserve the report placeholders without inferring a verdict from rounded text. The [original handoff][transfer] requires the correct pending sector and its own Van upload; the calendar and cloud checks remain as already specified. The [four-sector review][quality] requires each district upload and both passing quality reports. The optional municipal pavement commission remains one sector, even though the original code shares some labels; do not apply the four-district finale instruction to that job.

The point cloud menu label is only a reference to the [postgame visual filter](hist-11-postgame-point-view.md), not a grant of its unlock or a saved LiDAR product. Never claim that a preview grants the view.

The [catalog](../fixtures/hist-11-original-field-cues/0.1.0/catalog.json) archives both languages, source lines, and literal .NET-style placeholders. Conditional labels are reference templates, not fabricated current collection, QC, time, payment, or completion.

Run `python -m unittest discover -s tests -p test_hist11_original_field_cues.py`.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2195-L2235
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2195-L2235
[brief]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L416-L438
[office]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L635-L638
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurvey.cs#L64-L93
[transfer]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurvey.cs#L129-L140
[quality]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/FinalCityPavementQuality.cs#L46-L72
