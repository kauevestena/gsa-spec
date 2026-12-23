# HIST-04 · Original protected sign-inventory inputs

The [original scooter survey smoke][smoke] explicitly uploads its first pass before Office review; that attempt requires rework and does not unlock the car. A second pass is uploaded before the successful review. Pending frames are not silently read by Office.

The [original protected selection][recipe] reads artifacts for the active contract and its registered batch IDs. The recipe selects distinct sample IDs. If the player asks to prune rejected images and any valid image exists, select the valid images only; an all-rejected selection is retained rather than pretending it is an empty successful bundle. An empty protected selection requests upload.

For HIST-04, the [original inventory path][office] does not apply the HIST-05 bus-face image-fraction override. The [quality evaluator][quality] uses all distinct selected images for the denominator and the selected images passing capture quality for the numerator. A valid selected image showing only an unrelated building can therefore count toward the image fraction but cannot contribute requested sign observations. The [inventory reconstruction][inventory] filters out rejected samples and then scopes observations to the contract's requested sign IDs. Preserve the protected records; the derived scope does not delete raw images or approve privacy.

The [six synthetic cases](../fixtures/hist-04-original-protected-input/0.1.0/cases.json) distinguish protected selection, requested-target input and the full selected image denominator. They do not choose a control fit, spacing metric, camera-pair geometry or independent check coordinates. They also do not evaluate reconstruction, image privacy, formatting, delivery, reward, equipment purchase or district access. The existing [sign spacing reference](hist-04-original-spacing.md) and all current acceptance requirements remain unchanged.

Run `python -m unittest discover -s tests -p test_hist04_original_protected_input.py`.

[smoke]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L193-L212
[recipe]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L282-L316
[office]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L331-L350
[quality]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L511-L518
[inventory]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CitySurveyInventory.cs#L36-L61
