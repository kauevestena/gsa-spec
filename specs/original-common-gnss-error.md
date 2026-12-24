# Original common GNSS error process

The [prepared sequences](../fixtures/original-common-gnss-error/0.1.0/cases.json) preserve the original [common-error implementation][core], [replay tests][tests] and original [parameters][params], alongside the shared [science rules](science.md) and [elementary observation](original-gnss-observation.md).

For each ENU axis the first sample is a stationary Gaussian of configured standard deviation σ. For later time t, given elapsed Δt > 0 and correlation time τ, the original uses α = exp(−Δt/τ) and e_next = αe_previous + σ√(1−α²)z, where z is a prepared standard normal draw. The same physical epoch returns the identical common error to all receivers; repeating that timestamp consumes no draw and does not advance the process. An attempted backwards query is rejected without modifying time or error. Zero σ never consumes a noise draw. These are synthesis states only, never observed receiver truth or values supplied to an estimator.

The original M1 prepared fixtures use σ = 0.5 m and τ = 30 s. With a previous East error of +0.5 m, a 30 s gap and prepared zero innovation, the East error would decay to about +0.184 m. The innovation standard deviation at that gap is about 0.465 m. For a much shorter 0.2 s interval, α is about 0.99336 and innovation sigma about 0.05754 m. These are model examples, not a commercial receiver specification. The two prepared sequences include same-epoch sharing, backwards rejection and zero-sigma behavior; supplied draws are not a new RNG or a claim about bit-for-bit native replay.

A known-base correction can remove shared same-epoch error, not receiver-local multipath or unrelated independent noise. No correction is fabricated when the original observation is absent. Shared RTK eligibility, the timer whose first qualifying sample starts at zero, and every mission gate remain unchanged; no real positioning or filter is performed here.

[core]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/CommonGnssErrorProcess.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/GnssCommonAndMultipathTests.cs
[params]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/parametros.md
