# Original workshop calibration reference

The [original F13][f13] and [MMS-04](mms.md#mms-04--calibration-f13) distinguish the physical mount from the estimated one, reject unobservable calibration geometry, and reserve validation observations. The original workshop tests use three nonparallel plane groups, changing attitude for extrinsics, and changing velocity for time synchronization. Parallel normals, constant orientation in the prepared passes, and constant velocity in the time example are separately rejected. The original limits are 1.5 px held-out intrinsics RMSE, 0.05 m held-out extrinsics RMSE, and 0.02 m time residual RMSE; these are workshop metrics and do not approve a mission deliverable.

In the original career example, the owned-platform gate is level 3. Level 2 is rejected without charging. A 100 Coords Arcade base fee with a 10% calibration-rank discount charges 90 from 500, leaving 410. Technical certification is free of that Arcade fee; Undo restores the prior inadequate estimate; certification fails while the validation residual is excessive. These are **original reference values**, not new prices, eligibility or progression rules for MTA/OTA.

A separate invented longitudinal example makes the ambiguity tangible: a residual of 0.30 m at 10 m/s is compatible with 0.10 m lever and 0.020 s offset, or 0.20 m lever and 0.010 s offset. With diverse speeds of 4 and 12 m/s and residuals 0.18 and 0.34 m, solve for 0.10 m and 0.020 s, then predict 0.26 m at a held-out 8 m/s. This simple signed scalar model does not prove the observability of a 3D extrinsic calibration, estimate the full trajectory, certify a mount, or grant progress. The held-out row is not used to fit the parameters.

See [reference cases](../fixtures/original-workshop-reference/0.1.0/cases.json), [original implementation][solver] and [original tests][tests]. The shared Gate D remains a proposed full cross-engine acceptance boundary.

[f13]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F13-calibracao/spec.md
[solver]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/CalibrationWorkshopAndSolvers.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M4CalibrationWorkshopAndSolversTests.cs
