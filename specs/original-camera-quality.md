# Original initial-camera frame quality reference

The [prepared cases](../fixtures/original-camera-quality/0.1.0/cases.json) preserve the original [camera exposure metrics][source], [initial sensor profile][profile] and [environment tests][tests]. They complement the [shared camera rules](mms.md), not a new mission delivery gate.

The initial profile uses a day exposure of 1/500 s, a night exposure of 1/60 s and a 10 ms readout. The original two-instant blur uses the distance in pixels between the projected start and end positions for each reference point and takes the maximum; if either projection is not visible, that point contributes zero. An empty reference list uses a nominal point 10 m ahead of the start camera. Here the maximum blur is supplied as a prepared input, not calculated from an image or truth pose. The original noise sigma is 0.5 px by day, 1.5 px at night.

Clipping is the base fraction plus a glare penalty of 0.45 × (1 − sun angle / 10°) when the sun angle is strictly less than 10°, clamped to [0,1]. For example, a base 0.02 fraction at 5° yields 0.245 (24.5%), which exceeds the original limit. The actual source calculates angles in radians; these cases use degrees for readability.

In the original initial profile, the separate flags are blur > 3 px, clipping > 0.20, lens obstruction > 0.20, and visible feature count ≤ 0. Exactly 3 px, 20% clipping and 20% obstruction do not exceed the limits; with a visible feature they pass. Any exceeded flag or insufficient feature count fails. Noise sigma is reported, not a separate pass/fail predicate. Neither the blur value alone nor zero returned for an out-of-view point certifies adequate geometry or reconstruction.

This fixture supplies prepared synthesis inputs and exposes only the original quality summary fields (exposure, blur, clipping, obstruction, noise and flags). It does not synthesize or measure real photographs, change privacy, lens, weather, shared convergence, mission, product, storage or progression logic.

[source]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraExposureMetrics.cs
[profile]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraSensorProfile.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/CameraEnvironmentOverlapAndRigsTests.cs
