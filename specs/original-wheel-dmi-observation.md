# Original wheel DMI observation reference

The [prepared numerical cases](../fixtures/original-wheel-dmi-observation/0.1.0/cases.json) complement the shared [navigation model](mms.md), the original [F14 requirement][f14], [model][model], [parameters][params] and [observation implementation][core]. The original wheel distance measurement indicator (DMI) reports signed longitudinal speed at nominal 20 Hz (0.05 s intervals).

For a prepared speed v, signed calibration error e, requested nonnegative wet slip s, and standard-normal draw z, the original observation equation is

- Dry: measured speed = v(1 + e) + 0.02z m/s.
- Wet, unlocked: measured speed = v(1 + e)(1 − min(s, 0.20)) + 0.02z m/s.
- Wet lockup: measured wheel speed is zero, with no noise draw added, even if the vehicle is translating.

Dry longitudinal observation sigma is 0.02 m/s (variance 0.0004 m²/s²). Wet sigma is 0.10 m/s (variance 0.01 m²/s²). That is **five times sigma and 25 times variance**. In the original implementation the underlying additive noise term in the prepared equation is still 0.02z; the declared wet measurement variance is deliberately inflated, even with zero requested slip. This is distinct from multiplying the noise draw by five. For 10 m/s, e = +0.005, and zero draw, the dry reading is 10.05 m/s; 20% wet slip gives 8.04 m/s. The estimator must not treat either as a truth speed.

The fixture uses prepared truth inputs and a supplied noise draw only to demonstrate the simulator's observation formula. These are not accessible to the estimator: actual observations expose measured speed, nominal scale factor 1, timestamp/interval, sequence, sigma and wet-road flags, not true speed, slip or calibration error. Numerical witnesses do not replicate the seeded random generator or imply a vehicle is stationary. The [original ZUPT predicate](original-zupt-sequence.md) uses separate observed evidence. The examples are not a new mission gate, RTK timing rule, live sensor stream, position solution or permission to substitute truth for observations. The original dry-lockup flag combination is not a prepared case because the documented lockup scenario is wet.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/DmiKalmanAndPpkTrajectory.cs#L24-L110
[f14]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F14-fusao/spec.md#req-f14-02--dmi-e-zupt
[model]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/modelos.md
[params]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/parametros.md
