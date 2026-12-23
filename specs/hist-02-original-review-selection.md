# HIST-02 · Original protected-photo review selection

The original [City Office selection][selection] applies to inventories as well as facade photography: it selects the active contract's protected photos, keeping all by default. Only when the player explicitly requests pruning and at least one protected sample has passed its upstream capture-quality verdict does it select just those passing IDs. When every protected sample has failed, the selection retains all. The [processing pipeline][pipeline] deduplicates photo IDs. The [quality evaluator][evaluator] computes the valid selected unique images over all selected unique images; the existing HIST-02 threshold remains 80%.

This is the same selection and fraction already documented in [HIST-01 reviewed images](hist-01-review-image-conformance.md), applied **only after** the [HIST-02 custody boundary](hist-02-original-photo-custody.md). The [five synthetic cases](../fixtures/hist-02-original-review-selection/0.1.0/cases.json) show ten recipe reviews, including 3/4 = 75% by default, 3/3 after explicit pruning, return to the prior 3/4, exact 80%, all failed, duplicated IDs and no protected data. Pending opposite-pass views must stay excluded. The protected evidence itself is unchanged.

An improved fraction does not create inventory features, ray intersections, independent checkpoints, privacy clearance, valid format or settlement. A player can have a perfect selected-image fraction without sufficient parallax. This documents an optional original recipe, not a new default or a change to port prices, timing, QC thresholds, or the technical privacy rule.

Run `python -m unittest discover -s tests -p test_hist02_original_review_selection.py`.

[selection]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L282-L301
[pipeline]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/OfficeProcessingPipeline.cs#L378-L401
[evaluator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L661-L675
