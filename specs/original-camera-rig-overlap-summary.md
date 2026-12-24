# Original per-sensor overlap summary: mean versus individual support

The [original report builder][rig] averages **only** consecutive pairs for which the [overlap calculator][overlap] has sufficient geometry. Pair overlap is intersection area divided by the larger footprint area; a well-defined disjoint pair is 0, whereas missing geometry is an explicit insufficient pair. The report marks its per-sensor overlap predicate true when at least one measurable pair exists and **every measurable pair** reaches 0.60. It does not require all consecutive pairs to have geometry. This is a historical diagnostic summary, **not** a survey-acceptance definition.

The [six prepared cases](../fixtures/original-camera-rig-overlap-summary/0.1.0/cases.json) make the distinction observable:

- Consecutive fractions 0.90 and 0.60 give a passing original summary with mean 0.75; the exact 0.60 boundary is inclusive.
- Fractions 0.90 and 0.50 have mean 0.70, but fail because the second measurable pair is below 0.60.
- Fractions 0.90 and missing have mean 0.90. The original summary predicate is true, **but the missing pair is still insufficient**. Neither the mean nor the summary can certify complete coverage or release a mission.
- Two missing pairs (or a single sample) produce original numeric mean zero and false; the fixture retains missing counts and distinguishes them from actual measured zero overlap.

Each trace is a prepared sequence for one sensor, not simulated imagery, a capture agenda or an actual observation batch. The original [scooter test][test] checks separate per-sensor summaries for front and rear. Do not combine different sensors' adjacent samples into a consecutive-camera pair. The shared [MMS requirements](mms.md) keep geometric insufficiency and scientific acceptance distinct; these examples never override those requirements, alter the shared acute-angle rule or claim a usable mission product.

[rig]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/PlatformCameraRigs.cs
[overlap]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/EnvironmentalCameraAndOverlap.cs
[test]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/CameraEnvironmentOverlapAndRigsTests.cs
