# Cross-engine conformance

This protocol and its 13 cases apply to release 0.1.0 (foundational control survey). Passing it is not MMS product acceptance. The additional MMS gates in [MMS requirements](mms.md) require a new versioned fixture package and separate playable evidence; existing evidence remains valid for its original pin.

## Run protocol

Each implementation pins this package to a release and commit. Give its fixture adapter the JSON [cases](../fixtures/inputs.json), [profile](../content/profile.json), [mission](../content/mission.json) and, only inside the evaluator or test harness, [evaluation references](../content/evaluation.json). Run the same acquisition, state, estimator and QC services that normal play calls. The adapter can inject semantic observations and time in place of the map, clock and input device. Keep expected output out of the tested code.

Export one JSON result per implementation using the [results schema](../schemas/results.schema.json). Set implementation to gsa-mta or gsa-ota, revision to the implementation commit, runtime to the engine build identifier, and spec_version to the pinned spec release. Obtain input_sha256 with `python3 tools/check.py --input-digest`. The digest uses SHA-256 over the concatenation of the raw SHA-256 digests of fixtures/inputs.json, content/profile.json, content/mission.json and content/evaluation.json in that order. Use case IDs as keys in cases, and emit a record per probe. Include the exact output fields defined below. Test reruns use isolated state except for explicit reload actions.

```sh
python3 tools/check.py --results mta-results.json
python3 tools/check.py --results ota-results.json
```

Both results must pass against the same digest and spec release. Exact comparisons apply to identifiers, enums, ticks, integer counts, booleans, nulls and arrays of IDs. Absolute tolerance is 1e-6 m for coordinates (including large absolute ENU) and 1e-8 for unitless or other float values. Integer-valued physical measurements can be serialized as JSON numbers of either representation. The tolerance is a test budget, separate from instrument error and mission QC limits. Compatibility cases are optional. A compatibility case included in a result must pass.

## Adapter cases and probe definitions

| Case | Requirements | Input and observable output |
| --- | --- | --- |
| frame-heights | SCI-01 | Convert the supplied absolute coordinate to engine space and back through the real adapter. Report the resulting enu_m, local_enu_offset_m in ENU axis order, geoid_m and orthometric_height_m. |
| lever-and-yaw, boresight, timing-and-range, interpolated-attitude | SCI-02 | Apply the declared sensor and body transforms. For each sensor time, report enu_m and valid. Out-of-range output is null and false. |
| rtk-boundaries | SCI-03 | Advance epochs in order with the previously supplied inputs held between epochs. Use new inputs at the epoch before determining the state at that tick. Report solution, dop and sigma_m. Missing/unavailable epochs have null DOP and sigma. |
| base-correction | SCI-03 | Process the supplied base and rover observations once with the paired base reading and once with that correction absent. Report correction_enu_m (null when missing) and the pole-reduced mark_enu_m. |
| rtk-applied-precision | SCI-03 | Inject the same standard normal draw vector into all three regimes. Multiply it by the profile sigma for each regime and add it to the simulated antenna observation. Subtract the observed shared error only in the two corrected regimes. Reduce the pole height and report mark_enu_m for each. Use a base reading with zero independent and local error. |
| base-occupation | PLAY-01 | Feed each timed eligibility sample and command. Start only on a start command. Reset on a failed condition. Validate horizontal distance against base_radius_m. Report state and reason. Reason precedence is unsafe_zone, no_sunlight, on_foot_required, equipment_missing, outside_mark. |
| checkpoint-quality | SCI-04 | For each submission, evaluate its shot projection as preaccepted fixed shots. De-duplicate shot IDs. Use the latest accepted shot per mark for recollection, in supplied order here. Reject a checkpoint used as control. Report status, completeness, rmse_3d_m and reason. Missing or invalid checks suppress RMSE. |
| mission-hazardous, mission-calm | SCI-03/04, PLAY-01–04, MIS-01 | Replay the operation stream defined below with the mission content. Report its probe-specific accepted_mark_ids, interrupted, base_active, reason, status, rmse_3d_m, base_log_preserved, unlock_id and unlock_count fields as applicable. |
| facades-payment | SCI-04 compatibility | Evaluate the upstream facades example facts. The coverage limit/excellence pair is 0.90/0.98 and the valid-image pair is 0.80/0.98. Use all supplied predicates and the SCI-04 settlement rule. Emit status, quality_margin, stars and payment_coords. |

Accepted mark IDs are sorted. Return null for the absence of a reason. Missing QC checkpoints use missing_checkpoints, contaminated controls use checkpoint_used_as_control and the over-limit case uses rmse_limit. Conflicting records for one shot ID are invalid. The fixture deliberately repeats an identical record.

## Mission trace operations

The trace drives a fresh mission assuming both receivers are equipped. The adapter injects a virtual trajectory that visits the safe base, then the checkpoint marks, using engine-independent environment observations. Each event has an integer tick, op, optional probe label (null when no result is requested), and data object. Except for the parameters shown here, data is empty.

| Operation | Semantics |
| --- | --- |
| start_base / finish_base | On foot on the eligible sunlit control. Start setup, then advance through full dwell and inject a valid base observation. Supply measured base antenna height of 2 m. |
| begin_fix | Enter a valid GNSS interval, with openness 0.8 and a compatible receiver within baseline. Start fix dwell after clearing any scripted interruption. Correction has shared [2,−1,0.5] m antenna error across the scripted window. |
| begin_shot | Start stationary occupation at data.mark_id with fix already eligible. Outside setup, mark moves in this fixture hold openness and base link constant, except during the scripted interruption. |
| finish_shot | Observe at the occupied mark with a measured rover pole height of 1.5 m, the shared error above and an added east error of data.east_observation_error_m. Commit with data.shot_id if valid. An event after interruption skips acquisition and reports occupation_interrupted. The acquisition harness may use geometry to synthesize the antenna observation. Estimation uses the observation and base correction only. |
| hazard | Interrupt the current occupation and clear fix dwell in hazardous mode. Base remains active and previous shots survive. Ignore the disruption in calm mode. |
| submit | Run QC and settle once if approved. For an already settled mission, emit already_settled with the original unlock and a count of one. |
| save_reload | Persist through the implementation's normal save layer and load into a new session. At the restored probe, verify base log contents, accepted shot set and settlement state survived. |

The first submit has too few marks in both variants. The hazardous run also records the cancelled exposure and retries after regaining fix. Both variants end with the same admitted positions, independent RMSE and unlock count.

## Playable evidence

Each implementation also records a run starting from its normal game entry point. Exercise eligible and ineligible setup, expose both float and fix states, interrupt and retry fieldwork, view QC, save/reload and commit the unlock once. Complete the calm variant using the same targets and QC. Record the command or procedure, commit/runtime, variant, required-case result file, and concise playable evidence. Run platform-specific smoke tests in the corresponding repository. These steps establish playable integration beyond a passing fixture adapter. No engine run has been accepted by this package.
