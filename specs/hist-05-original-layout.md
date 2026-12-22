# HIST-05 · Original Bus Corridor lane and stop layout

This [reference fixture](../fixtures/hist-05-original-layout/0.1.0/layout.json) records the original fictional São Datum geometry from [BusSurveyCorridor.cs](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/BusSurveyCorridor.cs#L10-L50). It is not a plan for where to place assets in another port. Keep the source centerline, lane eligibility, and roadside inventory distinct.

- Port runs **230 m south** along E 500900 from N 7401130 to 7400900. Waterfront then runs **230 m east** along N 7400900 from E 500900 to 501130. The two original legs meet at one corner, for **460 m** of centerline.
- The original position predicate uses the union of two inclusive XY leg rectangles, each padded by **2.25 m** in both axes. This gives a **4.50 m** width along each straight. End corners are square for this predicate, not round buffers. U does not affect this membership test; it does not establish safe driving height or camera position.
- Keep the three Port and three Waterfront sign centers as inventory targets, each **6.00 m** to the side of its lane centerline and therefore outside the original lane footprint. Their fictional U is 102 m; the authored centerline U is 100 m. The six targets are not survey control coordinates or six coverage intervals.

The 12 horizontal witnesses cover the corner, exact versus just-outside edges, padded ends, and the distinction between surveying inside the lane and imaging a roadside sign. The [HIST-05 handoff](progression.md#hist-05--bus-corridor--adaptation-handoff-proposed) separately defines time and delivery checks. This geometry alone does not establish a playable port route, stop observations, image coverage, or campaign credit.

Verify with `python -m unittest discover -s tests -p test_hist05_original_layout.py`.

Use the separate [lane-entry and shutter window](hist-05-lane-window.md) cases for off-peak access, exit and capture eligibility.
