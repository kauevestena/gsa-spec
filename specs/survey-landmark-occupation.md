# Old Center landmark occupation · Ocupação dos marcos do Centro Velho

The original [F18 collectible specification][f18] calls for a five-second
landmark occupation, a historical entry, and no duplicate reward after
reloading. The [original coordinator][coordinator] makes the Zero Stone of
São Datum and the Old Commerce Clock Bench available in its MVP. The other
six retain their original [catalog names](../fixtures/survey-landmark-catalog/0.1.0/catalog.json)
but are unavailable to this original occupation function.

This reference defines the **occupation coordinator**, not a new field
survey. A prepared attempt passes the original coordinate gate when its
horizontal distance from the mark is at most **4.0 m**. The coordinator
computes that distance from E and N only. A case with an altered height tests
the formula, not permission to occupy a real mark from a different floor.
After the range check, the coordinator rejects durations for which
`seconds + 1e-9 < 5.0`. An unavailable mark is rejected before blockage,
and a temporarily blocked site is rejected before range and duration.

The first eligible occupation credits **25 Coords** through the existing
activity ledger and unlocks that mark's historical Geopédia entry. A repeat
of an eligible occupation, including after restoring previously occupied
IDs with the existing career ledger, credits **zero**, preserves the entry
and does not add another occupied ID. The two Old Center marks have distinct
IDs and rewards. The Zero Stone's alternate English collectible label does
not define another occupation.

The [prepared conformance cases](../fixtures/survey-landmark-occupation/0.1.0/cases.json)
exercise request precedence, the horizontal and duration boundaries, and
the persisted outcome. They contain local differences from a reference
mark, not map placement. The [original city caller][caller] accumulates time
while checking proximity on foot. These cases do not specify how to place
a reachable port landmark, infer a player's platform position, manage a
continuity timer across vehicle transitions, or certify scientific control,
campaign progress, collision or client playability. The existing read-only
catalog remains read-only; opening its text cannot count as an occupation.

[f18]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md
[coordinator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/MvpCollectiblesCoordinator.cs#L45-L205
[caller]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1511-L1543
