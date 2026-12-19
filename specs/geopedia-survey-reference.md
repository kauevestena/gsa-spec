# São Datum Geopédia: frame, heights, and checks

This read-only reference brings together three entries from the [original Geopédia catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs): **São Datum Local Frame & Map Projections** (*Frame Local de São Datum e Projeções*), **Ellipsoidal (h) vs Orthometric (H) Heights** (*Altitudes Elipsoidal (h) e Ortométrica (H)*), and **Control Targets vs Independent Checkpoints** (*Pontos de Controle vs Checkpoints Independentes*). The example below is invented for teaching, not a survey of an actual place or a new mission fixture. The [shared science rules](science.md) remain the authority for interchange and measurement.

## A coordinate offset is not a height conversion

São Datum uses the fictional right-handed `SAO_DATUM_LOCAL_V1` frame. Log coordinates as `[E,N,h]` in metres. Subtract the origin `[500000,7400000,100]` in binary64 before handing local offsets to an engine. Those offsets are not a new projection, a real UTM zone, or a replacement for the logged coordinates. The UTM card is a reading aid; it does not assign São Datum an EPSG code.

| Teaching point | Logged `[E,N,h]` (m) | Offset `[e,n,u]` (m) | Synthetic `N_g` (m) | Orthometric `H` (m) |
| --- | --- | --- | ---: | ---: |
| A | [500000, 7400000, 112.5] | [0, 0, 12.5] | 10.000 | 102.500 |
| B | [500100, 7400200, 112.5] | [100, 200, 12.5] | 10.200 | 102.300 |

At B, the scripted geoid rises by `0.001 × 100 + 0.0005 × 200 = 0.200 m`. With equal ellipsoidal heights, B is **0.200 m lower** than A in `H`, because `H = h − N_g`. Both points have the same scene-local upward offset. Report `h` and `H` as separate quantities. The inclined teaching geoid is not a real global geoid, and the example grants no access to mission controls.

## Checks are withheld

Control observations contribute to the fit. Independent check references do not. Compute the error only after fitting, with the qualification rules for that product. Reusing a check as control makes it ineligible as an independent check. See the [existing HIST-01 worked example](hist-01-control-lesson.md) for a disclosed teaching replay. Its example numbers are not campaign truth, a new quality threshold, or data the estimator can read.

This page does not place collectibles or alter unlocks, rewards, routes, or mission controls.
