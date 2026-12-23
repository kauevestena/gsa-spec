# HIST-02 · Original photo custody before Office review

The [six prepared custody witnesses](../fixtures/hist-02-original-photo-custody/0.1.0/cases.json) isolate the original separation between pending observations and protected batches. The [original street interaction][interaction] offloads pending data at upload points and opens Office processing separately. The [original Office code][review] enumerates protected batch IDs for the active contract, gathers their samples, rejects absence of protected photos and selects distinct sample IDs for the recipe. Pending photos and artifacts outside the active contract are not selected merely because they exist locally.

The [original first and opposite pass smoke][smoke] uploads the first pass, fails inventory reconstruction, captures the opposite pass and uploads again before approval. The [two-pass fixture](../fixtures/hist-02-two-pass/README.md) and [original display examples](hist-02-original-field-office-presentation.md) preserve that distinction; a field count is not a protected selection. An Office attempt using the prior upload must not silently absorb later pending frames. Repeating an existing sample ID does not create an additional image or independent camera position.

For a portable adapter an explicit offload can store an immutable snapshot or batch receipt rather than copying an entire texture. Keep the protected record associated with its active contract, original sample identity and site; later captures must not mutate it. Existing field captures may be retained when adding the protected-copy step, but should not be silently represented as an earlier upload. The fixture only models selected IDs; actual ray reconstruction, independent check residuals, image usability, privacy processing, formatting, quality gates, published prices and settlement remain as separately specified. Actual map upload location remains an adapter placement choice.

Run `python -m unittest discover -s tests -p test_hist02_original_photo_custody.py`.

[interaction]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityStreetInteractions.cs#L686-L708
[review]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L282-L316
[smoke]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L130-L158
