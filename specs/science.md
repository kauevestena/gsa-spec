# Scientific model

SCI-01–04 are the existing 0.1.0 foundation. The main product additionally requires camera observation and reconstruction, integrated navigation, calibration, LiDAR and product QC as specified in [MMS requirements](mms.md). These use the same frame, clock and information boundaries; they are not optional legacy modes.

The [original octree, chunk and visual-LOD reference](original-octree-store.md) preserves scientific point records independently of the visual budget.
The [original L6 physical scan clock](original-l6-scan-clock.md) separates scheduled rays from rendering and rejects expired dynamic snapshots.

## SCI-01 · Reference frame and time

World interchange uses right-handed `[E,N,h]` in metres with binary64 values. The third element is the ellipsoidal height, with Up positive. The fictional datum is `SAO_DATUM_LOCAL_V1`, with origin `[500000,7400000,100]`. Subtract this origin in binary64 before any conversion to engine-local coordinates. The adapter owns axis swaps, handedness, scale and rebasing. Stable semantic IDs survive rebasing and streaming. The datum has no EPSG code. For height reporting, `N_g = 10 + 0.001(E-500000) + 0.0005(N-7400000)` and `H=h-N_g`, in metres. Carry both heights with distinct labels.

Body and LiDAR coordinates use forward, left, up. Camera coordinates use right, down, forward. Angles are radians. Quaternions are normalized active rotations in `[x,y,z,w]` order and rightmost composition acts first. The survey clock is 60 integer ticks per physical second from simulation start. Sample times may resolve below a tick using seconds. Time consumed by setup or fix uses simulation ticks and excludes paused time. Calendar or narrative time, if used, is separate.

## SCI-02 · Observation and estimation

Truth and environment generate observations. Estimation consumes observations, declared controls, and calibration only. Reserve independent checkpoints for QC. A checkpoint reference used as control is invalid. For an estimated pose at corrected time `t = sensor_time + estimated_time_offset`, compute:

```
p_map = r_body(t) + R_body_to_map(t) * (lever_arm_body + R_sensor_to_body * p_sensor)
```

Linearly interpolate position and use shortest-path SLERP for attitude. Outside the valid trajectory interval, return invalid with a reason. Use physical mounting and timing to simulate acquisition, and estimated mounting and timing to reconstruct. Validate clock sign, boresight and lever arm independently.

## SCI-03 · Base correction and solution quality

Simulate antenna position `z = p_antenna + common_error + local_multipath + independent_noise`. Shared error is correlated in time and common to the base and rover at the same epoch. Local multipath can survive correction. At a known base antenna position, `correction = z_base - p_base_antenna`. Subtract the observed correction from the rover solution. To reduce a vertical-pole rover antenna observation to the mark, subtract measured pole height from Up. Experimental field deployment may automate levelling and height measurement through the backpack. Its measured height and setup status must still be recorded. A GNSS correction must use the base antenna reference including the measured height above its monument.

For deterministic v0.1 cases, inject errors or explicit availability at fixture boundaries. Tests use zero injected decorrelation unless supplied. Sky openness is in [0,1], with teaching-model `DOP = 1 + 4(1-openness)`. Use the following ordered state rules:

1. Signal absent, environmental sample missing or openness below 0.10 yields `unavailable`, with a null position.
2. Without an active, in-range base, current corrections or an RTK-compatible rover, use `autonomous`. Openness below 0.40 also falls back to autonomous.
3. Otherwise use `rtk_float`. In this prototype, use a horizontal baseline of at most 2,000 m and require 600 uninterrupted ticks at openness ≥0.70 for `rtk_fix`. The first eligible sample starts dwell at zero. A dropped prerequisite resets dwell. A valid sample below the fix threshold can stay float. Both float and fix must use correction and distinct profile precision. For the portable prototype the independent noise is the regime sigma times a standard normal draw per axis. Corrected observations preserve remaining local error.

The shared timer measures elapsed time, not the number of qualifying samples. The [existing boundary fixture](../fixtures/expected.json) starts qualifying at tick 4: tick 603 is still float (599 elapsed ticks), and tick 604 is fixed (600 elapsed ticks). After losing a prerequisite at tick 605, the eligible sample at tick 606 starts a new dwell at zero. At one qualifying sample per second, the tenth qualifying sample is only nine elapsed seconds from the first; the eleventh reaches ten.

The [original GSA handler](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/RtkAndBaseInstallation.cs#L249-L264) credited the interval passed with the first qualifying sample. Preserve that behavior in the original game, but do not use it as the shared conformance timer.

Availability, openness, correction validity and hazard are separate fields. Sunlight enables setup at a safe zone. It does not determine GNSS visibility. Log base observations by epoch and preserve earlier logs when a base goes offline. PPK is outside the 0.1.0 control slice and belongs to the staged MMS navigation/processing requirements. It would use time-matched or explicitly interpolated valid logs, never future live corrections, new draws or truth. Missing/out-of-span data must produce a diagnostic. DGNSS, full stochastic parity, radio propagation and actual GNSS services are outside the prototype. `rtk_float` and `rtk_fix` are didactic regimes, with no carrier-phase ambiguity solver.

## SCI-04 · Quality and custody

Every accepted occupation has an ID, mark ID, solution, observation time, coordinate, base/profile provenance and calibration/height record. Duplicate IDs do not add coverage or improve quality. An accepted mark is complete only when it has a valid shot. Calculate completeness over the mission's required distinct mark IDs. Prototype independent checkpoint RMSE is `sqrt(sum(||estimate-reference||²)/n)` in 3D metres, with at least three distinct matches. Missing required matches force `insufficient`. Evaluate mandatory limits together. Failed checks return reason codes and allow targeted recollection. A repeated delivery or a reload cannot commit the same unlock twice.

Compatibility rules for the existing products include clipped support-area coverage, distinct valid returns per square metre, point-to-plane pass agreement, qualified image fraction, privacy redaction and output conformance. The inherited quality margin normalizes each quantitative metric between limit and excellent, clips to [0,1], then averages. Predicates only gate approval. For an approved contract, stars are `3+floor(2*q+1e-9)`. The facades compatibility fixture uses the upstream formula `floor(base*(0.8+0.2*q)*(1-late_penalty))` with decimal settlement. The prototype mission rewards a progression unlock.
