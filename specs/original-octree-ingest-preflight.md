# Original octree revision admission preflight

The [original revision admission][store] rejects a proposed point cloud if its largest immutable chunk cannot individually fit the configured resident cache. This is a preflight, before invalidating derived indices, clearing existing backing chunks or changing the published revision and LRU state.

Let N be the proposed number of samples, C = 65,536 the per-chunk capacity, B the configured positive resident budget (at most 256 MiB), and W the positive resident-cache weight per sample (default 48 bytes). The precise admission test is:

`min(N, C) <= floor(B / W)`.

Divide before multiplying: a custom weight can reach signed 64-bit maximum (9,223,372,036,854,775,807), so multiplying by the proposed number of samples may overflow. The default resident weight matches the internal record length, but a custom weight is a cache accounting policy, not a file-format change. The total proposed cloud may exceed the budget if each individual chunk fits. Empty revisions require no chunk and may be ingested even with a weight larger than the budget.

The [original regression][test] first ingests one record into a 48-byte cache. A two-record proposal is rejected; the previously published revision number, derived-index validity, metrics, chunk metadata, resident chunk and scientific/visual query result remain unchanged. A subsequent fitting one-record replacement advances precisely once. A separate extreme-weight case rejects two records without publishing a revision or creating chunks; an empty revision still succeeds.

[Detached admission and revision fixtures](../fixtures/original-octree-ingest-preflight/0.1.0/cases.json) preserve this rule. The cache weight is a decimal string to preserve signed 64-bit exactness in any JSON reader; no allocation of the simulated cloud is required. A port reference exercise must not claim a live octree, native sensor result, mission delivery or general transactional guarantee beyond this specific admission rejection.

[store]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Core/Sensors/Lidar/KombiProfilerAndOctreeStore.cs#L364-L385
[test]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/tests/Gsa.Core.Tests/M5KombiDmiKalmanPpkAndLidarOctreeTests.cs#L501-L544
