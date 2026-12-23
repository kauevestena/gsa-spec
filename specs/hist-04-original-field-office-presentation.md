# HIST-04 · Original Avenue Traffic Signs field and Office cues

The [original bilingual templates and six prepared display cases](../fixtures/hist-04-original-field-office-presentation/0.1.0/cases.json) preserve the scooter survey's two separated views per sign, explicit upload, and Office inventory review. The [original smoke][smoke] uploads a first pass and requires rework without unlocking the car; it uploads a second pass before the approved delivery. The prepared counts are synthetic teaching examples, not measured counts from the original smoke.

The [field HUD][hud] shows targets photographed and photos on the device. The [Office display][report] independently reports matched required targets and valid versus reviewed images, using the protected selected report rather than the provisional field count. Twelve photographed targets can therefore coexist with zero reconstructed targets on the first protected review. A new pending view does not change the earlier report. Reading the prepared display does not accept a job, reconstruct signs, approve privacy or settle a delivery.

The [original primary failure mapping][feedback] distinguishes missing measurement/parallax, insufficient valid uploaded images, relative-check rework and privacy review. Use the primary failure supplied by the existing evaluator; do not infer it from a rounded display or introduce a new priority. The generic original relative-RMSE localization at line 1919 refers to sidewalk width and curb height even though the signs contract uses it for spacing. That is a shared display-label mismatch, not a new sign measurement rule; this fixture deliberately archives neither a numerical spacing result nor that sidewalk-specific label as a sign requirement. The existing [spacing reference](hist-04-original-spacing.md) and unresolved control-fit/spacing decision remain unchanged.

Run `python -m unittest discover -s tests -p test_hist04_original_field_office_presentation.py`.

[smoke]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L193-L212
[hud]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L888-L899
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L159-L178
[feedback]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L358-L380
