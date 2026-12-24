# Canonical original L4 façade-facing fan (D-14)

The project owner selected the original executable façade-facing fan on 2026-12-24. This explicitly resolves the difference between the original numeric implementation, its transverse-profiler comment, and the port's previous downward fore/aft fan. Preserve original GSA unchanged. Do not redefine L4 as a downward ground-only profiler, or alter original mission thresholds, rewards, timing, or geometry to make a port's previous fan pass.

Source: [original LidarProfile.cs](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Lidar/LidarProfile.cs), [M5 side façade/occlusion test](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/M5KombiDmiKalmanPpkAndLidarOctreeTests.cs). The canonical original code, not the inconsistent descriptive comment, determines the directions.

Sensor frame: X forward, Y left, Z up. One sensor and channel, 10 lines/s, 100 samples per line, 50 m maximum range, 0.02 m range sigma. Index `i=0…99`:

- `azimuth=(i/99 - 0.5)π` (both endpoints inclusive).
- `elevation=-0.15 rad` (about 8.59° below the horizontal).
- `direction=(cos(elevation) cos(azimuth), cos(elevation) sin(azimuth), sin(elevation))`, unit length.

There is no exact azimuth-zero sample because the count is even. The fan sweeps from right through front to left with constant slight depression. It is intended to observe roadside façades and other vertical surfaces; it is not a vertical side-to-side ground profile. At identical unrotated 2 m mount height, the near-front sample 49 intersects level ground about 13.23 m forward, not immediately below the vehicle. The leftmost ray meets a façade at Y=4 m at range about 4.05 m, with a vertical drop of about 0.60 m. These are prepared reference intersections, not a change to existing acquisition, occlusion or acceptance rules.

The [fixture](../fixtures/original-l4-facade-fan/0.1.0/cases.json) fixes the profile, six representative directions and analytic ground/façade examples. Ports must preserve the 100-ray geometry, original time schedule, and existing downstream contract rules. Any synthetic nadir/downward training ray is explicitly a separate prepared fixture, not the L4 profile. L5/L6 remain unchanged. Where a port has no playable L4 acquisition yet, document the missing integration honestly; a read-only lesson is not gameplay parity.
