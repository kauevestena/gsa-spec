# Original cell-local GNSS multipath

The [prepared cases](../fixtures/original-cell-multipath/0.1.0/cases.json) preserve the original [cell-bias implementation][cell], [random stream][rng] and [tests][tests] alongside the shared [science model](science.md), [observation reference](original-gnss-observation.md) and [common error process](original-common-gnss-error.md).

The original model returns a stable horizontal ENU bias for a supplied seed and spatial cell identifier. It hashes the exact UTF-8 cell bytes with unsigned 64-bit FNV-1a, XORs that hash with the seed, and takes the first SplitMix64 sample. The open uniform is `((sample >> 12) + 0.5) / 2^52`, with angle θ = 2πu. The synthesized displacement is (A cos θ, A sin θ, 0), where A is the configured amplitude in metres times the facade factor. The factor must be at least one; the amplitude must be nonnegative and finite, and their product must remain finite. An empty or whitespace-only cell identifier is invalid. Zero amplitude returns zero without computing a draw. Repeated seed and cell queries reproduce the same direction independently of query order; the model is not a fresh independent noise sample at every fix.

The original tests use the same seed and cell with amplitudes 2 m and 6 m (facade factor 3). The horizontal bias triples along the same direction. Changing the cell or seed changes the prepared direction. The Unicode example uses the exact cell bytes for “São Datum/水”; unrelated cell queries cannot advance its stream. This describes a simplified synthetic error model, not the physics of a particular receiver or real facade.

The 12 fixtures include eight valid and four rejected inputs; the nonzero rows retain the expected unsigned hex hash, first stream output and open uniform as independent audit witnesses. Seeds are hex strings, avoiding loss of 64-bit integer precision in JSON consumers. An implementation may use the prepared uniform for a classroom exercise without claiming native RNG parity. The original algorithm itself is not changed.

A same-epoch known-base correction cancels common error, not necessarily receiver-local multipath. The generated bias is synthesis-only; do not expose it as measured data, ground truth, or input to a live estimator. No changes to the shared timer, eligibility, mission gates, prices or campaign progression.

[cell]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/CellMultipathBias.cs
[rng]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Randomness/GaussianRandom.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/GnssCommonAndMultipathTests.cs
