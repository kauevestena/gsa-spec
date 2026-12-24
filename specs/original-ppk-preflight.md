# Original PPK preflight and prepared uncertainty reference

The [prepared cases](../fixtures/original-ppk-preflight/0.1.0/cases.json) preserve the original [PPK processor][processor] and its [test suite][tests]. The related [DGNSS rover reference](original-dgnss-rover-gates.md) concerns a different post-processing model. This archive is not a live RTK state, a replacement smoother, or a mission gate.

The original PPK processor evaluates a live forward trajectory before validating the base log. A missing or empty base log produces `PPK_BASE_LOG_MISSING`. With a nonempty log, an epoch is available when its live solution is not Unavailable and its openness is at least 0.1. No available epochs produces `PPK_NO_AVAILABLE_ROVER_EPOCHS`.

With available epochs, compatible logs require at least one base interpolation match whose baseline is unknown (negative) or at most 10 km, and base-log endpoints within the **inclusive 2 s tolerance** of the first and last available rover timestamps. Failing any of these gives `PPK_BASE_WINDOW_INCOMPATIBLE`. A valid match is a prepared boolean in these fixtures, not a fabricated log sample or interpolation algorithm. Unavailable rover epochs do not enlarge the required temporal extent.

A successful preflight does not imply every epoch has usable base correction. In the original forward pass, an unmatched available epoch may retain its live measured position if present. Failure returns the same live forward trajectory as both forward and smoothed products with no control outcomes. The original successful path executes a forward adjustment with a differential base and a backward RTS smoother; the fixture does **not** execute that numerical smoother.

For an eligible corrected epoch, the original [profile][profiles] uses base phase sigma 0.03 m for gnss_rtk_fix, gnss_rtk_float or gnss_ppk, and base code sigma 0.35 m otherwise. The original model adds 0.005 m per km of nonnegative baseline and divides by max(0.5, openness). For a 5 km baseline and openness 0.8, the modeled phase sigma is (0.03 + 0.025)/0.8 = 0.06875 m, versus code sigma (0.35 + 0.025)/0.8 = 0.46875 m. A negative/unknown baseline contributes zero decorrelation in this reference; it does not establish known proximity or real accuracy.

The 14 preflight and six prepared sigma cases intentionally preserve the original diagnostics and model boundary. They do not change the shared RTK timer, 2 km real-time fix rule, scientific acceptance thresholds, interpolation, stochastic model, control adjustments, campaign, or actual observation files. PPK remains outside the shared prototype's live state.

[processor]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/DmiKalmanAndPpkTrajectory.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/M5KombiDmiKalmanPpkAndLidarOctreeTests.cs
[profiles]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/GnssProfile.cs
