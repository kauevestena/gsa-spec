# Original entry-platform camera-rig reference

The [original agenda builder][rig], [platform profiles][platform] and [camera mount][mount] establish the four entry-platform registrations. The [prepared cases](../fixtures/original-entry-platform-camera-rigs/0.1.0/cases.json) record **core agenda** configuration, not live ownership, installed equipment, a camera renderer or an acceptance gate. This complements [MMS-02](mms.md#mms-02--camera-and-photogrammetry-f04f07) and [MMS-07](mms.md#mms-07--fleet-and-progression-f03f08f10).

| Mode | Original registered sensor IDs | Body lever arm (front, left, up), metres | Forward axis | Storage capacity |
| --- | --- | --- | --- | ---: |
| On foot | `cam_front` | (0, 0, 0) | +front | 200 |
| Handcart | `cam_front` | (0, 0, 0) | +front | 200 |
| Bicycle | `cam_helmet` | (0.05, 0, 1.55) | +front | 400 |
| Scooter | `cam_scooter_front`, `cam_scooter_rear` | (0.65, 0, 1.10), (-0.65, 0, 1.10) | +front, -front | 800 |

Each uses the [initial intrinsics][intrinsics] (1280 × 720, 90° horizontal FOV) and the original 2 Hz, day 1/500 s, night 1/60 s, 10 ms readout and one storage unit per sample. The dedicated bicycle profile has a 90 m range; the others use 100 m. Mounts are estimated camera-to-body transforms in the original core, not the rendered gameplay camera.

The [original scooter test][test] polls at 0, 0.5, 1.0 and 1.5 seconds while riding at 1 m/s. It records two samples at each poll with unique IDs, eight total storage units, and four samples per sensor, with monotonic timestamps and adequate consecutive overlap. The prepared empty-agenda sequences also show four samples/units for one-sensor modes. These counts assume all prepared samples are committed successfully; they do not substitute timestamps or guarantee capture quality or geometry.

Do not infer a platform purchase, camera installation, coverage, route outcome, shutter history, campaign progress or payment. Later panoramic and pavement configurations are separate; this entry-platform reference leaves them untouched. No price, tunnel, acute-angle rule, timer, scientific acceptance threshold or original gameplay changes.

[rig]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/PlatformCameraRigs.cs
[platform]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/PlatformProfile.cs
[mount]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraMountEstimate.cs
[intrinsics]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraIntrinsics.cs
[test]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/CameraEnvironmentOverlapAndRigsTests.cs
