# Original automatic coverage shutter decisions

The [prepared traces](../fixtures/original-auto-camera-coverage/0.1.0/cases.json) preserve the coverage side of the original [automatic camera controller][source] and its [tests][tests]. This is a reference state machine, not a new shared mission or actual capture scheduler.

Automatic mode is the default. Manual mode, no incomplete target in view, a remaining failed-shot cooldown, or a latched lens obstruction block suppresses an automatic coverage trigger. With no previous recorded shutter outcome, the next eligible trigger can fire. After any recorded outcome, horizontally separating the camera by at least 1.75 m or changing the wrapped heading by at least 0.24 rad (about 13.75°) permits a new trigger. Vertical displacement alone does not count. The controller uses the smaller wrapped yaw difference, including at the ±π boundary.

An unsuccessful capture starts a two-second cooldown and still updates the last shutter position and heading. A lens-obstruction failure also latches the lens block. A later cooldown step can clear that latch if the provided obstruction fraction is at or below 0.20; merely passing a cleaner number to the coverage probe does not clear it. The numeric lens argument in the original coverage probe is not itself a direct threshold. These are literal original reference behaviors, not an instruction to disable a quality or privacy gate. A qualifying probe never changes scheduler state. Reset clears the last outcome, cooldown and lens latch but does not toggle the manual-mode choice.

The fixture records prepared positions, headings, visibility, outcomes and cooldown steps. It does not acquire photos, implement stereo targeting or baseline bookkeeping, change visibility or quality assessment, affect the original/shared RTK timer, grant campaign progress or change a mission rule. The original stereo controller has additional separate rules not represented here.

[source]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/AutoCameraTriggerController.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/AutoCameraTriggerTests.cs
