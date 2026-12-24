# Original autonomous GNSS observation synthesis

The [prepared observations](../fixtures/original-gnss-observation/0.1.0/cases.json) complement the shared [science rules](science.md), the original [GNSS simulator][core], [profile][profiles] and [environment][env]. This is an **observation-synthesis reference**, not a second RTK acceptance contract or a real GNSS receiver.

The original named profile base sigmas are 3 m (cellphone), 1.5 m (navigation), 0.5 m (DGNSS), 0.15 m (RTK float) and 0.03 m (RTK fix). The original elementary simulator multiplies this sigma by DOP = 1 + 4(1 − openness); a finite explicit override of at least 1 can replace that DOP. A valid position attempt is unavailable if signal is absent or openness < 0.10. The boundary 0.10 is available if signal is present. An unavailable result retains DOP but has no position or independent sigma, consumes no independent noise draws, and still advances its observation sequence.

For an available attempt the original adds the prepared antenna truth, shared common error, horizontal local multipath and sigma times three independent standard-normal draws. With a 1.5 m navigation profile and 0.8 openness, DOP is 1.8 and independent sigma is 2.7 m. Using this prepared input at [100, 200, 30] m ENU with shared error [0.4, −0.2, 0.1] m, local multipath [0.3, 0.5, 0] m and noise standardized [1, −2, 0.5], the observed position is [103.4, 194.9, 31.45] m.

The elementary original method labels an available observation Autonomous even when passed a profile named DGNSS or RTK. A profile name alone is not evidence of correction, RTK float or a fix. The shared portable RTK state rules in [science](science.md), including the first qualifying sample starting the timer at zero, correction eligibility and mission acceptance, remain separate and unchanged. The examples expose prepared synthesis inputs for teaching only; a real estimator receives measured observations, not truth, hidden error components or random generator state. No RNG, antenna-height processing, correction, live position or game state is implemented by these examples.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/GnssSimulator.cs
[profiles]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/GnssProfile.cs
[env]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/GnssEnvironment.cs
