# HIST-06 · Original tunnel field and Office presentation

The [seven original bilingual templates and six prepared display cases](../fixtures/hist-06-original-field-office-presentation/0.1.0/cases.json) preserve the original field briefing and status, stationary portal observation notice, Office report and rework cues. This does not change either localized mission title or any tunnel rule.

The [original capture][capture] shows a pending stationary observation notice when an eligible slice is recorded; the observation must still be uploaded. Field status reports pending and protected returns and two kinds of skipped ticks separately. The [Office review][office] uses protected eligible slices. A field count cannot establish protected portal evidence; follow the [custody fixture](hist-06-custody-conformance.md).

The [original report][report] shows distinct portal stops, covered/total cells, evaluated coverage, mean density, worst check-plate RMSE and relative height RMSE. Missing or non-finite error displays an em dash, never zero. The template's 90%, 0.20 m and 0.10 m values retain existing [coverage/density](hist-06-coverage-conformance.md) and [vertical error](hist-06-vertical-conformance.md) rules. These prepared report inputs do not calculate approval or adjust pose, and rounded text is not a gate.

For an already failed report, the [original Office code][office] selects portal rework if fewer than two protected stops were recognized, otherwise road rework. Missing useful cells group into distinct 20 m intervals from the west mouth in report order. For example 40, 42, 58, 60, 62 and 198 m become 40–60, 60–80 and 180–200 m. A failed vertical check may have full coverage and no gap row. The [briefing][brief] keeps approximate 3 m/s guidance, orange stops and separate blue midpoint offload; reading it changes no survey state or payment.

Run `python -m unittest discover -s tests -p test_hist06_original_field_office_presentation.py`.

[capture]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityLidarCapture.cs#L58-L98
[office]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortTunnel.cs#L16-L33
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortTunnel.cs#L35-L49
[brief]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L612-L613
