# Gimbalina’s Park Sprint: original quick-start bicycle controls

This reference connects the existing [course and score](gimbalina-park-sprint.md)
to the original [head-attitude model](gimbalina-head-attitude.md). It does not
change either rule set or the original story. It specifies the flat,
contact-free part of a closed-course quick start; weather, obstacles, vehicle
art, controls UI, animations, audio and persistent best times are separate
integration work.

- The original quick start recovers Gimbalina to calm, places the bicycle on
  the grid 7 m west of the start facing east and keeps ambient traffic out.
  The approach is not part of the timed sprint. The quick start does not award
  Coords or write a career save. The in-world activity and the handcart are
  unchanged. See [quick-start reset][reset] and [city traffic][traffic].
- Input to the original bicycle integrator is signed throttle/steer within
  ±1 and brake from 0 to 1. Brake takes priority over throttle. On flat ground,
  start with the base bicycle profile of 6 m/s speed, 6 m/s² acceleration,
  10 m/s² braking and 2.8 rad/s turn rate. The sprint multiplier of 1.9
  applies to forward/reverse limits, acceleration and braking, not to the
  turn-rate constant. The reverse cap is half the forward cap. A dry surface
  uses grip 1; the prepared tick cases also witness reduced grip. [Profile][profile]
  · [original integrator][integrator] · [boost selection][boost].
- Compute steering authority from the **prior** signed speed’s magnitude:
  `0.45 + 0.55 × min(1, abs(speed) / 0.5)`. Multiply steer, authority, turn
  rate, grip and physical time step; wrap heading to [−π, π). Apply braking or
  throttle with the new speed, or coast toward zero using 45% of full boosted
  deceleration without a grip multiplier. Advance east by
  `speed × cos(heading) × dt` and north by `speed × sin(heading) × dt`.
  Do not feed graphical interpolation time or physics-free teleports into
  the scorer.
- The quick-start control witness below uses physical 60 Hz ticks.
  Determine ordinary body pitch from the change in speed, using
  `clamp((previous_speed − speed) × 0.04, −0.14, 0.14)`. Use coordinated
  bicycle bank only if the phase **before** scoring the current tick is
  already Riding. Feed the resulting residual head attitude, not the body
  tilt, to the swept gate reducer. Calm compensation leaves the normal
  braking pitch below the sprint limit. [Scene integration][attitude].

[Fixture 0.1.0](../fixtures/park-sprint-controls/0.1.0/cases.json) includes
ten prepared motion ticks and two physical-input traces. Pose tuples are
`[east_m, north_m, heading_rad, signed_speed_m_s]`. Compressed controls are
`[ticks, throttle, brake, steer]` and are held for that many physical
steps. Number ticks from one at the grid. The traces cover a run that
incorrectly goes straight and a run that passes all five gates using only
binary steering. This proves that the checked input trace reaches the
original scoring outcome; it is not a rendered or human quick-start
playthrough, a difficulty judgment, or evidence of full port parity.

Run `python -m unittest discover -s tests -p test_park_sprint_controls.py`.

[reset]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityGimbalinaChallenge.cs#L49-L66
[traffic]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L568-L570
[profile]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/PlatformProfile.cs#L111-L124
[integrator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/LocomotionSimulator.cs#L265-L307
[boost]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1121-L1126
[attitude]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1158-L1182
