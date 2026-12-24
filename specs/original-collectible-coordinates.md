# Original São Datum collectible coordinate reference

The [original F18 coordinator][coordinator] defines concrete fictional ENU
coordinates for eight survey landmarks, six projection cards, and seven
candidate locations for the daily golden eggs. The
[coordinate fixture](../fixtures/original-collectible-coordinates/0.1.0/catalog.json)
preserves the exact original IDs, original availability flags, authored
positions and associated reward/Geopédia IDs. This joins the existing
read-only catalogs and the separate prepared occupation, pickup and ledger
fixtures without modifying either.

Coordinates are metres in **SAO_DATUM_LOCAL_V1**, the fictional
[original local map frame][frame] with origin (500000, 7400000, 100).
The fixture contains the original ENU triples and their relative east,
north, up offsets. For instance, the Zero Stone is (250, 250, 0.5) m
relative to that origin; the Waterfront Tide Gauge Reference is
(150, −280, −0.5) m. These are not geographic coordinates, real UTM
coordinates or an EPSG reference. The original adapter maps ENU offsets
to local east, up, south; any port needs its own validated transform.

## Daily location rotation in the original runtime

For the original code's seven candidate coordinates, day *d* and slot
*s* select candidate index `(3*d+s) % 7`, with zero-based slots 0–4. This
is an exact reference to the implemented deterministic routine, not a new
requirement that another engine must replace its random-access design.
The [original F18 feature text][f18] describes positions drawn from
accessible locations; the fixture deliberately preserves the concrete
implementation separately rather than resolving that wording into a new
shared randomization policy. Day 7 repeats day 0's candidate locations,
but each day has five distinct day/slot IDs and independent reward
eligibility. The earlier [golden egg ledger](golden-egg-ledger.md) remains
authoritative for blocked/unclaimed/paid ID handling.

The two Old Center marks are the original MVP-active landmarks. The six
others retain their coordinate and history associations but remain
unavailable in that original coordinator. The six projection cards
have fixed original positions and award no Coords. No reference command,
test fixture or preview awards any item.

These coordinates are suitable for checking an engine's future proposed
city transformation. **Reachability, terrain height, collisions,
temporary blockage, map placement, port unlocks and a physical pickup are
not established by this catalog.** Do not spawn the fixtures into MTA or
OTA blindly, grant career credit or reinterpret the original fictional
coordinates as real-world geodetic measurements.

[coordinator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/MvpCollectiblesCoordinator.cs#L45-L117
[frame]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Geometry/LocalMapFrame.cs
[f18]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md
