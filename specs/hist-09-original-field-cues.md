# HIST-09 · Original city field and Office cues

The [original localized field and Office cues][en] ([Português][pt]) preserve fourteen authored lines for the Serra boundary mission. They supplement, not replace, the original title and survey subtitle recorded in the [briefing handoff](progression.md#hist-09--grilleiros-in-the-rearview--briefing-handoff). No new campaign dialogue or acceptance rule is authored.

The [field briefing][brief] introduces the service road, paired orange stations, the original C capture key, blue upload pads and Office processing. This is the original application's control description, not a claim that the same key or geographic layout works in a port. The [Office help][office] explains the independent 0.08 m repeat check and 1.50 m horizontal displacement criterion. Preserve the published reference as in the [boundary pair fixture](hist-09-boundary-pair-conformance.md).

Dynamic lines are not generic briefing dialogue. The [original capture and review path][capture] distinguishes an obstructed sightline, unavailable capture storage, a recorded/replaced station reading, and a missing station in the protected report. The capture status counts distinct A/B occupations, not approved marks. The original pursuit notice is used only after the [normal-route pursuit actually triggers][pursuit]. Previewing it must not imply pursuit is active or alter Calm City. The [vehicle loss notice][loss] reports lost pending readings separately from preserved protected readings. Review labels and result templates describe actual evaluated evidence; a low displayed rounded repeat distance alone cannot confirm movement. Keep the original template placeholders, but use the underlying unrounded metrics for decisions.

The [catalog](../fixtures/hist-09-original-field-cues/0.1.0/catalog.json) archives both languages, source line numbers, literal .NET-style templates and presentation context. Any prompt preview must be explicitly read-only and must not invent measurements, loss, pursuit, QC state or settlement.

Run `python -m unittest discover -s tests -p test_hist09_original_field_cues.py`.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2096-L2136
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2096-L2136
[brief]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L416-L438
[office]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L629-L632
[capture]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CitySerraBoundarySurvey.cs#L58-L138
[pursuit]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CitySerraBoundarySurvey.cs#L42-L55
[loss]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFactionHazards.cs#L366-L393
