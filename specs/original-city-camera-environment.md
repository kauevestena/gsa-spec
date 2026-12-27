# Original city camera obstruction: weather versus persistent contamination

The original playable city's [photo capture method][city] calls [the weather snapshot's camera conversion][weather] without overriding its defaults. The resulting base environment uses the current night flag, a 60° camera-view sun angle, zero base lens obstruction, and [0.02 base clipping][quality]. These are prepared values for the original capture implementation, not a physically measured sun-camera angle, nor a replacement for the port's independently observed pose or exposure.

Before dispatching the ordinary camera or the Bus Corridor panorama, the city adds a transient weather contribution:

```text
rain_obstruction = is_raining ? rain_intensity * min(0.4, 0.12 + 0.04 * abs(speed_mps)) : 0
effective_obstruction = min(1, max(base_obstruction, persistent_obstruction) + rain_obstruction)
```

In this actual path `base_obstruction = 0`, so persistent paint or contamination is not added twice. The transient term is recomputed for the shutter, not accumulated into the persistent tracker. At full rain intensity the shutter term is 0.12 while stationary, 0.20 at 2 m/s (in either direction), and capped at 0.40 at or above 7 m/s. At intensity 0.8, a speed of 3 m/s gives 0.192. Clearing persistent contamination does not make an ongoing rain shutter dry; stopping alone does not clear persistent obstruction until the separate [stopped-cleaning model](original-lens-contamination.md) completes. See the [original city cleaning gate and received splatters](original-city-lens-cleaning.md) for the input latch, warning and speed resets.

The [original six-face Bus Corridor call][bus] passes this same environment into each face request; its camera profiles use the original [default 0.20 lens-obstruction limit][profile]. Exactly 0.20 does not exceed the technical quality limit; larger values do. The [prepared cases](../fixtures/original-city-camera-environment/0.1.0/cases.json) test only the environmental input and obstruction flag. They do not determine other quality flags, success of a scheduler, views, panorama coverage, evidence custody, weather lock, privacy or mission settlement.

Do not infer native weather, instantaneous speed, paint events, cleaning input or a real image from these arithmetic examples. In particular, the tracker’s separate 0.08/s rain-accumulation exercise is not a replacement for the transient city shutter formula. No lane hours, acceptance thresholds, prices, lore or shared RTK timer are changed.

[city]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Engine/World/SaoDatumCityScene.cs
[weather]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Core/Traffic/WorldCalendarAndWeather.cs
[quality]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Core/Sensors/Camera/CameraExposureMetrics.cs
[bus]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Engine/World/CityBusCorridor.cs
[profile]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Core/Sensors/Camera/CameraSensorProfile.cs
