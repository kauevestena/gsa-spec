# HIST-02 · Original field status and Office rework presentation

The [original bilingual cues and six prepared display cases](../fixtures/hist-02-original-field-office-presentation/0.1.0/cases.json) preserve the Lost Storm Drains instructions, provisional HUD, weather notice and protected Office rework. They do not set new acceptance conditions or start weather, review, payment or bicycle eligibility.

The [original HUD][hud] shows found target IDs and photos **on the device**, not the sum of pending and protected photos used by the separate facade display. After a single-view pass, 12/12 photographed and 12 pending images can become 12/12 photographed and zero pending images after offload, while the protected Office review has 0/12 reconstructed targets and 12/12 valid reviewed images. The original [two-pass replay](../fixtures/hist-02-two-pass/README.md) explains why two separated camera positions matter; these prepared counts are illustrative, not a new triangulation or completeness criterion. The [Office report][report] displays matched features, reviewed/valid counts and an evaluated position RMSE when present. A reported primary missing-inventory, image-quality or measurement failure has its own [original recovery cue][feedback]; this is not a priority algorithm. No verdict follows from rounded RMSE or the absence of a scoped message.

The [forecast][forecast] is a rounded-up nonnegative number of in-game minutes until acceptance plus three hours while not raining. A second remaining displays one minute; a displayed zero or a rain-arrived notice is not a deadline, expiry or outcome. The [original weather update][weather] and [existing onset cases](../fixtures/hist-02-rain-onset/README.md) retain their own active-state and calendar conditions. Preserve the original briefing as written; in the ports the shared distinction between unlocking bicycle purchase and owning one, the existing weather policy and the separate delivery gates remain unchanged.

Run `python -m unittest discover -s tests -p test_hist02_original_field_office_presentation.py`.

[hud]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L888-L899
[report]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L159-L178
[feedback]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L358-L380
[forecast]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L649-L653
[weather]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L147-L157
