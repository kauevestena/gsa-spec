# Original city events: route and elapsed-time reference

The [original F18 activities][feature] name three short interruptions: the **Trio Elétrico**, a street marathon, and a pigeon flock. A prepared event may start only if the contract’s entry and destination remain connected after applying both its proposed closures and any active ones. The [original event coordinator][coordinator] finds a directed path, skipping closed segments. Blocking the only bridge, or closing both the main and alternate lanes, leaves no valid route.

The coordinator records a warning with a 15-second lead in an accepted event record. The record itself is immediately marked active: this field is **not** proof that the original street waits 15 seconds before applying a closure. Timed activity is measured in physical seconds and capped at 120 seconds. At the exact end, the event becomes inactive, and its closures no longer contribute to the active set. A segment still blocked by a separate active event is not reopened.

The coordinator keeps an eligible calm variant as spectacle only, without threat or hostile stress. Enabling Calm City also removes those flags from an already active event without resetting elapsed time. This is consistent with [the shared calm variant](gameplay.md#supporting-control-survey-training-010): changing interruptions does not approve a scientific deliverable. The [original street scheduler][scene] does not start new events while Calm City protection is active; a prepared calm-variant record should not be read as a claim that it does. The fixture does not schedule a live event, close a world road, determine warning presentation, model pigeons as sensor clutter, or alter a mission, reward, or save.

[feature]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md
[coordinator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Traffic/AbsurdUrbanEventsCoordinator.cs#L48-L213
[scene]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1425-L1461

See [the prepared cases](../fixtures/urban-event-detours/0.1.0/cases.json) and the [original regression][test].

[test]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/M6SerraPickupPairedLidarAndEventsTests.cs#L249-L298

## Original record lifecycle

A separate [ten-step record trace](../fixtures/original-city-event-lifecycle/0.1.0/trace.json) follows the same directed graph and the unchanged coordinator at [revision 1f7aa32][lifecycle]. It makes the temporal distinction explicit: Calm City changes an active event to spectacle-only without resetting its elapsed time, and disabling Calm City does **not** restore threat or stress for that already altered event. A newly accepted ordinary event can have hostile flags again. A rejected closure leaves the previously accepted event unchanged. At expiration elapsed time is capped at its duration, threat and stress are cleared, and the record retains its end reason even though its closures no longer count.

The original pigeon event record carries a dimensionless clutter rate of 0.035; the other two kinds carry zero. Calm activation and expiration do not overwrite that stored field. The value is a reference record parameter, **not** a measured 3.5% error rate, additional sensor returns after an event ends, a live clutter simulation, or an acceptance threshold. The original F18 distinction between spectacle and scientific observation is preserved; the trace creates no real events or map changes.

[lifecycle]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Core/Traffic/AbsurdUrbanEventsCoordinator.cs
