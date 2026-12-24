# Original complementary attitude correction eligibility

The [prepared cases](../fixtures/original-complementary-attitude-gate/0.1.0/cases.json) preserve the original [complementary estimator][core], [original model][model] and shared [MMS navigation model](mms.md). They isolate the correction gates and the scalar yaw increment **after** gyro propagation (and any eligible gravity correction). They are not a quaternion integrator, a ZUPT velocity update or a new survey mission tolerance.

For a positive elapsed interval Δt, the original gain is 1 − exp(−Δt/2 s). At the nominal 100 Hz IMU interval of 0.01 s the gain is about 0.0049875; at 1 s it is about 0.393469. The gravity-based roll/pitch correction is eligible only when the supplied stationary flag is true, the measured specific-force norm is > 0.001 m/s², and the difference from 9.80665 m/s² is strictly < 0.1 m/s². Force magnitude near gravity by itself does not demonstrate stationarity.

A heading observation must be available and the estimated body forward projection onto the EN plane must have horizontal length > 10⁻⁶. In the original ENU convention estimated yaw is atan2(N, E) of that projection. The scalar innovation is wrap(observed heading − estimated yaw) in [−180°, 180°), and the yaw increment is gain times that wrapped error. For example, estimated +179° and observed −179° yield +2°, not −358°; at Δt = 1 s the increment is approximately +0.78694°. A vertical forward axis has no usable projected heading. A correction flag can indicate eligible evidence even when the innovation is zero; it is not proof that the attitude error decreased or the position became correct.

The eleven prepared cases supply an already determined forward projection length and estimated yaw, not hidden truth. They bracket numerical force/forward bounds and preserve the half-turn convention. They do not compute quaternion state, gravity-axis rotation, pose uncertainty, real heading, ZUPT or actual RTK corrections. No engine contract or acceptance threshold changes, and the shared RTK timer remains unchanged.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/ImuAndAttitudeEstimator.cs
[model]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/modelos.md
