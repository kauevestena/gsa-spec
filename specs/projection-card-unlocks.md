# Projection card pickups and Geopédia

The [projection-card catalog](../fixtures/projection-card-catalog/0.1.0/catalog.json) is a read-only reference. Browsing it does not collect anything. The [original F18 coordinator][pickup] separately accepts an eligible pickup of a known card ID. A first pickup records that card and unlocks its corresponding Geopédia entry. It credits **zero Coords** and does not change the map projection, local ENU frame, or a survey result.

A temporary closure rejects a pickup before changing either set of IDs. After ordinary save restoration, repeating an eligible pickup returns “already claimed,” does not claim it again, and gives no Coords. The duplicate path still calls the Geopédia unlock. If the entry is missing from restored data, an eligible repeat repairs that one entry without reporting a new unlock or creating another claim. A blocked repeat does not repair it.

The original [Geopédia milestone routine][catalog] excludes projection cards from milestone-only unlocks. The [prepared cases](../fixtures/projection-card-unlock/0.1.0/cases.json) exercise a read-only catalog view, a closure, first and repeated pickups, ordinary restoration, and an intentionally incomplete restored book. They do not place cards, define eligibility geometry, authorize pickups from the reference viewer, or change campaign progression.

[pickup]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/MvpCollectiblesCoordinator.cs#L207-L237
[catalog]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs#L117-L158
