# São Datum parking offers · Ofertas de estacionamento em São Datum

This records the original town interaction, not a new charge, location,
mission requirement, or port encounter. The original integration uses
proximity and line of sight. At the coordinator boundary, an eligible motor
vehicle is within 8 m horizontally (inclusive), moves at less than 0.1 m/s
in either direction, and is not in a protected state.

The tip is **10 Coords**. Paying closes that offer once; insufficient funds
leave the choice open without charge or scratch. Explicit refusal starts a
three-second physical-time warning. Driving the accepted vehicle out of
range, switching platform classes, or entering the protected Calm policy dismisses
the warning before applying damage. Still being within range when the warning
ends adds **five cosmetic points** to that vehicle only, capped at 100.
Stepping away on foot without moving the vehicle does not cancel it. Calm
suppresses future consequences and does not erase existing scratches.

The [prepared traces](../fixtures/original-parking-offers/0.1.0/cases.json)
record six cases after each input as `[offer phase, balance, car cosmetic
points]`. The original site cooldown is 30 physical seconds from closing
the encounter. Reload preserves pending warning time and settled results.
For this reference, a scratch never changes mechanics, calibration, stored
survey observations, or quality control. The fixtures do not place an
attendant, debit a real port save, or infer client playability.

Sources: [original city integration notes][city], [coordinator][model],
[tip and cosmetic constants][amounts], and [original save/reload tests][tests].

[city]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-everyday-encounters.md
[model]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CityEverydayEncounters.cs#L43-L146
[amounts]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Traffic/UrbanHazardsAndCalmPolicy.cs#L295-L296
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/CityEverydayEncountersTests.cs#L64-L99
