# Gimbalina’s Park Sprint · Desafio da Gimbalina

The original GSA gives Elias and Gimbalina an optional 200 m slalom in Central Park, Old Center. Keep the [English title][en] and [Brazilian Portuguese title][pt]. The sprint turns Gimbalina’s camera-stabilizing role into a handling exercise: finish the slalom while keeping her head level. A medal measures the sprint, not survey quality or campaign progress.

| Question | Original behavior |
| --- | --- |
| When does the clock run? | Use elapsed physics time from the eastbound start-line crossing to the finish-line crossing. The approach is untimed; interpolate the crossings within their physics steps. |
| What makes a valid route? | Cross start, three intermediate gates, and finish in order. Evaluate lateral position at the crossing, not the final position of the physics step. The original half-width is 2.05 m, inclusive. The bicycle and handcart are eligible. Missing a gate, leaving the corridor, switching platform, or losing Gimbalina ends the attempt without a medal. |
| What counts as level? | Both residual head pitch and roll must be within ±5°, inclusive, on at least 95% of the timed physics-step samples. Each positive-duration step contributes one sample; do not replace the sample fraction with time-weighted stability. |
| What earns a medal? | A valid steady run earns bronze or better. For the original bicycle, gold is at most 20 s and silver at most 24 s; both limits are inclusive. Keep the timing thresholds tied to the platform instead of applying bicycle limits to the handcart. |
| Does a sprint change the career? | The original quick start opens a bicycle run on a closed course with ambient traffic disabled. It tracks the best qualifying time per platform, separately from campaign progress, and pays no Coords. The in-world version remains subject to city traffic, does not start a new sprint during a contract, and awards 100 Coords for a successful activity. That is an activity reward, not payment for a survey contract. |

The [original domain tests][tests] demonstrate why the approach is excluded, crossing position matters, and 95 of 100 steady samples earns a medal while 94 does not. The [activity rules][rules], [scene traffic][traffic], [record and reward handling][scene] and [F18 requirement][f18] are the source of record for this reference.

This reference does not select a route in either adaptation, grant a reward, make the sprint a mission prerequisite, or establish that it is playable in MTA or OTA. Rendered and scripted route evidence does not establish difficulty or fun for human players.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2249-L2256
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2249-L2256
[rules]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/GimbalinaChallenge.cs#L12-L98
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/GimbalinaChallengeTests.cs#L13-L102
[traffic]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L568-L570
[scene]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityGimbalinaChallenge.cs#L39-L124
[f18]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md#L21-L33
