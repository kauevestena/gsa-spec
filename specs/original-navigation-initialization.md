# Starting the original city navigation estimate · Inicialização da navegação

The original city's Technical tablet does not produce an inertial estimate
just because a vehicle has spawned. It needs an **available GNSS position
and observed heading in the same sensor epoch**, plus a previous measured
GNSS position more than zero and at most **1 physical second** earlier.
The initial ENU velocity is the displacement between those two measured
positions divided by their elapsed physical time. Position and heading come
from observations, not the spawn pose, gameplay map marker, or checkpoint.
An initial position can therefore carry GNSS bias.

The [prepared four cases][fixture] hold the latest fix fixed at
`[103, 201, 5] m` at 1.20 s. With a heading observed at that epoch and an
earlier fix of `[100, 200, 5] m` at 0.20 s, the estimate can initialize at
`[3, 1, 0] m/s`. Remove the earlier fix or move it back to 0.19 s, and
this case waits for velocity evidence. Remove the latest heading and it
waits for heading, even with two eligible positions. An old heading is
not a substitute for a current one. These are prepared estimator inputs,
not a live receiver trace or an acceptance test for a mission.

The original stationary car can have GNSS without a heading. A stationary
dual-antenna van can get heading in the original simulated conditions;
it still needs the other evidence. The handcart does not gain an IMU or
inertial estimate just because it receives GNSS. A started estimate can
feed the [city navigation display](original-navigation-overlay.md);
it does not create a base correction, start or finish the shared RTK
dwell, or change tunnel rules, official quality checks, or progress.

Em português: *posição GNSS e rumo observados na mesma época não bastam
sem uma posição GNSS anterior com até um segundo de idade. A velocidade
inicial vem do deslocamento entre as duas posições medidas. Uma estimativa
de navegação disponível não significa RTK fixo nem aprovação no CQ.*

Sources: [original Technical tablet notes][notes], [estimator initialization][code],
[observed-position and velocity replays][velocity], and
[the original stationary-platform comparison][platform].

[fixture]: ../fixtures/original-navigation-initialization/0.1.0/cases.json
[notes]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/live-navigation.md#observações-e-inicialização
[code]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/LiveNavigationEstimator.cs#L37-L90
[velocity]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/LiveNavigationTests.cs#L96-L127
[platform]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/LiveNavigationTests.cs#L162-L177
