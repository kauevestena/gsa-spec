# HIST-09 · From raw readings to an Office decision

This [controlled exercise](../fixtures/hist-09-raw-to-office/0.1.0/inputs.json) combines the original [station layout](hist-09-original-layout.md), the [single-shot reduction](hist-09-station-shot-conformance.md), and the [two-station Office check](hist-09-boundary-pair-conformance.md). It uses the original fictional ENU coordinates for the first mark. The raw test readings are synthetic, not stored observations from a playthrough. Their expected target coordinates were specified first and independently converted into raw angles and distances.

For each valid reading, add the **1.45 m instrument height** above the occupied station's ground. Treat azimuth as measured from east toward north, and elevation as measured from the horizon. Do not convert the large ENU coordinates through a single-precision point. Keep the latest physics tick **at each** station independently before computing the mean; the order of records does not decide which occupation is current.

| Exercise | Repeat in 3D | Horizontal offset | Office conclusion for the mark |
| --- | ---: | ---: | --- |
| Consistent eastward readings | 0.04 m | 2.00 m | Displacement confirmed |
| Same mean but poor repeat | 0.10 m | 2.00 m | Reoccupy; the offset is not confirmed |
| Good repeat below the detection limit | 0.04 m | 1.40 m | Resolved, but no confirmed displacement |
| Older shots occur later in the input list | 0.04 m | 2.00 m | Retain the latest A and B; displacement confirmed |
| Two shots both at station A | No result | No result | A second A reading cannot replace station B |

Compare to the [expected results](../fixtures/hist-09-raw-to-office/0.1.0/expected.json) only after computing the outcomes. For every case keep the historical coordinate unchanged. The [original Office code](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/SerraBoundaryQuality.cs#L26-L46) and [original station reduction](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/SerraBoundarySurvey.cs#L16-L38) supply the rules. This is a per-mark conformance exercise, not a result about real monuments, a full-campaign delivery or a route decision.

Verify with `python -m unittest discover -s tests -p test_serra_raw_to_office.py`.
