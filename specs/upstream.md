# Upstream reuse and engine ownership

Reviewed [GSA revision ab7a620b5b3b36f842cc22016d9abe2a8a838aad](https://github.com/kauevestena/gsa/commit/ab7a620b5b3b36f842cc22016d9abe2a8a838aad). Direct reuse here refers to requirements and behavioral compatibility.

| Disposition | Existing requirement | Destination and source |
| --- | --- | --- |
| Direct | F02-01, double ENU, local datum and distinct h/H. | SCI-01 and frame fixtures. [F02](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features/F02-mundo/spec.md) |
| Direct | Separate generation, estimation, georeferencing and evaluation. Lever arm, boresight, offset and invalid extrapolation. | SCI-02 and transform fixtures. [Interfaces](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/interfaces.md) · [Models](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/modelos.md) |
| Direct | F05 shared versus local GNSS errors, known-base correction, availability, fix dwell and log retention. The upstream M4 test covers 0.15 m float and 0.03 m fix nominal sigma. | SCI-03 and explicit state and observation fixtures. [F05](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features/F05-gnss/spec.md) · [M4 tests](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/tests/Gsa.Core.Tests/M4WorldCar360AndRtkTests.cs) |
| Adapt | F05 five-second on-foot base setup, rental/DGNSS and vehicle-tier RTK. | PLAY-01/02 uses 30-second safe-zone setup and portable owned receivers. Use horizontal baseline and exact tick boundaries. Rental, DGNSS and PPK are deferred. |
| Direct | F06 QC truth separation, completeness, mandatory thresholds, redaction, margin and settlement. F12 idempotent persistence. | SCI-04, prototype mission and optional facades fixture. [F06](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features/F06-contratos-cq/spec.md) · [Examples](https://github.com/kauevestena/gsa/tree/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/examples) · [F12](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features/F12-persistencia/spec.md) |
| Adapt | Stable IDs, UTF-8 JSON v1, capabilities, mounting, region ownership and cross-reference validation. Legacy gnss-basic is navigation-only. | Maintain conventions, define portable RTK profile/mission contracts separately. Existing JSON Schema is a direct candidate for legacy contracts, which require additional cross-field validation. [Content](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/content/README.md) · [Contract schema](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/content/schemas/contract-v1.schema.json) |
| Adapt | F10 five beats, calm equivalent, dependencies and feasibility. HIST-01 to HIST-11, procedural contracts, fleet tiers and region access. | Keep equivalent calm route and mission patterns. Adapt the original mapping-contract and fleet progression as the main campaign. [F10](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features/F10-missoes/spec.md) |
| Core MMS reuse | F04 pinhole/triangulation, F07 office processing, F13 calibration, F14 IMU/DMI/ZUPT, F15 LiDAR and F20 exports. | Required staged MMS capabilities (exports remain an expansion). See [MMS requirements](mms.md); define versioned portable fixtures before claiming cross-engine parity. Upstream library coverage and playable integration differ. [Project README](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/README.md) · [Feature specs](https://github.com/kauevestena/gsa/tree/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/features) |
| Adapt verification | Analytical, statistical, adapter, content and playable checks. Existing xUnit tests and CI are platform evidence. | Run shared fixtures and then verify each implementation's normal playable entry point. [Validation](https://github.com/kauevestena/gsa/blob/ab7a620b5b3b36f842cc22016d9abe2a8a838aad/specs/validacao.md) |

## Legacy campaign and lore traceability

The following is a reference inventory from [original GSA revision bb4b6fc](https://github.com/kauevestena/gsa/commit/bb4b6fc15fde66c893e6b1059a47b3425388e0f4), not a new mandatory campaign order for either adaptation. D-08 leaves exact adaptation open; D-11 establishes MMS-first scope and D-13 is OTA-specific presentation policy. Keep original stable IDs as cross-reference keys when proposing adaptations.

| Original reference | Existing design | Adaptation question |
| --- | --- | --- |
| [F10 / HIST-01–04](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md) | Commerce Street facades, lost drains, accessible sidewalks and avenue signs; cart → bicycle → scooter → car. | Map the training facade slice to the eventual story without silently equating synthetic 12 m² coverage with the original 20-facade mission. Preserve feasible platform unlocks. |
| [F10 / HIST-05–08](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md) | Bus corridor panoramas, tunnel with ZUPT/control, viaduct with distinct h/H, rainy avenue; car, Kombi and pickup tiers. | See the proposed [HIST-05 handoff](progression.md#hist-05--bus-corridor--adaptation-handoff-proposed) for separate inventory and full-product gates. HIST-06–08 still need shared acceptance; navigation and LiDAR core tests do not establish playable parity. |
| [F10 / HIST-09–11](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md) | Shifted boundary marks, clandestine construction site and final city survey across four regions. | Decide how to adapt the narrative, hazard/recovery events, checkpoints and final-sector delivery without revealing evaluation truth. |
| [F16](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F16-faccoes/spec.md) | Five fictional factions: Sindicato do Marco Torto, Cartel do Cimento, Máfia do Mapa Velho, Sociedade da Terra Plana and MapaFácil S/A. Neighborhood associations are legitimate interlocutors, not antagonist factions. | Adapt identities and noncombat narrative consistently; preserve the calm alternative and distinguish observation corruption from changes to scientific QC rules. |
| [F18](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md) | Gimbalina humor, historical landmarks, projection cards, optional challenge, Daguerreotype filter and post-campaign point-cloud view. | Decide what to port and when; cosmetic filters must remain separate from scientific outputs. Preserve idempotent rewards and campaign-dependent unlocks. |

### Evidence boundary

The current shared [facade replay](facade-conformance.md) tests acquisition, coverage, rejection, recollection and settlement; it does not certify HIST-01 story completion, lore coverage or the full campaign. MTA's documented synthetic training and OTA's Depot and street routes are distinct playable-integration targets, not by themselves contradictory versions of the story.

For future mission adaptation proposals, record the legacy ID, original source revision, adapted objective and prerequisite/unlock mapping, scientific product and QC gate, calm-mode equivalence, recovery and persistence behavior, and separate automated versus interactive playtest evidence. Mark unselected adaptations as open rather than inventing canonical replacements. See [D-08 and D-11–13](decisions.md).

## Engine-local work

| Area | gsa-mta | gsa-ota |
| --- | --- | --- |
| Runtime | MTA resources, Lua, client/server authority and replication, GTA San Andreas bootstrap | Godot project/scenes, scripts/nodes, importer, saves and standalone exports |
| Geo adapter | Determine axis, heading and world-unit mapping through anchor tests. Keep rebasing isolated from recorded ENU. | Map axes and rebase. For a 1 m/m scale and the original convention, local coordinates are [E−E0, h−h0, −(N−N0)]. |
| Presentation | MTA HUD, cutscenes, input, NPC and world integration | Godot HUD, nodes, shaders, camera/LiDAR rendering, NPC, streaming and assets |
| Verification | MTA resource lifecycle, authority and playable smoke | Godot headless adapter, runnable export and playable smoke |
| Rights | Specify compatible player-supplied installation and asset boundaries | Verify upstream code and asset terms and run standalone without GTA San Andreas |

UI, input, rendering, physics, assets, storage backend and performance budgets stay engine-local. Their scientific effects cross the adapter as semantic inputs. Existing C# types and Godot scene hierarchies are implementation references.
