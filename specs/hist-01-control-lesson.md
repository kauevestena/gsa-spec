# HIST-01 optional worked example: controls fit, checks test

The original [technical-discovery beat](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/missions/HIST-01.json#L29-L47) teaches the difference between control and checking. The two benchmark IDs and East reference coordinates below are from the original [Old Center world manifest](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/world/tutorial-block.json#L1170-L1219). All readings and both check references are invented for this one-dimensional exercise. The check is not an authored career point, and this is not a live survey or a new HIST-01 gate.

| Public control | Reference East (m) | Simulated East reading (m) | Reference − reading (m) |
| --- | ---: | ---: | ---: |
| `control_old_center_01` | 500010.00 | 500009.20 | +0.80 |
| `control_old_center_02` | 500230.00 | 500228.80 | +1.20 |

1. Fit only the two controls. The mean of their differences is **+1.00 m**. Add it to a simulated reading to move the prediction east. Keep the check data and result out of the fit.
2. At a separate reveal after the fit, apply this fixed offset to the simulated check reading: 500118.65 + 1.00 = **500119.65 m**. Reveal the withheld reference, 500120.00 m, and compute **prediction − reference = −0.35 m**. The prediction is west of the reference; this difference is a check, not another correction.
3. For a second reveal example, substitute only the withheld reference (500119.30 m). The fitted +1.00 m and prediction 500119.65 m stay the same, but the residual changes to **+0.35 m**. If changing the reference changes the fit, the check has leaked into it.

The [decimal worked example](../fixtures/hist-01-control-lesson/0.1.0/example.json) is exercised by the shared unit tests. Ports can present it as an optional standalone activity before or after the separate photo workflow. The exercise does not count as photo QC, field control, delivery, progression or payout, and does not replace [Gate B](facade-conformance.md) or any accuracy requirements for other products.
