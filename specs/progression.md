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
