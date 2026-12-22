# São Datum Geopédia: frame, heights, and checks

This read-only reference brings together three entries from the [original Geopédia catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs): **São Datum Local Frame & Map Projections** (*Frame Local de São Datum e Projeções*), **Ellipsoidal (h) vs Orthometric (H) Heights** (*Altitudes Elipsoidal (h) e Ortométrica (H)*), and **Control Targets vs Independent Checkpoints** (*Pontos de Controle vs Checkpoints Independentes*). The example below is invented for teaching, not a survey of an actual place or a new mission fixture. The [shared science rules](science.md) remain the authority for interchange and measurement.

## A coordinate offset is not a height conversion

The [bilingual reference archive](../fixtures/geopedia-height-frame/0.1.0/catalog.json) preserves the [original frame and height entries](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L446-L468) alongside the existing two-point illustration. The local frame is fictional; using its offsets neither assigns an EPSG code nor changes height type. The inclined geoid is a separate, synthetic height-conversion model.

São Datum uses the fictional right-handed `SAO_DATUM_LOCAL_V1` frame. Log coordinates as `[E,N,h]` in metres. Subtract the origin `[500000,7400000,100]` in binary64 before handing local offsets to an engine. Those offsets are not a new projection, a real UTM zone, or a replacement for the logged coordinates. The UTM card is a reading aid; it does not assign São Datum an EPSG code.

| Teaching point | Logged `[E,N,h]` (m) | Offset `[e,n,u]` (m) | Synthetic `N_g` (m) | Orthometric `H` (m) |
| --- | --- | --- | ---: | ---: |
| A | [500000, 7400000, 112.5] | [0, 0, 12.5] | 10.000 | 102.500 |
| B | [500100, 7400200, 112.5] | [100, 200, 12.5] | 10.200 | 102.300 |

At B, the scripted geoid rises by `0.001 × 100 + 0.0005 × 200 = 0.200 m`. With equal ellipsoidal heights, B is **0.200 m lower** than A in `H`, because `H = h − N_g`. Both points have the same scene-local upward offset. Report `h` and `H` as separate quantities. The inclined teaching geoid is not a real global geoid, and the example grants no access to mission controls.

## Checks are withheld

Control observations contribute to the fit. Independent check references do not. Compute the error only after fitting, with the qualification rules for that product. Reusing a check as control makes it ineligible as an independent check. See the [existing HIST-01 worked example](hist-01-control-lesson.md) for a disclosed teaching replay. Its example numbers are not campaign truth, a new quality threshold, or data the estimator can read.

## Green in the field does not mean approved

The [bilingual field-coverage archive](../fixtures/geopedia-field-coverage/0.1.0/catalog.json) preserves the [original article](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L374-L384) alongside the existing HIST-01 image-evidence witness. This is photographic support and valid facade evidence, not a point-cloud density grid and not a new redaction or acceptance rule.

The original bilingual Geopédia entry is **Coverage & Field vs Official QC** (*Cobertura de Campo vs CQ Oficial*). Its green tablet sectors are provisional; Office QC measures the union of unique valid cells clipped to useful required support. Repeated views cannot add the same cell twice. Blur, privacy and unconfirmed triangles can still exclude evidence when the applicable product checks are run. The field map does not replace any of those checks.

The [existing HIST-01 fixture](hist-01-image-coverage-conformance.md) demonstrates a separate issue even after filtering. The synthetic Office case `area-passes-id-missing` covers **76/80** equal-area cells, or **304/320 m² = 95%**. That passes this contract’s 90% area gate, but it documents only **19/20** required facades. The last facade has no valid image evidence, so the separate inventory gate fails. This is an isolated teaching example using already-evaluated evidence, not a new mission, a new threshold, or a declaration that an entire product passed QC.

## Moving faster can reduce overlap

The original Geopédia entry **Consecutive Frame Overlap** (*Sobreposição Entre Quadros Consecutivos*) describes the same [original footprint approximation](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/EnvironmentalCameraAndOverlap.cs#L110-L193): intersect two estimated ENU support rectangles, then divide by the **larger** footprint area, not by the union or the smaller rectangle. Report a fraction from 0 to 1. Without both usable footprints, report insufficient geometry, not measured zero overlap. The [original scooter profile](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/parametros.md#sensores-e-qualidade) specifies 2 Hz and 60% minimum overlap on required strips; this is not a new gate for every GSA mission.

For teaching only, place equal 10 m × 2 m rectangles along a straight strip. At 2 Hz, successive frames are 0.5 s apart. At 6 m/s, centers move 3 m and the shared area is 14/20 m² (**70%**). At 8 m/s they move 4 m and share 12/20 m² (**60%**, meets the illustrative minimum). At 10 m/s they move 5 m and share 10/20 m² (**50%**). The simplified footprints illustrate why changing speed matters at fixed cadence; they do not represent the original camera's actual footprints, an approved route, an image-quality result, or mission progress.

The [bilingual archive](../fixtures/geopedia-overlap/0.1.0/catalog.json) preserves the original text and adds a denominator check: footprints of 24 m² and 16 m² sharing 12 m² give **50%**, not 75%. Two valid disjoint footprints have **0%** measured overlap. If the second footprint is missing, the original API uses a numeric zero sentinel **with** `HasSufficientGeometry: false`; Geopédia shows **insufficient geometry**, not a measured percentage. Neither the example nor its display rules change the original missions.

## Sidewalk Width and Curb Height · Largura da Calçada e Altura da Guia

This teaching extension illustrates the [original HIST-03 relative checks](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L719-L763); it is not a claim that the original Geopédia had this title. Use the [shared synthetic checkpoint pairs](../fixtures/hist-03-relative-pairs/README.md). Measure width in the horizontal plane. Measure signed curb height as the top elevation minus the foot elevation. The width and height pairs can have different endpoints.

- **Common shift:** Add the same offset `[+0.50, -0.40, +0.30] m` to every point. Width remains **2.50 m**, curb height remains **+0.15 m**, and the combined relative RMSE is **0.000 m**. The absolute point positions did change.
- **Top below the foot:** Keep the width at **2.50 m** but measure a curb height of **−0.15 m** instead of **+0.15 m**. The height error has magnitude 0.30 m; pooled with the zero width error, the RMSE is **0.212 m**, above the original **0.20 m** limit.

The limit applies to this independent relative check. It is not a complete mission acceptance test, and none of these coordinates are live mission references.

## Time synchronization · Sincronização temporal

The original bilingual Geopédia ([English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1358-L1368), [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1358-L1368)) describes an offset between the sensor clock and the estimated trajectory. The original [camera lookup](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/EstimatedBodyTrajectory.cs#L57-L77) and [LiDAR lookup](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Lidar/KombiProfilerAndOctreeStore.cs#L63-L72) both query at sensor time plus the estimated offset. [Shared calibration](mms.md#mms-04--calibration-f13) keeps that offset separate from the sensor’s position on the vehicle. If the corrected time is outside the logged trajectory, report no usable pose instead of clamping to an endpoint.

On a straight, level teaching pass at **10 m/s** with fixed heading, a pose queried **0.02 s too late** is **0.20 m forward**. An estimated mount **0.20 m too far forward** at the correct time yields the same shift on this pass. At **5 m/s** the same timing error shifts the pose **0.10 m**, while the same mount error still shifts it **0.20 m**. The two speeds distinguish these two effects in this simplified example; they alone do not establish full calibration of a real rig. These values do not define a capture cadence or a mission gate.

## Survey marks and historical geodesy · Marcos e geodésia histórica

The [versioned bilingual entry](../fixtures/historical-geodesy-reference/0.1.0/catalog.json) preserves the original Geopédia’s warning: a mark’s catalogued coordinate and its physical position are separate. Verify a displaced mark before using it as control. The Zero Stone of São Datum is the local position reference; the Old Commerce Clock Bench is the height reference. “Clock Tower” (*Torre do Relógio*) in the original article refers to the same clock benchmark in the [shared landmark catalog](../fixtures/survey-landmark-catalog/0.1.0/catalog.json), not a third mark.

A separate [occupation activity](survey-landmark-occupation.md) can record a visit. Completing it does not establish that the physical mark still occupies its catalogued position or is suitable as control. This read-only reference does not grant that activity, assert a mark has actually moved, or create a new tolerance or acceptance rule. São Datum’s local system and history are fictional; the article assigns no EPSG code.

Registrar uma visita na atividade de ocupação não comprova que a posição física do marco coincide com a coordenada catalogada. Verifique um marco deslocado antes de usá-lo como controle. A atividade de ocupação continua separada deste texto de consulta.

Sources: [original entry registration](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs#L87-L98), [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1466-L1476), and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1466-L1476). The original equipment-level unlock is not enabled or changed by this archival fixture.

This page does not place collectibles or alter unlocks, rewards, routes, or mission controls.

## Time synchronization · Sincronização temporal

The [versioned bilingual article](../fixtures/geopedia-time-sync/0.1.0/catalog.json) preserves the original Geopédia's [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1358-L1368) and [Brazilian Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1358-L1368) explanations. Its example is 0.02 s at 10 m/s, or approximately 0.20 m of along-track displacement in the straight, constant-speed example. That is an illustration, not an acceptance tolerance.

[SCI-02](science.md#sci-02--observation-and-estimation) queries the estimated pose at sensor time **plus** estimated offset. Position is interpolated linearly and attitude uses shortest-path SLERP. Do not extrapolate beyond the valid trajectory. [MMS-04](mms.md#mms-04--calibration-f13) requires rejecting the unobservable case: one constant-velocity pass cannot separate a longitudinal mounting offset from a timing offset. A positive 0.02 s estimated offset shifts the **query** 0.02 s later; it does not tell you the sign of an observed error without a reference.

This optional reference does not calibrate a sensor, approve a survey, or confer the original entry's equipment milestones. It does not change the survey clock, a narrative clock, or the coverage and control gates.

## DMI and zero-velocity update · DMI e atualização de velocidade zero

The [bilingual archive](../fixtures/geopedia-dmi-zupt/0.1.0/catalog.json) preserves the original explanation of a wheel-based distance measurement indicator (DMI) and a zero-velocity update (ZUPT). See the [original article registration](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs#L84-L90) and [detector](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/DmiKalmanAndPpkTrajectory.cs#L125-L189). In the original teaching model, the magnitude of the observed forward speed, angular rate and difference between specific-force magnitude and gravity must each be **strictly below** their stated limits for **at least 2.0 continuous seconds**. Failed evidence resets the duration. An update constrains velocity; it does not establish the position or erase accumulated position error.

For an illustration, report a speed magnitude of 0.03 m/s, an angular rate of 0.005 rad/s and a force mismatch of 0.02 m/s². Two uninterrupted seconds qualify. If the angular rate instead reaches exactly 0.01 rad/s for one segment, that segment fails even if the speed display reads zero. The qualifying duration must begin again. These are sample inputs to illustrate the original thresholds, not a captured trace or a new coupling between a speedometer and the survey estimator. The wet-road factor of 25 multiplies **variance**, so it multiplies standard deviation by **5**, not 25.

This reference does not grant equipment, record a stop, modify weather, or approve a survey. [The existing HIST-06 tunnel rules](progression.md#hist-06--the-tunnel--mission-acceptance-profile) still govern the two recorded portal updates, protected scan custody and independent checks. The central offload platform does not become a portal stop.

## Trajectory drift and uncertainty · Deriva e incerteza de trajetória

The [original bilingual article](../fixtures/geopedia-trajectory-drift/0.1.0/catalog.json) is a read-only São Datum reference for the distinction between the observed navigation trail and the trajectory used to georeference a survey product. The [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1478-L1488) and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1478-L1488) texts match [MMS-03](mms.md#mms-03--integrated-navigation-f05f14): during a GNSS gap the filter propagates its state and covariance from observations, not from the engine's true position.

The [original filter](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Fusion/DmiKalmanAndPpkTrajectory.cs#L477-L479) reports the square root of the sum of three position variances. For example, component sigmas of 0.30, 0.40 and 0.00 m give a 3D sigma of 0.50 m. This is a model uncertainty, not measured error or a 95% radius; age in seconds is distinct from sigma in metres. Reading the archive does not replace product georeferencing, provide a GNSS measurement, change a survey requirement, or advance the campaign.

The [original city navigation display](original-navigation-overlay.md) also records the bounded live trail, the estimate/vehicle symbols and the hide and reload behavior. The prepared 65-second trace is a diagnostic reference, not a product or a new shared navigation requirement.

## LiDAR occlusion and passes · Oclusão e passadas

The [versioned bilingual article](../fixtures/geopedia-lidar-occlusion/0.1.0/catalog.json) preserves the original Geopédia [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1418-L1428) and [Brazilian Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1418-L1428) field advice. A different line of sight can observe a hidden surface; refreshing a preview cannot. This is consistent with [MMS-05](mms.md#mms-05--lidar-and-mobile-point-clouds-f15): occlusion can prevent a return, and display LOD does not supply scientific observations.

For an equal-area example, 10 required cells of 4 m² each give 40 m² of support. Eight observed cells at 10 eligible returns per m² yield 80% coverage and 8 returns per m² over the full area. A second pass that adds usable returns only to an already-covered cell raises mean density but leaves coverage at 80%. If it instead observes another whole cell with enough valid returns, useful coverage reaches 90%. This is a teaching illustration, not a threshold change or a new mission. The [existing viaduct example](hist-07-underside-cloud.md) separately governs return eligibility, its cell grid, and approval. The archive does not enable an equipment unlock, change the product, or write a campaign save.

## Camera calibration · Calibração de câmera

The [bilingual article](../fixtures/geopedia-camera-calibration/0.1.0/catalog.json) preserves the original Geopédia's [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1454-L1464) and [Brazilian Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1454-L1464) bench advice. The original solver requires at least three distinct fitting poses and at least one reserved validation pose. It checks the held-out image RMSE against 1.5 pixels inclusive; the fitted RMSE is reported separately. This matches the [existing calibration spec](mms.md#mms-04--calibration-f13): reserve independent evidence, and keep optical intrinsics separate from mounting geometry. [Original solver setup](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/CalibrationWorkshopAndSolvers.cs#L484-L550) · [Validation and metric](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/CalibrationWorkshopAndSolvers.cs#L605-L654).

In the worked example, a near-perfect fit on the calibration grid still fails validation if the reserved observation misses by 1.20 pixels horizontally and 1.20 pixels vertically: the 2D residual is 1.697 pixels, not 1.20. Combine both squared components before dividing by the **number of observations**, not twice that count. A 0.90-by-1.20-pixel residual is exactly 1.50 pixels and meets this one original limit. Opposite residuals do not cancel. Without a held-out pose there is no validation result. These are prepared residuals, not a re-estimation of camera parameters or a new survey requirement. A passing bench result does not approve a survey, calibrate the rack, unlock equipment, or advance the story.

## LiDAR multiple returns · LiDAR: múltiplos retornos

The [bilingual article](../fixtures/geopedia-lidar-returns/0.1.0/catalog.json) preserves the original description of how one pulse can reach several surfaces. The [original paired scanner](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Lidar/PairedMultiReturnLidarAcquisition.cs#L259-L310) considers at most three successive intersections. It stops at an opaque hit, below 0.1 residual energy, or when it cannot continue within range. Missed detections and repeated target IDs are not extra returns. The return number orders the accepted observations within a pulse.

For illustration only, disable noise and put two distinct vegetation surfaces at 4 m and 7 m, then opaque ground at 11 m. The [original material lookup](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Lidar/LidarMaterialProperties.cs#L11-L25) transmits 40% through vegetation, leaving 0.40 and then 0.16 of the starting energy. The teaching pulse can record all three surfaces; there is no fourth return. This example is not a full waveform, acquired vegetation data, automatic classification, or a new cross-port quality gate. [MMS-05](mms.md#mms-05--lidar-and-mobile-point-clouds-f15) retains the shared, profile-dependent acquisition rules.

## Base, DGNSS, RTK and PPK · Base, DGNSS, RTK e PPK

The [original bilingual Geopédia entry](../fixtures/geopedia-base-rtk-ppk/0.1.0/catalog.json) explains what a known base can correct, why local multipath survives, and why PPK is offline processing rather than a live GNSS state. The archived city description does not promise an autonomous solution when signal or environmental evidence is missing. Nor does the entry require DGNSS or PPK in the portable 0.1.0 slice.

For the shared teaching model use [SCI-03](science.md#sci-03--base-correction-and-solution-quality). The original text mentions ten seconds; the shared timer starts at zero on the first qualifying sample, as already tested by the boundary fixture. The explanatory note in the archive is separate from the original wording. Reading either does not install a base, start a timer, unlock equipment, or change an Office product.

## Lever arm · Braço de alavanca

The [original bilingual entry](../fixtures/geopedia-lever-arm/0.1.0/catalog.json) distinguishes the physical mount from the estimate used to process data. The body-frame offset is a vector in metres, rotated by the vehicle attitude before adding it to the trajectory position, as in [SCI-02](science.md#sci-02--observation-and-estimation). Knowing that a sensor occupies a slot does not reveal its physical offset to the processor.

For this teaching example, keep the same synthetic 0.10 m forward error in the estimated mount. Take the vehicle as level and its initial forward axis as East. The offset appears 0.10 m East initially and 0.10 m North after an active 90° rotation around Up. The magnitude stays the same; a fixed shift along the original map axis would therefore be wrong after the turn. This is an invented diagram in numbers, not a new calibration value, an allowable error, or a mission gate. The [original mount change reference](mount-revision-reference.md) retains its separate observations and revision rules.

[Arnaldo’s original test-track cue](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L670) asks for a return pass. The [bilingual transcript](../fixtures/original-test-track-cue/0.1.0/cue.json) preserves the line as dialogue. A change of heading reorients the body-frame lever arm in the map frame, but a return pass does not by itself guarantee that the full mounting and timing model can be estimated. [MMS-04](mms.md#mms-04--calibration-f13) still requires observable residuals and independent validation. Reading the cue does not start a route or change the current calibration.

## IMU and inertial navigation · IMU e navegação inercial

The [original bilingual entry](../fixtures/geopedia-imu-ins/0.1.0/catalog.json) explains how angular rate informs attitude and observed acceleration drives the six-state position/velocity teaching filter across GNSS gaps. The original [navigation design](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F14-fusao/spec.md#L9-L29) documents growing uncertainty when the receiver loses GNSS. A smooth-looking track is not evidence of a good fix.

The archived article describes the original city's diagnostic mode when it says the imagery and point cloud still used ideal poses. It does not authorize truth poses in shared reconstruction. The original [LiDAR design](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F15-lidar/spec.md#L17-L35) likewise distinguishes the synthetic bench from integrated estimation. [MMS-03](mms.md#mms-03--integrated-navigation-f05f14) and [MMS-05](mms.md#mms-05--lidar-and-mobile-point-clouds-f15) retain their existing requirements.

For illustration only, let a motionless platform report a constant yaw-rate bias of +0.01 rad/s, without a heading observation or correction. Starting at zero error, integration accumulates +0.05 rad after 5 s and +0.10 rad after 10 s. These are synthetic inputs and outputs, not sensor characteristics, a recommended cutoff, or a survey quality claim. The article does not start a replay, change a fix, or approve a survey.

## Boresight · Orientação de montagem

The [original bilingual entry](../fixtures/geopedia-boresight/0.1.0/catalog.json) distinguishes the sensor-to-vehicle rotation from the physical offset of a lever arm. A pure yaw error of 0.001 rad at 100 m produces about 0.10 m of sideways displacement, using 100 sin(0.001) for the cross-range component. This is a fixed-range illustration, not a calibration tolerance.

The [original workshop](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/CalibrationWorkshopAndSolvers.cs#L657-L745) counts distinct plane groups, checks the spread of the normals in a common map frame, and separately checks whether the motion and geometry make the six-parameter fit observable. For example, a floor and two perpendicular walls span all three directions. Three differently angled vertical walls are pairwise nonparallel, but all three normals have zero vertical component, so they fail the normal-spread check. This example follows the [original normal-moment calculation](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/CalibrationWorkshopAndSolvers.cs#L1141-L1161). Passing the normal-spread check does not show that the motion makes the full fit observable, or that independent residuals pass.

The [two original bilingual workshop cues](../fixtures/original-workshop-cues/0.1.0/catalog.json) preserve Arnaldo’s distinction between Arcade assistance and inspecting residuals before taking a suggested Technical step. [MMS-04](mms.md#mms-04--calibration-f13) already requires the same science in both modes. The [original tested workshop flow](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M4CalibrationWorkshopAndSolversTests.cs#L277-L321) distinguishes the interactions; it does not make the fee or the input controls identical. The transcript is not permission to run a fit, charge Coords, certify a batch, or change either mode.

This archived reading does not run the workshop, change the mount, or add a mandatory three-plane mission mechanic to the portable spec. [MMS-04](mms.md#mms-04--calibration-f13) keeps the existing shared observability and independent-validation rules.

## RMSE and independent checks / RMSE e checagem independente

The [original bilingual archive](../fixtures/geopedia-rmse/0.1.0/catalog.json) distinguishes absolute position error from navigation sigma and agreement between passes. The [original quality evaluator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L678-L716) uses the unique eligible checkpoint matches, sums the squared 3D ENU errors and takes the square root of their mean. Fewer than three matches produce an insufficient result without a numeric error, even if the two measured residuals are zero.

For teaching, three independent errors of 0.30 m east, 0.40 m north and (0.12 m east, 0.16 m up) give 3D RMSE of about 0.311 m, not the mean of their lengths. A common +0.40 m vertical bias gives 0.40 m absolute RMSE, while differences between points are unchanged. Two independent points and one fitting target still give only two independent matches. These synthetic offsets are not hidden checkpoints or a pass/fail threshold. The original article recommends spatial distribution; this example does not add a geographic-spread gate. [MMS-06](mms.md#mms-06--products-custody-and-qc-f06f07f12) continues to separate absolute error, precision, and collection completeness.

## Mandatory privacy redaction / Mascaramento obrigatório de privacidade

The [original bilingual archive](../fixtures/geopedia-privacy/0.1.0/catalog.json) distinguishes the authorized masked derivative from the raw survey capture. The [original masking service](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/PrivacyMaskingService.cs#L97-L163) creates a copy and applies the RGB(32,32,32) fill; the [Office evaluator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L835-L849) checks privacy on the submitted selection separately from image validity.

The teaching swatch has six synthetic RGB pixels and two already-authorized positions in the middle column. Copying the swatch and masking those positions changes two derivative pixels and zero originals. This is not an image of a person or storefront. It does not infer mask authorization, replace the [existing thumbnail fixture](hist-01-thumbnail-mask-conformance.md), create a new port thumbnail size, or approve any delivery.

## Exposure, Motion Blur, Glare & Rolling Shutter / Exposição, Arrasto, Ofuscamento e Rolling Shutter

The [bilingual archive](../fixtures/geopedia-exposure/0.1.0/catalog.json) preserves the [original article](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L410-L420) and its distinction between image motion, clipped highlights and the limitations of a frame-integrated effect. Exposure time is how long a row integrates light; sensor readout is the time offset between rows. The same motion can therefore cause blur during exposure and distortion between rows. This reading neither activates a sensor nor selects an exposure.

The numeric example only demonstrates the [existing facade fixture's translational blur](facade-conformance.md), not glare, automatic exposure, or rolling-shutter reconstruction. At the overview, the camera has 160 px focal length, the central panel is 12 m forward, and exposure is fixed at 1/125 s. For lateral speed \(v\), the predicted horizontal smear is \(160|v|/(12\times125)\) px: 3.20 px at 30 m/s fails that fixture's 2 px blur check; 0.32 px at 3 m/s passes that check. Passing blur alone is not acceptance; no coverage, QC, or historical mission rule changes.

## Control targets and independent checkpoints / Alvos de controle e checkpoints independentes

The [bilingual archive](../fixtures/geopedia-control-check/0.1.0/catalog.json) preserves the original Geopédia's [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L422-L432) and [Brazilian Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L422-L432) advice. [SCI-02](science.md#sci-02--observation-and-estimation) permits declared controls in adjustment, but reserves checkpoint references for QC. A didactic replay can explain the withheld truth; it is not another estimator input.

For illustration, fit a −0.20 m translation in the East component using only the declared control. The three independent checkpoints then have East residuals of 0.00, +0.30 and −0.30 m. With other components zero their RMSE is about 0.245 m. Using the second checkpoint's reference to zero its own residual and still counting it appears to reduce RMSE to 0.173 m, but that new number is not independent. Only two unused checkpoints remain, so the original three-match [RMSE reference](#rmse-and-independent-checks--rmse-e-checagem-independente) would report insufficient evidence rather than a new independent RMSE. A fitting target and checkpoint do not become independent just by putting them in different reports. These synthetic numbers add no acceptance threshold, adjustment mode, or story reward.

## Territory attention / Atenção territorial

The [original bilingual Geopédia note](../fixtures/geopedia-territory-meter/0.1.0/catalog.json) explains a distinction in the fictional São Datum map: the number shown for a zone is not an interruption in progress. The [original tracker](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs#L284-L294) classifies a score at the listed level boundaries. For example, 59.99 shows level 2, and exactly 60 shows level 3. The level alone does not tell the player whether anything is pending.

In the prepared comparison, the same recorded score of 60 can still show level 3 in Calm City while interruptions are suppressed. The [original suppression branch](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs#L331-L356) keeps the meter separate from the active state. This matches the [existing faction catalog](gameplay.md#fictional-factions-and-neighborhood-permission): the calm setting is not survey permission or QC, and a territory score does not approve a delivery. This is a read-only display reference; it does not start encounters or add a shared mission rule.

## GNSS sky visibility and DGNSS corrections / Visibilidade de céu GNSS e correção DGNSS

The [original bilingual Geopédia entry](../fixtures/geopedia-sky-dgnss/0.1.0/catalog.json) records the original city's synthetic sky grid and its rental-base teaching model. The [original correction code](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/DgnssBaseStationAndCorrection.cs#L179-L225) applies 0.02 m/km of horizontal baseline as a **per-component standard deviation** for a residual draw, not a fixed amount added to RMSE or a guarantee of positional accuracy. It includes both endpoints of the contracted operating window.

In the prepared example, 3 km of horizontal separation gives 0.06 m of decorrelation sigma even if the base and rover are 40 m apart vertically. A simulated common East error of +0.40 m cancels, but +0.30 m of rover-only multipath remains when the independent error and residual draw are set to zero. A 100–160 s rental includes exactly 100 and 160 s; that checks time eligibility only, not availability, matching epochs, or baseline limits. This is a synthetic illustration, not a calibration for real receivers or a new mission rule.

The existing [SCI-03](science.md#sci-03--base-correction-and-solution-quality) portable prototype keeps its own correction and RTK dwell rules; DGNSS is outside that slice. Reading the archive neither rents a base nor changes a live fix or an Office result.

## Original catalog crosswalk

The [read-only index](../fixtures/geopedia-original-index/0.1.0/catalog.json) lists the 30 article headings registered in the [original Geopédia catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs#L62-L101), in original order and in both languages. It is a source index, not a list of articles currently present in either port.

The index links 21 headings directly to their existing article archives. The [separate reading archive](../fixtures/geopedia-collectible-reading/0.1.0/catalog.json) preserves the original titles, examples, effects, and limits for two historic marks and six projection cards in both languages. The index still links those eight headings to their **collectible** records under the existing names. The article text is not a new unlock, a replacement card, or a survey rule. For example, the Zero Stone text describes the existing five-second occupation; the [occupation fixture](../fixtures/survey-landmark-occupation/0.1.0/cases.json) still owns the hold and award rules. The remaining LiDAR density entry is listed but held; the index does not choose a grid, document a new threshold, or change the current mission-specific requirements. Neither opening the index nor following a source fixture grants a collectible or advances the campaign.

## Original technical LiDAR preview

The [original Technical tablet preview](original-lidar-preview-diagnostic.md) reports scheduled primary rays and retained display points separately. Neither is proof of scientific acquisition, density or a successful delivery.
