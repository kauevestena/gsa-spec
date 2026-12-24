# Original independent heading observation

The [prepared cases](../fixtures/original-heading-observation/0.1.0/cases.json) accompany the shared [navigation model](mms.md), the original [heading simulator][core], [tests][tests] and [GNSS notes][gnss]. This is the original educational heading observation at levels 0, 1 and 2, not a dual-antenna baseline solver or a new rig profile.

The declared angular sigma is **3°, 2°, 1°** respectively (converted to radians in the implementation). On a reliable observation the original model normalizes the prepared angle to [−π, π), adds independent angular noise sigma × z, and wraps the measured angle again. In degrees, +179° with level 0 and z = +1 gives −178°, not +182°. Exactly +180° is represented as −180°. A nonreliable observation has neither a measured angle nor an independent sigma. There is no velocity argument to the heading simulator and no fallback to position validity, stopped-vehicle motion, or hidden true attitude.

A valid timestamped attempt increments the sequence even when unreliable. Unavailable attempts consume no independent heading noise draws; the model's snapshot/replay tests preserve the noise generator and next sequence. The prepared six-attempt example, reliable/unreliable/unreliable/reliable/unreliable/reliable, has sequence IDs 0–5 and three draws. These examples use supplied standard-normal values and do not implement or replace the original RNG. Angle comparisons allow a small numerical tolerance when converting radians; the half-turn convention itself remains unchanged.

Prepared true angles are educational inputs only; actual observations expose the timestamp, sequence, profile, optional noisy heading and optional independent sigma. No estimator truth access, real navigation fix, campaign rule, RTK timer, control threshold, or dual-antenna availability rule is introduced or altered.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/HeadingSimulator.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/GnssObservationTests.cs
[gnss]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/README.md
