# Data contracts

Use UTF-8 JSON with snake_case, stable case-sensitive content IDs, finite numbers, unique keys and schema_version 1. Versioning applies within each document kind. A portable profile v1 and the legacy GSA SensorProfile v1 are separate contracts. Runtime instance and observation IDs persist through save. Fixture shot IDs are deterministic. Failed observations carry a diagnostic and null coordinate.

| Document | Scope |
| --- | --- |
| [Portable RTK profile](../schemas/profile.schema.json) | Capabilities, sample rate, baseline, openness thresholds, dwell and nominal precision regimes. Rate applies to production. Fixtures inject explicit epochs. |
| [Mission](../schemas/mission.schema.json) and [evaluation](../schemas/evaluation.schema.json) | Datum, safe zone, known base, checkpoint IDs, prerequisites, variants, timing, QC and unlock. The independent assessment geometry lives in the evaluation document. |
| [Observations](../schemas/observations.schema.json) | Rover observations and base entries, with profile, base association, measured antenna height, tick and status. A base log is an ordered collection with one base ID and datum per stream. |
| [Fixture input](../schemas/fixture-input.schema.json) and [expected/results](../schemas/results.schema.json) | Versioned test interchange. Inputs define cases and probes. Expected outputs and adapter evidence share the cases structure and carry distinct metadata. |

Antenna coordinates are measured in the SCI-01 frame. Rover mark coordinates are estimated after pole correction. Nominal sigma describes the profile's solution regime. It is distinct from a residual or observed error bound. Runtime checks additionally reject wrong datum, mismatched base IDs, non-monotone log epochs and comparison of unlike frames. The save backend is engine-owned. Saves retain mission mode, base state and log, accepted shot IDs and coordinates, settling state and durable unlock ledger.

Breaking wire or semantic changes increment the affected schema version. Balance changes or additive fixtures require a new spec release and pinned inputs. Conformance output pins the full input digest as well as the spec version.

## MMS extensions

The existing wire contracts remain scoped to release 0.1.0. New MMS profile, observation, trajectory, product, contract and QC schemas must be versioned separately, with explicit sample IDs, physical timestamps, calibration and processing revision, and references accessible only to the evaluator. See [MMS requirements](mms.md). Do not overload the portable RTK mission schema to represent an MMS contract.

## Planned scientific exports (E1)

The [original F20 export reference](original-export-reference.md) records the proposed fictional coordinate anchor, LAS quantization, trajectory CSV fields and protected-product boundary. This remains an expansion, not an implemented export or a first-contract requirement.
