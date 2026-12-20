# Gimbalina’s original head-attitude reference

In the original game, a bicycle’s body roll is not Gimbalina’s head roll. The [Park Sprint score](gimbalina-park-sprint.md) reads residual pitch and roll after compensation. The [shared portrayal of Gimbalina](gameplay.md#gimbalina-and-the-early-camera) already separates the camera effect from cosmetics. An animation angle on its own is not a scientific measurement.

- **Body motion:** the original ordinary field model limits body roll to ±0.14 rad from steer input and speed. While the bicycle is already riding the sprint, wrap the heading change using IEEE remainder about one full turn, divide by the physical time step, and estimate the coordinated-turn bank as `atan(speed × yaw rate / 9.80665)`. Approach this bank exponentially with a time constant of 0.085 s. The handcart and untimed approach use ordinary roll, not this bicycle rule. See [original scene integration][scene].
- **Head attitude:** independently remove up to 45° of body pitch and body roll. Advance oscillation phase at 4.5 Hz. Stress up through 60 gives zero amplitude, increasing linearly to 5° at stress 100. Add the amplitude times sine of phase to residual pitch, and 70% of amplitude times cosine to residual roll. See [original stabilizer][stabilizer] and [existing compensation tests][tests].
- **Stability:** the sprint counts a sample only when both residual axes are individually within ±5°. A calm 49.9° body pitch leaves 4.9° at the head, while a calm 50.1° pitch leaves 5.1°. Two 4° residual axes still qualify. This is not a test of the magnitude of a two-axis vector.

The [prepared fixture](../fixtures/gimbalina-head-attitude/0.1.0/cases.json) supplies already-determined stress and previous phase; all angles are radians. It includes wrapped heading, softened bank, stressed tilt and distinct axes. Compare its computed answers before reading the expected fields. The fixture does not decide how a port obtains live steering, pose or stress, or change the protected camera calculation, sample cadence, sprint geometry or rewards. Run `python -m unittest discover -s tests -p test_gimbalina_head_attitude.py`.

[scene]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1158-L1182
[stabilizer]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/GimbalinaStabilizer.cs#L194-L207
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/GimbalinaStressTests.cs#L43-L63
