# Mobile Mapping Systems: product requirements and staged acceptance

## Scope and authority

GSA is a mobile mapping game. The original [vision](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/visao.md), [models](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/modelos.md) and [feature index](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features/README.md) are the design reference. This document restores product scope without changing the released control-survey fixtures. Requirements below govern the new engines in increments; none are claimed implemented merely by passing 0.1.0.

### MMS-01 — First playable product: facade mapping

- A contract defines target facade support areas and stable feature IDs, required deliverables, quality limits, price and accessible acquisition routes. Begin with an affordable moving camera platform (handcart, bicycle or equivalent), not a high-end MMS van.
- Accept the job, equip a camera, traverse a route, capture at different viewpoints, download observations, reconstruct using measured rays and estimated poses, inspect QC, recollect, and deliver for payment.
- Pose may use an explicitly labelled ideal or noisy teaching provider in the first slice; no hidden true object depth is supplied to reconstruction. A single view can count as photography but not a triangulated 3D feature.
- Show coverage gaps and insufficient parallax or invalid imagery, not just a score. Duplicate observations do not increase coverage. Persist the observations, contract and settlement; a reload or repeated delivery cannot duplicate payment.
- Calm and ordinary variants share targets, limits, rewards and science. Interruption cancels affected acquisition, not already committed observations. No combat requirement.

### MMS-02 — Camera and photogrammetry (F04/F07)

For camera-frame coordinates [right, down, forward], require z>0. With normalized x=X/Z, y=Y/Z and r²=x²+y², apply radial scale 1+k1*r²+k2*r⁴ and project u=fx*x_distorted+cx, v=fy*y_distorted+cy. Use the declared image bounds. Record intrinsics, calibration revision, physical sample time, measured feature coordinates, exposure and estimated pose provenance. Acquisition owns visibility and true geometry. Reconstruction owns calibrated inverse rays and estimated camera poses, never true feature coordinates or true depth. Triangulate from at least two distinct views. Use the [shared convergence gate](camera-conformance.md#convergence-gate): the smaller angle between the ray lines, ignoring orientation, must be at least 5°, and both closest points must be forward of their cameras. Reject degenerate or insufficient views with a diagnostic. Account for blur, clipping, occlusion and privacy masks before qualifying observations. Synthetic imagery is acceptable for the first teaching slice if explicitly labelled; visual screenshots alone are not scientific observations.

### MMS-03 — Integrated navigation (F05/F14)

Use time-stamped GNSS position/quality, IMU specific force and angular rate, DMI longitudinal speed, and optional declared control. Integrate gyro attitude; correct gravity only when stationary and heading only when observed. Use the original six-state position/velocity filter with acceleration input and uncertainty propagation, GNSS updates, DMI with slip-dependent variance and stationary ZUPT with explicit eligibility. Preserve uncertainty and unavailable states through GNSS gaps; never substitute the engine truth pose into the estimator. Raw observations survive live processing; PPK uses logged time-matched base observations and reruns estimation/smoothing without new draws. Document approximations and profile values. RTK and control training provide supporting infrastructure rather than mandatory setup for every contract.

### MMS-04 — Calibration (F13)

Maintain distinct physical and estimated mounting, intrinsics and offsets. Apply SCI-02 on estimated trajectory. Calibration adjusts estimated parameters from observable residuals and declared controls; impacts can alter physical mounting without revealing truth. Support independent validation and preserve calibration versions. Reject unobservable configurations (e.g. constant velocity alone cannot separate longitudinal lever arm from timing offset). Arcade assistance runs the same science as Technical. The [original rack move reference](mount-revision-reference.md) shows how a changed physical mount, stale estimate, and earlier acquisition revision remain separate. See the [original workshop reference](original-workshop-reference.md) for the original observability rejections, held-out limits, and separate service-fee/undo example; it does not certify a port or establish a shared price.

### MMS-05 — LiDAR and mobile point clouds (F15)

Progress from the original L4 façade-facing fan to multichannel scanning and richer vehicle rigs. [D-14](decisions.md) fixes the [canonical L4 geometry](original-l4-facade-fan.md) to the original executable scan pattern (not the previous downward fore/aft interpretation). Schedule channel/azimuth/time in physical time, independent of rendering FPS; simulated acquisition raycasts at the scheduled pose or reports a dropped sample if history is unavailable. Raw return records include ID, sensor direction, measured range, time, intensity and return number. Apply profile limits, incidence, materials, weather and occlusion to generation. Georeference with estimated poses and calibration; regenerate derivatives from original returns after processing. Chunk/stream immutable observations with bounded memory. LOD is presentation only and cannot change scientific density, coverage or precision. No invented points to fill gaps.

### MMS-06 — Products, custody and QC (F06/F07/F12)

Keep raw observations, estimated trajectory, calibration, product revisions and evaluation geometry separate. Products include facade imagery/geometry, feature inventory, pavement and point clouds. Coverage is clipped useful support area of valid observed cells divided by required support area; density is distinct valid returns per useful m²; absolute 3D RMSE uses independent correspondences (at least three where required); relative precision uses point-to-plane residuals across passes. Missing data yields insufficient, not zero error. Required image quality, privacy and format predicates gate delivery; no compensatory score. Recalculate after filtering and recollection. Apply SCI-04 margin/settlement for applicable legacy contracts and persist a unique delivery ledger.

### MMS-07 — Fleet and progression (F03/F08/F10)

Progress from entry-level mobile cameras to panoramic vehicle imaging, integrated GNSS/IMU/DMI, profiler, multichannel LiDAR and advanced rigs. Contracts and equipment unlocks are based on delivered product quality, with explicit capabilities and reachable targets. Exact prices, tier balance and adapted map/story are engine-local unless a shared fixture specifies them. Scientific exports are an expansion, not a prerequisite for the first contract.

## Cross-engine acceptance backlog

Gate A has a [versioned camera fixture package](camera-conformance.md). Gate B has a [versioned facade contract replay](facade-conformance.md). Gates C through F are proposed fixture boundaries. Add versioned schemas, explicit inputs/expected values and checker support before making a new conformance claim. Use deterministic injection and analytical expectations; independent references stay outside estimators.

| Gate | Proposed deterministic cases | Playable acceptance |
| --- | --- | --- |
| A: camera kernel | Pinhole at center and off-axis; radial distortion; behind-camera invalid; two nonparallel rays recover a known point; parallel/low-parallax/behind-ray invalid | None for pure kernel; both adapters use same conventions |
| B: first facade contract | Valid multi-view acquisition; missing coverage and recollection; rejected images; duplicate ID; approved delivery and reload exactly once | Normal entry, move between viewpoints, capture, process, review gaps, recollect, deliver in both variants |
| C: navigation | GNSS loss and recovery; DMI slip; stationary ZUPT; covariance growth during outage; PPK no future/unpaired corrections; truth isolation | Drive through obstructed segment and inspect estimated trajectory and uncertainty |
| D: calibration | Known lever arm/boresight/time perturbation, observable recovery, degenerate rejection and held-out check | Calibrate then repeat a pass and compare residuals |
| E: LiDAR | Plane range and transform; schedule independent of FPS; faster traverse reduces density; occlusion/no return; reload/LOD invariant QC | Drive profiler and multichannel routes, view gaps, reprocess and deliver |
| F: career | Fleet capability gating, contract feasibility, repeat/reload settlement, calm equivalence | Earn and buy next platform, revisit new product type |

Analytical starter checks for gate A (0.2.0 camera fixtures): fx=fy=100, cx=cy=50, X=1,Y=0,Z=2 -> [100,50] (undistorted). With k1=0.1,k2=0, -> [101.25,50]. Use image dimensions 200x200. Two estimated rays originating at [0,0,0] and [2,0,0], directed toward [1,0,5], intersect at [1,0,5] with adequate convergence. Inverse projection and reconstruction must not read that expected point. Geometry tolerance 1e-6 m; other floats 1e-8 unless a versioned fixture states otherwise.

## Implementation sequencing and ownership

1. Shared spec: release camera/contract schema and fixture extension after review. Keep 0.1.0 regression immutable.
2. MTA: add pure Lua camera kernel and analytical tests, then server-owned acquisition and contract service; use MTA movement and visibility adapters, no proprietary assets in Git. Client handles input and presentation. Validate MTA runtime independently.
3. OTA: prioritize the [GTA III-inspired first playable block](https://github.com/kauevestena/gsa-ota/blob/main/docs/look-and-feel.md) under [D-13](decisions.md). Integrate the facade contract into that block and pass the OTA visual and driving review before broad MTA feature catch-up. Keep the existing Godot camera and facade checks. Verify the exact Open Theft Auto upstream, license, assets and standalone distribution before importing upstream material.
4. Original GSA: remains its own working game, not a rewrite target. Use existing implementation and tests as references; cross-engine reuse must respect licensing. No requirement to change its mechanics to match the control tutorial.
5. Subsequent PRs: navigation, calibration and LiDAR in bounded increments. Preserve scientific and gameplay acceptance evidence separately.

Headless tests cannot establish interactive engine behavior, performance or human playability. Record commit, runtime, test inputs, command, result and playable procedure independently. Gate A records kernel results per adapter. Playable acceptance begins at Gate B.
