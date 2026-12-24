# Original initial camera scheduler and backlog reference

The [prepared traces](../fixtures/original-camera-scheduler/0.1.0/cases.json) preserve the original [scheduler][scheduler], [initial camera profile][profile] and [observation tests][tests]. They fit the shared [60-tick physical clock](science.md) as a reference for the original initial camera, not a new capture rule for another operating mode or mission.

The original initial camera rate is 2 Hz. Its physical tick interval is round(60 / 2) = 30, and a capture candidate is available on nonnegative ticks divisible by 30. The half-second backlog limit gives floor(0.5 × 2) = one pending sample (the implementation enforces at least one). A noncapture tick returns false before testing the pending queue: it does not increment any saturation or sequence counter.

The original test enqueues a capture at tick 0 without automatic drain. At tick 30 the one-sample queue is still full, so the next candidate is dropped with `sensor_queue_saturated`. This increments only the saturation counter, not captured count or next sequence. Draining one pending sample frees the queue but does not reconstruct the missed photo. Tick 60 can capture next (sequence 1), and with automatic drain the queue returns to empty. In the second trace, each eligible capture is automatically drained and the pending count remains zero.

The examples concern the queue and sequence numbers of successful prepared requests. They intentionally supply no live camera, location, image, renderer or storage/autonomy transaction. The actual scheduler separately checks storage/autonomy, sensor sequence exhaustion and observation construction; these fixtures neither bypass nor reimplement those checks. The original photographic quality and visibility tests, shared surveying mechanics, prices, mission gates, rewards and persistence stay unchanged.

[scheduler]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraCaptureScheduler.cs
[profile]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraSensorProfile.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/CameraObservationTests.cs
