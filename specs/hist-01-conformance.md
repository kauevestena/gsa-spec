# HIST-01 progression replay 0.1.0 (proposed adaptation)

This isolated story-state fixture supplements the [HIST-01 handoff](progression.md) and does not replace [Gate B](facade-conformance.md) or certify Gate F. It tests mission identity and settlement, not facade geometry, acquisition, actual QC or engine playability.

Run the same [inputs](../fixtures/hist-01-progression/0.1.0/inputs.json) from a fresh campaign for each variant. The adapter must not read [expected probes](../fixtures/hist-01-progression/0.1.0/expected.json). Snapshot after each operation. State is available, active or completed; report story-only reward totals and sorted unlock lists. Fresh state has no rewards or unlocks. The fixture uses base rewards with no penalties or bonuses; training rewards remain separate.

| Operation | Semantic result |
| --- | --- |
| inspect | Report fresh availability without requiring other missions. |
| training_settled | Notify the campaign of a distinct training settlement; it must not start or complete HIST-01 or add story rewards. |
| start | Accept the available story mission with the entry platform. |
| skip_scene | Skip presentation without blocking progress. |
| deliver | Reject a wrong contract, a not-started mission or failed QC; a valid active story delivery commits rewards and unlocks HIST-02, never the bicycle. A repeat reports already_settled without changes. |
| reload | Serialize and restore the actual campaign state before reporting restored. |

QC pass/fail is injected at the trusted product-service boundary solely for this trace. An adapter must not expose a client-controlled approval switch in gameplay. The independent story product still requires the criteria documented in the handoff. A reload must use real serialization, not reuse the same object. Report actual adapter revision and runtime, not the checker self-test.

Run `python tools/check_progression.py` to validate the package and `python tools/check_progression.py --input-digest` for the SHA-256 of inputs.json. Submit evidence following the [schema](../fixtures/hist-01-progression/0.1.0/schema.json) and run `python tools/check_progression.py --results progression-results.json`. All probe fields must match exactly. No engine has been certified by the package self-test; interactive story acceptance remains separate.
