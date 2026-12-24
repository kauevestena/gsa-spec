# Original PPK control versus quality-checkpoint gate

The [prepared cases](../fixtures/original-ppk-control-gate/0.1.0/cases.json) preserve the original [position-control update][core] and the [PPK isolation test][tests], complementing the [original PPK preflight](original-ppk-preflight.md).

The original PPK forward pass first rejects any control explicitly flagged as a checkpoint or whose identifier occurs in the reserved quality-checkpoint set. The outcome is `CQ_CHECKPOINT_FORBIDDEN_IN_ESTIMATION`, with no filter change, no outlier flag and distance zero. This happens before observation sigma validation. The original test verifies that a reserved checkpoint does not change the trajectory compared with omitting it.

For an ordinary control, the declared sigma must be finite and positive. Construct the innovation covariance S = P_pos + sigma² I, where P_pos is the prior position covariance. Let r = known ENU − estimated ENU. The original code computes standardized per-axis residuals |r_i| / sqrt(S_ii) and Mahalanobis distance sqrt(max(0, rᵀ S⁻¹ r)). It rejects before changing the filter if **any standardized component is greater than 3.0 OR the joint distance is greater than 3.76**. It reports `CONTROL_OUTLIER_3SIGMA` for a rejected control, or `CONTROL_APPLIED` if the filter update is permitted. Exact equality is included; the prepared joint examples bracket 3.76 to avoid fragile floating-point equality.

For S = I and r = (3.001, 0, 0) m, the joint distance is only 3.001, but the first axis fails. With r = (2.18, 2.18, 2.18) m, no individual axis fails, yet the joint distance exceeds 3.76. A correlated pair is more instructive: S with unit variances and East/North covariance +0.8 m² gives distance sqrt(40) for (2, −2, 0) m versus sqrt(8/1.8) for (2, 2, 0) m. Correlation changes the joint interpretation even when individual residual magnitudes agree. A larger declared observation sigma can also reduce the innovation significance; it is not a guarantee of the measurement's accuracy.

These 13 source-pinned cases and one invalid ordinary sigma witness evaluate **the gate only**, using prepared positive-definite covariances. They do not compute the updated Kalman state, covariance, trajectory, RTS smoothing or mission acceptance; do not reuse CQ checkpoints as controls; and do not change any existing thresholds or the real-time RTK rule. An applied result means that the original filter would be allowed to update, not that this fixture updates it.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/DmiKalmanAndPpkTrajectory.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/M5KombiDmiKalmanPpkAndLidarOctreeTests.cs
