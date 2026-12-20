# Gimbalina’s Park Sprint · Desafio da Gimbalina

The original GSA gives Elias and Gimbalina an optional 200 m slalom in Central Park, Old Center. Keep the [English title][en] and [Brazilian Portuguese title][pt]. The sprint turns Gimbalina’s camera-stabilizing role into a handling exercise: finish the slalom while keeping her head level. A medal measures the sprint, not survey quality or campaign progress.

| Question | Original behavior |
| --- | --- |
| When does the clock run? | Use elapsed physics time from the eastbound start-line crossing to the finish-line crossing. The approach is untimed; interpolate the crossings within their physics steps. |
| What makes a valid route? | Cross start, three intermediate gates, and finish in order. Evaluate lateral position at the crossing, not the final position of the physics step. The original half-width is 2.05 m, inclusive. The bicycle and handcart are eligible. Missing a gate, leaving the corridor, switching platform, or losing Gimbalina ends the attempt without a medal. |
| What counts as level? | Both residual head pitch and roll must be within ±5°, inclusive, on at least 95% of the timed physics-step samples. Each positive-duration step contributes one sample; do not replace the sample fraction with time-weighted stability. |
| What earns a medal? | A valid steady run earns bronze or better. For the original bicycle, gold is at most 20 s and silver at most 24 s; both limits are inclusive. The [original handcart and bicycle speed limits][platforms] are 2 and 6 m/s before the course multiplier. The same rule gives the handcart inclusive gold and silver limits of 59 and 70 s. |
| Does a sprint change the career? | The original quick start opens a bicycle run on a closed course with ambient traffic disabled. It tracks the best qualifying time per platform, separately from campaign progress, and pays no Coords. The in-world version remains subject to city traffic, does not start a new sprint during a contract, and awards 100 Coords for a successful activity. That is an activity reward, not payment for a survey contract. |

The [original domain tests][tests] demonstrate why the approach is excluded, crossing position matters, and 95 of 100 steady samples earns a medal while 94 does not. The [activity rules][rules], [scene traffic][traffic], [record and reward handling][scene] and [F18 requirement][f18] are the source of record for this reference.

This reference does not select a route in either adaptation, grant a reward, make the sprint a mission prerequisite, or establish that it is playable in MTA or OTA. Rendered and scripted route evidence does not establish difficulty or fun for human players.

[platforms]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/PlatformProfile.cs#L96-L115
[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2249-L2256
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2249-L2256
[rules]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/GimbalinaChallenge.cs#L12-L98
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/GimbalinaChallengeTests.cs#L13-L102
[traffic]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L568-L570
[scene]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityGimbalinaChallenge.cs#L39-L124
[f18]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md#L21-L33

## Prepared replay

[Fixture 0.1.0](../fixtures/park-sprint-replay/0.1.0/cases.json) pins the original local east/north gate offsets relative to the start, timed crossings (including the 27.75 s witness), stability boundaries, bicycle and handcart medals, and failure cases. Each prepared tuple contains physical elapsed seconds, the previous horizontal position, and the new horizontal position. Angles are residual pitch and roll in degrees. Uniform traces divide each gate-to-gate leg into the stated number of equal steps. Their initial approach ends exactly at the start and contributes neither time nor samples.

Read the expected fields after computing the result. The replay tests the activity state only; it does not reproduce steering, Gimbalina’s stabilizer, park geometry in a port, traffic, records or rewards. Run `python -m unittest discover -s tests -p test_park_sprint_replay.py`.

See the [original head-attitude reference](gimbalina-head-attitude.md) for the separate bicycle banking and residual-tilt inputs to this scorer.

See also the [original quick-start bicycle controls](gimbalina-sprint-controls.md)
for flat physical input traces that exercise the same scorer.

## Original promenade landmarks

The [layout fixture](../fixtures/park-sprint-layout/0.1.0/layout.json) ties
the original start and untimed grid to their local east/north/up offsets.
The [replay gate coordinates](../fixtures/park-sprint-replay/0.1.0/cases.json)
remain the source for the five scored crossings. Offset gate posts outside
the scored half-width; the lane paint is a visual guide, not a barrier or
an alternative crossing test.

The original south-side promenade stalls are **CALDO DE CANA**, **CAFÉ DO
PARQUE** and **OFICINA PEDAL**. Keep their names as signs, not mission
prompts. Their footprint reaches north only to −13.4 m relative to the
start, just outside the ±13 m sprint corridor. A local-space rehearsal in
another engine may preserve the layout without reusing the original world
coordinates as native map coordinates. Do not infer ground elevation,
collision clearance in a live port, or playable access from these
prepared offsets alone. See the [original course furniture][furniture]
and [original race boundary][rules].

Run `python -m unittest discover -s tests -p test_park_sprint_layout.py`.

[furniture]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/Visuals/GimbalinaCourseVisuals.cs#L11-L76


## Best time and the separate activity reward

[Seven prepared record/reward cases](../fixtures/park-sprint-records/0.1.0/cases.json)
separate results that are easy to conflate:

- The original records the fastest **finished, qualified** time by platform.
  A tie, slower finish, or failed attempt does not replace an earlier best.
  Bicycle and handcart times do not compete with each other.
- The original uses the same platform record table whether a qualifying result
  comes from the quick start or the in-world activity. It stores that table
  separately from the career save. The original quick start provides a bicycle;
  the handcart examples are in-world completions.
- The quick start never pays Coords. A qualifying in-world finish may pay the
  original 100-Coord activity reward even if its time did not beat the record.
  Failing the in-world attempt pays nothing.

These are decisions for completed attempts, not instructions for save layout,
concurrency recovery, switching platforms during a run, or introducing a new
reward path in either port. See the [original record storage and resulting
activity branch][records].

Run `python -m unittest discover -s tests -p test_park_sprint_records.py`.

[records]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityGimbalinaChallenge.cs#L17-L129
