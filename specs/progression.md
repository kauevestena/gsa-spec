# Mission progression

## MIS-01 · First shared mission

`control-outpost-01` is a synthetic scenario and the first vertical slice. Both engines implement its semantic layout and action sequence from [the mission record](../content/mission.json). Original visuals and paths may differ if the declared marks and fixture environment can be reproduced.

| Beat | Playable objective | Acceptance |
| --- | --- | --- |
| Brief and prepare | Learn the difference between a known control and a check mark. Equip both receivers. | Control coordinates supplied only for the base. |
| Reach and establish | Reach the safe outpost and set up the base. | Exposed setup fails. A full eligible occupation creates a correction source. |
| Occupy checkpoints | Acquire three independent checkpoints, including one beyond the safe zone. | An interruption cancels a pending shot. Regaining RTK fix allows retry. |
| Check and rework | Evaluate the product and show missing data or failed residuals. | Insufficient or failed surveys grant no unlock. Recollect without inflating counts. |
| Settle and advance | Submit the accepted control survey. | Both variants unlock `control-outpost-02` once, including after reload. |

The prototype sets a single-epoch shot at completion after a 120-tick occupation (2 seconds), with fix maintained throughout. This duration and the 0.10 m QC limit are initial test and balance values. Evaluation references are loaded in the harness or QC module, separate from navigation and estimation. Coordinates of checkpoint landmarks can be used to place world geometry, but the estimator cannot read them back from the scene.

## Candidate progression

1. Extend coverage by establishing a second controlled base with longer traverses and ambiguous routes.
2. Introduce canopy or obstruction and deliberately limited corrections. Plan redundancy and quality recovery before advancing.
3. Complete an interconnected survey network across regions with stronger hazards and independent checks. Introduce network adjustment and validation criteria through a later specification.

Reuse the legacy five-beat mission structure, explicit dependencies, calm option and idempotent rewards. Existing HIST and procedural mission IDs remain upstream IDs. Their geography, fleet unlocks, and contracts can provide optional missions after adaptation. They do not gate the first shared prototype. `control-outpost-02` is a reserved successor ID only.
