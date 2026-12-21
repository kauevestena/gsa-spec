# São Datum golden eggs · Ovos dourados

The [original optional F18 activity][f18] offers up to five golden eggs
for a campaign day in the Center. The [original coordinator][coordinator]
uses slots 0 through 4 and identifies each reward by campaign day and slot,
for example `egg_day_003_slot_02`. A first valid pickup credits **10 Coords**.
Eggs are an optional activity, not evidence that any survey contract passed.

## Temporary closure and persistence

A blocked egg is still present in that day's unclaimed list, flagged as blocked.
Attempting to collect it gives no reward and does not claim or remove it.
When the site reopens, the same day and slot refer to the same egg. After the
first valid pickup, the ID is saved and no longer appears in the unclaimed
list. A repeated eligible request, including after restoring the save and
career ledger, credits zero. The same slot on another campaign day has a
different ID, even if the candidate location is reused.

The [prepared cases](../fixtures/golden-egg-ledger/0.1.0/cases.json) preserve
the original [blockage and reload regression][original-test] and include a
separate-day example. They model prepared slot availability and the reward
ledger only. Neither this reference nor those cases place items, authorize a
player pickup, define how world positions are selected, expose a location,
change the campaign clock, or implement event detours in a port.

[f18]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md
[coordinator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/MvpCollectiblesCoordinator.cs#L90-L151
[original-test]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M3MvpClosureAndGateTests.cs#L65-L113
