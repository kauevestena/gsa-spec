# Mission progression

## MIS-01 · Control-survey training slice (0.1.0)

`control-outpost-01` is a synthetic scenario and foundational GNSS training slice. Both engines implement its semantic layout and action sequence from [the mission record](../content/mission.json). Original visuals and paths may differ if the declared marks and fixture environment can be reproduced.

| Beat | Playable objective | Acceptance |
| --- | --- | --- |
| Brief and prepare | Learn the difference between a known control and a check mark. Equip both receivers. | Control coordinates supplied only for the base. |
| Reach and establish | Reach the safe outpost and set up the base. | Exposed setup fails. A full eligible occupation creates a correction source. |
| Occupy checkpoints | Acquire three independent checkpoints, including one beyond the safe zone. | An interruption cancels a pending shot. Regaining RTK fix allows retry. |
| Check and rework | Evaluate the product and show missing data or failed residuals. | Insufficient or failed surveys grant no unlock. Recollect without inflating counts. |
| Settle and advance | Submit the accepted control survey. | Both variants unlock `control-outpost-02` once, including after reload. |

The prototype sets a single-epoch shot at completion after a 120-tick occupation (2 seconds), with fix maintained throughout. This duration and the 0.10 m QC limit are initial test and balance values. Evaluation references are loaded in the harness or QC module, separate from navigation and estimation. Coordinates of checkpoint landmarks can be used to place world geometry, but the estimator cannot read them back from the scene.

## Main campaign progression

The next shared playable milestone is a camera-based mobile mapping contract (MMS-01 in [MMS requirements](mms.md)), not a chain of control-outpost missions. Start with an affordable handcart or bicycle camera platform, then introduce vehicle-mounted panoramic imaging, GNSS/IMU/DMI navigation and progressively richer LiDAR and calibration equipment. Contracts drive progression through acquisition, processing, QC and delivery. Control surveys and portable base setup support these products when needed; they may also be optional tutorials or contracts.

Reuse the legacy five-beat structure, fleet tiers, calm option and idempotent rewards. The original campaign's exact geography and story adaptation remain engine decisions subject to shared design. `control-outpost-02` remains the reserved successor ID required by the existing 0.1.0 fixtures; it does not define the MMS campaign order.

## HIST-01 · Commerce Street Facades — adaptation handoff (proposed)

Reference the original [mission record](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/missions/HIST-01.json), [facade contract](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/contracts/facades.json) and [successor mission](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/missions/HIST-02.json). This proposal preserves their semantic progression while leaving the final map, presentation and balancing open under D-08. It does not supersede the released Gate B fixture or claim the story is implemented.

**Campaign identity:** HIST-01 / contract_hist_01, Act 1, City Hall client, Old Center / Commerce Street, dry-day introductory facade photography, starting cart or capability-equivalent platform, camera and basic GNSS, no story prerequisites. Teach control versus independent check observations. The original mission has no hostile variant and no vehicle unlock; HIST-02 unlocks after accepted delivery, and HIST-02 is the mission that unlocks the bicycle. No requirement to purchase a car or complete the RTK training first.

| Beat | Legacy event | Proposed acceptance in each adaptation |
| --- | --- | --- |
| Proposal | board_opened | Offer the job on a fresh campaign; acceptance does not require a previous story completion. |
| Preparation | contract_accepted | Provide or highlight the affordable camera platform and required controls; identify the target area and product. |
| Technical discovery | control_point_observed | Explain control versus check observations; withhold independent evaluation truth from estimation. |
| Setback/correction | qc_rework_required | Diagnose coverage, invalid images and missing targets; guide recollection and privacy redaction when needed. Do not force a fake QC failure when a valid product already exists. |
| Delivery/consequence | contract_delivered | Apply accepted delivery once, unlock HIST-02 once, and preserve both effects after reload and skipped scenes. |

### Story acceptance versus training acceptance

The original image contract lists twenty required facades (facade_01–facade_20), at least 90% unique area coverage on its declared support with 2 m cells, at least 80% valid images, all required features present, privacy redaction and valid gsa_bundle_v1 format. Partial delivery is disabled. Its base reward is 400 Coords, 100 XP and 2 reputation; due/expiry are 21,600/27,000 seconds with late penalties. These are source reference values, not new universal balance values. Any changes to target count, product, thresholds, format or progression require an explicit adaptation record; map coordinates and presentation may differ.

Gate B 0.3.0 instead uses three synthetic panels, 12 m² of support, 1 m² cells and independent 3D RMSE. Its 400-Coords payout is a training ledger result, not evidence of the original image contract settlement. Preserve the existing replay and training saves; do not silently promote their settlement into HIST-01 completion or double-pay a story delivery. If an engine reuses its training workflow, it must explicitly identify the separate story contract and provide a story-specific acceptance record. MMS-01 reconstruction remains a training requirement; do not claim the original image contract requires RMSE when it does not.

### Bounded implementation and acceptance tasks

- MTA: keep the current synthetic facade training available. Add a separate mission identity and idempotent successor unlock in a future small PR; then integrate the story targets, image product and missing QC predicates. Evidence must include an actual MTA client run, not only mocked server calls.
- OTA: preserve the Depot practice and vehicle street contract and their saves. Introduce story identity and cart-accessible story entry without requiring vehicle ownership or replacing the D-13 visual priority. Evidence must include human visual/driving review separately from scripted routes.
- Both: verify fresh start eligibility, missing-target rejection, successful recollection, privacy/format rejection, no reward on partial delivery, repeat/reload idempotency and skipped-scene unlock. Ordinary/calm entry must preserve scientific criteria and progression. No mandatory hazard is introduced into this calm legacy mission. Record actual target count, thresholds and any accepted deviations before claiming HIST-01 parity.

Open: exact geography and story target geometry; whether/how the original image bundle is exposed in each engine; localization and scene/audio assets; reward/time balancing. The [proposed shared story replay 0.1.0](hist-01-conformance.md) tests the mission/settlement state independently from the existing scientific replay; adapter evidence remains pending. See [MMS gates](mms.md), [Gate B](facade-conformance.md) and [legacy traceability](upstream.md).

## HIST-02 · Lost storm drains — adaptation handoff (proposed)

Source records: [mission](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/missions/HIST-02.json), [City Hall contract](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/contracts/hist-02-drainage.json) and [Old Center region](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/regions/old-center.json).

| Requirement | Adapter acceptance |
| --- | --- |
| Entry | Offer `HIST-02` only after accepted, committed `HIST-01` delivery in the same campaign. A failed delivery, training payout or uncommitted save leaves the offer locked. A cart or camera/GNSS-equivalent starting platform is sufficient. |
| Product | `contract_hist_02` delivers a `feature_inventory` of distinct `manhole_01`–`manhole_12` targets. An adapter using synthetic geometry may preserve the 15 m spacing in a portable teaching route. Record its placement and observation model. |
| Weather | Announce rain in ordinary mode and model a drop in image usability. The player can recover by adjusting exposure or recollecting. Calm uses dry acquisition and the same acceptance thresholds and progression. |
| QC | Require at least 90% completeness (11 of 12 distinct features), at least 80% usable images, absolute 3D RMSE at most 2 m on at least three independent check correspondences, validated `gsa_bundle_v1` format and privacy redaction. Keep check coordinates out of estimation. |
| Settlement | Reject partial delivery. Use the base teaching reward of 400 Coords, 100 XP and 2 reputation for a complete approved product. Award it once and unlock bicycle purchase eligibility and `HIST-03`. Skipped presentation and reload preserve those effects. |

Keep the inventory and reward ledger separate from facade training. For acceptance, replay a failed rain-affected submission, mitigation, approval and reload in ordinary mode, and approval in calm mode. Verify that the bicycle purchase unlock follows accepted HIST-02 delivery. Native client playtesting, final geography and time-based reward balancing remain open.

## HIST-03 · Accessible sidewalk — adaptation handoff (proposed)

Use the original [mission](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/missions/HIST-03.json), [University contract](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/contracts/hist-03-sidewalks.json), and [relative-check evaluator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L719).

| Requirement | Adapter acceptance |
| --- | --- |
| Entry | Accepted HIST-02 delivery unlocks the offer and bicycle purchase. Require an owned campaign bicycle or equivalent platform for HIST-03 acquisition. Validate ownership after reload and account changes. |
| Acquisition | Inventory the curb heights and sidewalk widths of `sidewalk_seg_01`–`sidewalk_seg_08`. Supply local control planes and targets for adjusting the camera passes. Reserve separate checkpoint observations for QC. |
| QC | Require all eight segments to satisfy 90% completeness, at least 80% usable images, privacy redaction and a valid `gsa_bundle_v1`. Relative RMSE must be at most 0.20 m. Compute it from differences between estimated and reference pair measurements, using horizontal distance for width and ordered height difference for curb height. A report with no usable check pairs is insufficient. |
| Settlement | Apply the teaching base reward of 700 Coords, 125 XP and 2 reputation once, then unlock scooter purchase and HIST-04. Preserve the unlock after reload. |

Exercise a failed unadjusted pass, recovery using published controls, and reevaluation using the same withheld check pairs. A common translation of both endpoints leaves a relative measurement unchanged. Include a differential error that exceeds 0.20 m so the fixture distinguishes a biased absolute position from a failed relative survey. The final site, reference geometry and native client evidence remain open.

## HIST-04 · Avenue Traffic Signs — adaptation handoff (proposed)

Use the original [mission](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/missions/HIST-04.json), [City Hall contract](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/contracts/hist-04-signs.json), and [Old Center feature locations](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/regions/old-center.json).

| Requirement | Adapter acceptance |
| --- | --- |
| Entry | Offer HIST-04 after committed HIST-03 delivery. Acquisition requires an owned campaign scooter or declared equivalent. Unlocking purchase and owning the scooter are separate steps. |
| Acquisition | Inventory `sign_01`–`sign_12` using two separated camera positions per sign. Provide published corridor controls, and keep independent sign-spacing check pairs out of the fit. Model reflective glare as a recoverable image-quality obstacle. An oblique view or recollection can restore legibility. |
| QC | Require all 12 signs to meet 92% completeness, at least 85% usable images, relative spacing RMSE at most 0.15 m, privacy redaction, and valid `gsa_bundle_v1` format. A missing sign or absent valid check pairs blocks settlement. Ordinary and calm use the same criteria. |
| Settlement | Record 900 Coords, 180 XP and 10 reputation once at the teaching base reward. Accepted delivery closes Act 1 and unlocks car purchase and the Port and Waterfront sectors. The original contract has no immediate successor mission ID. |

Verify that capture can recover from glare without loosening the survey thresholds, and that delivery, replay and reload preserve the unlocks. Actual sector access, geography and native client playtesting remain open.

## HIST-05 · Bus Corridor — adaptation handoff (proposed)

The original [campaign specification](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md), [playable corridor guide](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-hazards.md) and [360° quality parameters](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/parametros.md#sensores-e-qualidade) describe different acceptance stages. Preserve both; this handoff does not select an exact adaptation under D-08 or claim playable parity in either engine.

| Beat | Shared source facts and proposed adapter acceptance |
| --- | --- |
| Brief and prepare | HIST-05 opens Act 2 after HIST-04; the original minimum is a car. For an adapter, use an owned camera-capable car or higher qualifying platform. The original route uses the Port and Waterfront bus lane, open for surveying from 10:00 to 16:00 in game time. Outside the window, guide the player to wait or return; do not record a closed-lane traversal as a valid survey pass. |
| Acquire and rework | Initialize vehicle navigation, capture six-face panoramas from separated positions, and unload the observations. Keep target stops and independent survey checks distinct. Incomplete evidence prompts recollection rather than settlement. |
| Intermediate inventory gate | The original playable autonomous slice requires all six stop signs and absolute RMSE at most 6 m. Passing that gate is evidence of the inventory slice only. |
| Full corridor product | The original target is continuous corridor coverage of at least 95%, at least 90% valid images, and absolute RMSE at most 0.5 m with corrected positioning or controls. Keep independent check truth out of estimation; require coverage evidence for the corridor, not just six stop observations. |
| Deliver and advance | The original playable delivery grants Kombi purchase eligibility subject to 20 City Hall reputation. Distinguish eligibility from ownership; record delivery and eligibility at most once and preserve them after reload and skipped scenes. Do not infer an automatic purchase. |

Replay a closed-lane attempt, an open-window collection with a missing stop, and an approved inventory that still fails full-product acceptance for incomplete continuous coverage. Replay a corrected/control-aided full product with independent checks and verify settlement after reload. If provided, ordinary and calm entries must preserve the same declared acceptance stage and progression. Exact geometry, time/reward balancing and native client evidence remain open.

## HIST-06 · The Tunnel — mission acceptance profile

Keep the original HIST-06 rules for this mission only. For HIST-06 delivery, use the two vertical error measures below instead of the generic absolute and relative error measures in [MMS-06](mms.md#mms-06--products-custody-and-qc-f06f07f12). Do not require both sets of error measures. Other surveys retain their existing shared requirements. The [Act 2 catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L33-L40) specifies a 200 m tunnel survey in the Port with a Kombi as the minimum platform. The original [playable guide](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-hazards.md#L54-L56) and [corridor evaluator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/LidarCorridorQuality.cs#L9-L60) define this acceptance profile:

| Gate | Required evidence |
| --- | --- |
| Custody and stops | Process protected LiDAR batches for this contract. Eligible slices have recorded tunnel ranges and a calibrated rack. Require at least one protected batch and one eligible slice, with a recorded zero-velocity update (ZUPT) at each of the two portal stops. Pending data, a photo or two readings at the same stop cannot satisfy this gate. See [office processing](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortTunnel.cs#L16-L32) and the [tunnel predicates](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PortTunnelQuality.cs#L15-L27). |
| Coverage and density | At least 90% of useful 2 m-grid road cells must have at least 5 distinct valid returns per m². Independently require mean density of at least 5 returns per m² across the useful road area. Coverage is a fraction of useful cells, not a fraction of points. See the [coverage and density calculations](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PointCloudAndPavementQualityEvaluator.cs#L121-L185). |
| Absolute vertical error | At each of the three independent interior check plates, calculate RMSE of the vertical point-to-plane residuals. Each plate must pass at 0.20 m or less. Do not pool plates, compare the largest single residual to this limit, or substitute paired 3D point error. See the [per-plate evaluator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PointCloudAndPavementQualityEvaluator.cs#L371-L425). |
| Relative vertical error | Estimate each plate height as the mean height of at least five eligible returns with distinct sample IDs. Compare signed height differences for adjacent plate pairs against their references. RMSE over the two difference errors must be 0.10 m or less. A missing plate estimate is insufficient evidence. This is not between-pass surface agreement. See the [plate estimates and pair definitions](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/LidarCorridorQuality.cs#L41-L60) and [pair evaluation](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PointCloudAndPavementQualityEvaluator.cs#L430-L479). |

There are no GNSS fixes under the roof. The original office reprojects returns using pose estimated from recorded range observations and the mount; the interior check plates are withheld from that pose solution. This profile does not resolve whether the adaptation should author separate positioning controls at the tunnel mouths.

All gates must pass. The original [LiDAR smoke scenario](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityLidarCaptureSmoke.cs#L149-L187) checks incomplete delivery, reload, recollection, pending evidence excluded from review and one-time settlement after approval. The [photo-only regression](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L358-L382) must not credit HIST-06. These are source scenarios, not results for either port. Navigation or LiDAR training alone does not complete this mission. The [vertical QC fixture](hist-06-vertical-conformance.md) isolates the two error measures, the [coverage fixture](hist-06-coverage-conformance.md) checks the independent coverage and density gates and their recollection locations, and the [custody fixture](hist-06-custody-conformance.md) checks protected slice selection and distinct portal evidence. Full-profile and native playable evidence are still outstanding.

### Bind the office review to one protected evidence view

For one HIST-06 review, the office reads the active contract's committed protected LiDAR batches and selects their calibrated slices with tunnel-range observations once. Reconstruct the scientific cloud from that same immutable slice view using the recorded ranges, captured mount and returns. Evaluate coverage, density and the plate checks on that cloud, and read the distinct portal ZUPT tags from those same selected slices. The metrics and tags may use different subsets: a portal stop does not have to contribute points to the road cells or check plates. No protected LiDAR batch means no review; a protected batch with no eligible slice cannot pass the format gate. See the original [office path](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortTunnel.cs#L16-L32), [cloud construction](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityLidarCapture.cs#L100-L112), [georeferencing](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Persistence/CityLidarSlice.cs#L38-L45) and [tunnel evaluator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PortTunnelQuality.cs#L15-L27).

A composed review must not combine independently supplied metrics and tags from different evidence, even if their batch names or numerical values match. A future adapter acceptance replay should reject good metrics from an older, pending or different evidence set paired with the current stops. It should also accept split collection passes as inputs to one review once both batches are protected and eligible. The existing three synthetic fixtures test individual gates, not this binding; the ports may choose how to preserve one trusted evidence view.

## HIST-07 · Viaduct Inspection — height-form handoff

In the original [Act 2 catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L33-L47), a Kombi is the minimum platform for surveying 100 m under the Port viaduct deck. This handoff and its [synthetic height-form fixture](hist-07-height-conformance.md) cover the separate vertical-reference form, not the cloud geometry acceptance profile.

| Requirement | Original-compatible handoff |
| --- | --- |
| Keep the references distinct | Show three published height-form controls, `V01`–`V03`, with their reference ellipsoidal height and fictional geoid separation. They are separate from the three underside check panels used for cloud quality. See the [original controls and panels](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/PortViaductSurvey.cs#L24-L36) and [office form](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortViaduct.cs#L21-L69). |
| Validate the two heights | For each required control exactly once, report finite values for ellipsoidal `h` and orthometric `H = h − N_g`, in separate labelled fields. Use the fictional São Datum model from [SCI-01](science.md); `N_g` is geoid separation, not the northing. Check each field against its own expected value to within 0.02 m; the derived `H` is not supplied as an answer. Missing, duplicate or swapped entries cannot pass this gate; do not change its tolerance in Calm City. See the [original completeness check](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PortViaductQuality.cs#L21-L29) and [height validator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act2CampaignAndAdvancedTemplates.cs#L82-L117). |
| Correct without reacquisition | An accepted cloud with swapped heights requires a form correction, not another field pass. Preserve the protected observations and form draft across reload; review the corrected form against the same observations. A valid form alone does not approve an incomplete cloud. See the original [rework and reload smoke scenario](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityViaductDeliverySmoke.cs#L65-L101). |

In the original campaign, approved delivery unlocks Serra and the pickup's story requirement once. The [fleet shop](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Economy/FleetShopAndProgression.cs#L73-L81) still requires 40 global reputation to buy the pickup; it is not awarded to the player. These are original progression facts, not port completion or purchase evidence.

## HIST-08 · Night of Rain — briefing and recovery handoff

City Hall commissions a roadway point cloud during a rainy night. The original [Act 2 catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L33-L39) makes a pickup the minimum platform; the [contract](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L358-L366) names City Hall as the recipient, and the [campaign script](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L261-L262) assigns Inspector Bia as the lead speaker. The mission teaches how to recover usable pavement measurements from rain-affected LiDAR, not how to bypass the weather.

- **Keep the rainy night.** The original job starts at 21:00 under rain. Calm City suppresses hostile interruptions, not the rain or its effect on the measurements; both variants keep the same contracted product, filter requirement, rewards and progression. See [weather setup](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityWaterfrontRainSurvey.cs#L18-L39) and the [original Calm comparison](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityRainSurveySmoke.cs#L31-L46).
- **Make rework actionable.** Offload in the field and select the rain filter in the Office. The original filter uses return intensity and nearby observations, not the simulator's hidden rain label. If an uploaded survey only lacks the recipe, reprocess the same protected observations. If the report still shows missing sections, recollect those sections and upload again. Reprocessing and reload must preserve the raw upload. See the [playable recovery guide](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-hazards.md#L62-L64) and [original rain smoke scenario](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityRainSurveySmoke.cs#L72-L102).

The [isolated rain-filter fixture](hist-08-rain-filter-conformance.md) tests the original recipe against synthetic protected inputs. This handoff does not select region scope or a geometric acceptance profile, or certify a port's playable mission.
