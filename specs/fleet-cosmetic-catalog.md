# Original fleet cosmetics reference

The [original F18 activity][feature] lists three paint finishes, three stickers and three horns per vehicle platform, including the chicken cackle. The [original catalog][catalog] identifies them as follows:

| Slot | Default | Alternatives (original catalog price) |
| --- | --- | --- |
| Paint | Geodetic yellow | Cobalt fleet (60 Coords); terracotta stripe (90 Coords) |
| Sticker | Compass rose | GNSS badge (40 Coords); chicken mascot (75 Coords) |
| Horn | Standard | Chicken cackle (45 Coords); air chime (70 Coords) |

The [reference fixture](../fixtures/fleet-cosmetic-catalog/0.1.0/catalog.json) preserves IDs, localization keys, appearance or sound tags, and original catalog prices. The three defaults are marked free in the original catalog. These are reference prices, not a new store, requirement to offer every item on every port now, or change to career balances, vehicle unlocks, or existing assets. A future port must keep visual and audio choices separate from survey calibration, captured measurements and quality checks. The catalog does not define horn-triggered events, Gimbalina's reactions, or her costumes.

[feature]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md
[catalog]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/BlooperAlbumAndCosmetics.cs#L95-L116
