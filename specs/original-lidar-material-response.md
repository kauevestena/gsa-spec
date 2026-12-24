# Original LiDAR material-response diagnostic

Scope: **original simulator reference only**, not real-world material reflectance, a calibrated sensor, a live scan, or a mission acceptance rule. The shared MMS requirement to apply materials, incidence, weather and occlusion remains unchanged.

Pinned original [material response](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Lidar/LidarMaterialProperties.cs), [bench simulator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Lidar/LidarBenchSimulator.cs), and [original tests](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/LidarBenchTests.cs).

| Original material ID | Normal return probability | Transmission factor |
|---|---:|---:|
| asphalt | 0.80 | 0.00 |
| concrete | 0.90 | 0.00 |
| metal | 0.70 | 0.00 |
| glass | 0.10 | 0.70 |
| water | 0.05 | 0.00 |
| vegetation | 0.60 | 0.40 |

The original bench probability for finite prepared values is:

`clamp(normal_probability * max(0.1, clamp(abs(cos_incidence), 0, 1)) * clamp(residual_energy, 0, 1), 0, 1)`.

Thus a concrete hit has 90% simulated return probability at normal incidence, but 9% at grazing incidence because of the original cosine floor. Asphalt at cosine ±0.5 has 40%; reversing the normal sign does not change this calculation. One vegetation transmission leaves 0.40 of incoming energy and the next leaves 0.16; at normal incidence those subsequent vegetation hits have probabilities 0.24 and 0.096. After a third transmission, 0.064 is below the 0.1 energy cutoff. The original bench has at most three bounces, advances 0.01 m after a transmitting surface, and uses a 0.02 rain-spurious rate for non-zero-noise simulation. Rain multiplies nominal range by 0.8: 50 m becomes 40 m.

These are deterministic parameter and probability examples, not a guarantee that a pulse returns, an estimate of field intensity or a rule for density/coverage. No randomness is drawn by this reference. The original implementation rejects unknown case-sensitive material IDs and non-positive or non-finite nominal ranges. Non-finite incidence and energy are not part of this prepared reference.

Machine-verifiable inputs: [cases.json](../fixtures/original-lidar-material-response/0.1.0/cases.json). Preserve the original material IDs and numeric constants, including the distinction between transmission and return probability.
