# HIST-03 · Original Accessible Sidewalk field and Office cues

The [original bilingual templates and six prepared examples](../fixtures/hist-03-original-field-office-presentation/0.1.0/cases.json) preserve the original instructional distinction between three published blue control marks and three measured marks per section. The [original inventory][inventory] publishes only control marks to the pose adjustment, scopes valid images to measurement-mark observations and retains the adjusted subset. It reconstructs curb, back and foot, then reports horizontal width and signed curb height. The [relative-pair fixture](../fixtures/hist-03-relative-pairs/README.md) already specifies numerical calculations; no geometry, adjustment or acceptance threshold changes here.

The [field HUD][hud] displays provisional photographed target IDs and photos on the device. The [Office display][report] separately shows matched required sections, valid and reviewed images, relative RMSE when available, how many photographs were adjusted from control (only if positive), and per-section width and curb height. For example, 16 valid reviewed photos can include only eight adjusted photos, with four of eight sections reconstructed. Prepared examples show selected section rows, not an exhaustive live report. Neither raw valid image count nor adjusted count certifies a reconstructed section, and a selected measured row is not an independent check.

The [original feedback mapping][feedback] distinguishes the upstream primary inventory, relative measurement and invalid-image failures. Preserve case-specific feedback without inventing a failure-priority algorithm or computing approval from rounded RMSE. The briefing's scooter wording means purchase eligibility after accepted delivery, not ownership; reading this reference does not unlock or complete the job.

Run `python -m unittest discover -s tests -p test_hist03_original_field_office_presentation.py`.

[inventory]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CitySurveyInventory.cs#L19-L90
[hud]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L888-L899
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L159-L194
[feedback]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L358-L380
