# HIST-03 · Original protected and control-adjusted photo input

The [original Office implementation][custody] selects registered protected batch IDs for the active contract, rejects an empty protected selection, and sends the selected distinct sample IDs into the [processing pipeline][product]. The [original sidewalk inventory][inventory] subsequently considers only qualified samples with a required curb, back or foot target and a successful local control adjustment. Its adjusted-photo count is the count of those scoped samples, not the number stored on the camera or the number of reconstructed sidewalk sections.

The [original playability smoke][smoke] captures both bicycle passes at eight segments, verifies that removing published controls fails adjustment, explicitly uploads, and then demonstrates sixteen adjusted photos and approved relative checks. The [six prepared scope cases](../fixtures/hist-03-original-protected-adjusted-input/0.1.0/cases.json) isolate custody and the adjusted-photo count using precomputed validity and adjustment-success flags. They do not solve a pose, intersect rays, define control placement for either port, equate adjusted photo count with coverage, or reproduce the independent QC calculation. A portable adapter may use separate control observations as already described in [progression](progression.md#hist-03--accessible-sidewalk--adaptation-handoff-proposed), but pending observations must not silently enter the protected review.

Keep the existing all-protected default and [explicit original rejected-photo selection](hist-02-original-review-selection.md), eight required segments, 80% image gate, 0.20 m relative RMSE, distinct independent checks, privacy, bicycle ownership and scooter eligibility rules. No new QC or settlement rules.

Run `python -m unittest discover -s tests -p test_hist03_original_protected_adjusted_input.py`.

[custody]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L282-L316
[product]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/OfficeProcessingPipeline.cs#L378-L401
[inventory]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CitySurveyInventory.cs#L36-L90
[smoke]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L165-L186
