# Original Engineering MMS van and Gimbalina’s retirement

The original [F03 mobility requirement][feature] specifies safe retirement as a mascot, alongside Gimbalina’s early stabilization and recovery. In the original [level-six engineering van coordinator][coordinator], the happy mascot reference has zero stress, no injury, and no stabilization-error contribution to sensors; dashboard bobble is visual only. This does not remove her early-platform role described in [the campaign premise](gameplay.md) or change any previously delivered observation. A prepared failed configuration also returns the same mascot reference record; that is not an actual retirement event or evidence of owning the van.

## Prepared instrument rig

The configuration requires progression level 6 or higher, independent of the original [fleet purchase prerequisites and price](original-fleet-quotes.md). The navigation-grade IMU configuration has twelve distinct mounts: dual GNSS antennas, the IMU, wheel DMI, onboard workstation, storage bay, power pack, panoramic camera, two downward pavement cameras and two L6 LiDAR slots. The [original L6 profile][lidar] specifies 24 W per unit. The prepared rig sums to **405 W and 33,330 g**, under the original rack limits of 1,000 W and 60,000 g. These are model values, not a measured real vehicle or new economy balance.

All seven earlier and current platforms must remain in the owned set when performing the original fleet-preservation check. Configuring the prepared rig does not purchase, unlock, replace or remove any vehicle.

## Prepared route replay

The original [van platform][platform] caps speed at 18 m/s, has 16,000 virtual storage units and 5,400 physical seconds of finite autonomy. The reference replay advances in 0.5 s samples, shortening its final sample or a sample that reaches the autonomy limit. Charge a ceiling of storage units for each sample. If a proposed sample would exceed storage, the reference saturates storage to the cap but does not move or advance time for that sample. Reaching exactly the cap at the final route sample is allowed. If both resources are initially exhausted, autonomy is reported first. These are detached replay semantics, not a rule change to the live city recorder, data custody, or mission quality thresholds.

The [prepared configuration, fleet and replay cases](../fixtures/original-van-rig/0.1.0/cases.json) derive from the [original regression][test] and include an exact-full endpoint and precedence check. They do not claim native steering, a working remapped input, actual van acquisition, a new shop action or a completed survey.

[feature]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/specs/features/F03-mobilidade/spec.md
[coordinator]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Core/Mobility/VanMmsRigAndMascotCoordinator.cs
[lidar]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Core/Sensors/Lidar/LidarProfile.cs
[platform]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Core/Mobility/PlatformProfile.cs
[test]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/tests/Gsa.Core.Tests/M7Wave1CityVanLidarAndPavementTests.cs
