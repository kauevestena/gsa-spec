# HIST-07 · Original height-form and Office presentation

The [eleven exact bilingual original cue templates and seven prepared reports](../fixtures/hist-07-original-office-presentation/0.1.0/cases.json) preserve the original Office instructions, field labels and independent cloud/height-form feedback. This deliberately omits the location-bearing original field briefing; the unresolved location choice is unchanged.

The [original form][form] supplies three published control labels with ellipsoidal h and fictional geoid separation N in metres, and requires separate entry fields for ellipsoidal h and orthometric H. The [existing height-form fixture](hist-07-height-conformance.md) already supplies the three didactic references and evaluates H = h − N. This presentation adds no independent-check coordinates or new height rules.

The [original report][report] shows covered/total underside cells, evaluated coverage, mean density, worst independent panel RMSE, relative height RMSE, and the separately evaluated height reason. A missing or non-finite error is an em dash. If the cloud failed, the Office selects cloud rework even when the form also failed; the report still shows the actual height reason. When the cloud passed and a form was incomplete, swapped or outside tolerance, correct the form and process the same upload rather than inventing a recollection requirement. The [existing cloud profile](hist-07-underside-cloud.md) and height-form acceptance stay unchanged.

Only failed cloud reports show 20 m recollection intervals grouped from the west end. These examples consume prepared cloud and height results; they do not compute acceptance or reward. A valid height-form message is not an approved contract.

Run `python -m unittest discover -s tests -p test_hist07_original_office_presentation.py`.

[form]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortViaduct.cs#L21-L70
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortViaduct.cs#L73-L105
