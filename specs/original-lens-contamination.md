# Original lens contamination and stopped cleaning reference

The [prepared sequences](../fixtures/original-lens-contamination/0.1.0/cases.json) preserve the original [lens contamination tracker][source] and [environment tests][tests]. These are original model examples, not additional shared mission gates or a rain/weather simulation.

At full rain intensity, obstruction accumulates by 0.08 per second; multiply by rain intensity in [0,1] and elapsed seconds, clamping the result to [0,1]. Only positive duration and positive intensity reset the cleaning counter. Splatter adds a nonnegative obstruction delta (clamped to 1) and resets the cleaning counter even for zero delta. Stopped cleaning requires absolute speed strictly below 0.1 m/s: either +0.1 or -0.1 resets accumulated cleaning to zero. It clears obstruction after three accumulated seconds, using the original 1e-9 s time tolerance and clamping the counter to three seconds.

For example, four seconds at full rain intensity gives 0.32 obstruction. Moving for four seconds does not remove contamination. Two seconds stopped are insufficient; another stopped second clears it. Rain during cleaning resets the counter. The time accumulator is consecutive qualifying cleaning time, not elapsed mission time.

The returned cleaning boolean applies only to a cleaning step; rain and splatter have no such return value. These prepared traces do not generate or reconstruct images, change live lens quality, activate weather, amend the shared feature/overlap or privacy gates, or award progress. The original HIST-08 rain filter and shared mission weather rules remain independent.

The actual city shutter composes a separate transient rain term from the current speed and weather with this persistent state; see [original city camera environment](original-city-camera-environment.md). This is not the same as calling the generic rain accumulator on every city frame.

[source]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/EnvironmentalCameraAndOverlap.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/CameraEnvironmentOverlapAndRigsTests.cs
