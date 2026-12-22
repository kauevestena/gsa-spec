# Original city navigation display · Mapa da navegação ao vivo

The original Technical tablet and city map can show an estimated trail and
horizontal uncertainty. The triangle shows where the vehicle is in the game;
the diamond shows the estimate when it is inside the map bounds. An estimate
outside the map is not snapped to the edge. The ±1σ East/North axes are marginal
model uncertainties, not a confidence ellipse, measured position error or a
survey acceptance result.

The original diagnostic keeps a chronological ring of at most **600** estimated
positions at **10 Hz** after initialization from observations. In the
[prepared example][fixture], take the estimator as already initialized at the
start of the example. Samples at 0.1, 0.2, …, 65.0 physical seconds leave 600
positions from **5.1 through 65.0 s**, inclusive. The points span 59.9 s because
there are 599 intervals. This is a display history, not a persistent navigation
log, a product trajectory or a requirement for the portable slice.

Hiding the overlay changes the drawing only. Over a further tenth of a
physical second the prepared van still records ten IMU epochs and the
initialized trail gains another sample, evicting the oldest when full.
Loading a career resets the diagnostic; it neither reuses the former trail
nor revises previously saved acquisitions. It must initialize anew when
eligible observations arrive. The [initialization reference](original-navigation-initialization.md)
shows why a GNSS position alone does not draw an estimated trail. None of this changes the shared RTK dwell,
tunnel rules, GNSS acceptance, delivery or payment.

In Portuguese: *ocultar o traçado não desliga os sensores; recarregar a carreira
limpa o diagnóstico, não as observações já gravadas. Os eixos de incerteza não
certificam a precisão do levantamento.*

Original sources: [city navigation notes][notes], [bounded chronological ring][rig],
[domain replay][test], and [original city hide and reload checks][smoke].

[fixture]: ../fixtures/original-navigation-overlay/0.1.0/cases.json
[notes]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/live-navigation.md
[rig]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/LiveNavigationRig.cs#L113-L132
[test]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/LiveNavigationTests.cs#L179-L193
[smoke]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityNavigationSmoke.cs#L43-L67
