# Original post-processed DGNSS rover correction reference

The [prepared cases](../fixtures/original-dgnss-rover-gates/0.1.0/cases.json) preserve the original [rover corrector][core] and its [tests][tests], following the independent [rental and base recording reference](original-dgnss-base-rental.md). They are not an RTK eligibility rule, a live purchase or a mission gate.

The base-log mark ID must agree with the specification before even an unavailable rover observation is handled. With matching marks, the original code evaluates:

1. If the rover is unavailable or has no measured position, return the original observation, zero baseline and zero residual sigma (`gnss.dgnss.rover_unavailable`).
2. Otherwise compute **horizontal measured-to-known-base distance** from East and North, regardless of the Up difference. The residual correlated-error sigma is 0.02 m per km of this baseline.
3. Reject timestamps outside the inclusive operating window (`gnss.dgnss.outside_operating_window`).
4. If the base log cannot supply a correction, return the original observation (`gnss.dgnss.base_unavailable`).
5. Reject baseline strictly greater than 10,000 m by default (`gnss.dgnss.excessive_baseline_decorrelation`). Exactly 10,000 m is eligible.

The default interpolation staleness parameter is 2 s; the fixture takes base correction availability as an explicit prepared input rather than defining or changing interpolation. The cases cover fallback precedence, including missing base plus excessive range, and outside-window plus missing base. A 3 km East / 4 km North measured displacement gives 5 km and 0.10 m modeled residual sigma, even with a large Up difference. At exactly 10 km the sigma is 0.20 m. These values are simulated residual terms, not a guarantee of total accuracy.

Successful correction adds the base correction and a sampled spatial residual to the measured rover position; local rover multipath and independent noise are not removed. With zero horizontal baseline residual sigma is zero, so the prepared additive numerical example needs no random draw. The original successful observation retains sequence, timestamp, DOP and independent sigma, and reports the DGNSS profile and solution. The fallback leaves the original observation unchanged.

These references do not change correction interpolation, random sampling, shared real-time RTK distance or timer/sky rules, any mission acceptance threshold, or career state.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/DgnssBaseStationAndCorrection.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/DgnssCorrectionTests.cs
