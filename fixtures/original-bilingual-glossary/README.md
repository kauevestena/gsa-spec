# Original bilingual GSA glossary

The [versioned CSV](0.1.0/glossary.csv) reproduces the original [localization glossary](https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/content/localization/glossary.csv) byte for byte (Git blob `ac30cc1b1b7f39c352438739a47784cc9dda4df0`). It has 31 stable identifiers, Portuguese and English term labels, both definitions, and the original Portuguese usage note for each term. Preserve that order and do not substitute a newly translated note for the source. The CSV is a read-only terminology reference, not a progression or localization-engine contract.

The [shared science](../../specs/science.md) and [MMS](../../specs/mms.md) rules supply the precise scientific meaning and remain unchanged. In particular:

- Coverage is the union of valid useful support, not the provisional green field map; overlap uses the [original larger-footprint denominator](../../specs/geopedia-survey-reference.md#moving-faster-can-reduce-overlap) and distinguishes missing geometry from measured zero.
- The original DGNSS note's 0.02 m/km is contextual to the original rental-base residual model, not a universal deterministic error or a change to the prototype's RTK correction conditions. RTK is didactic; PPK is offline.
- The generic density definition agrees with distinct valid returns per useful square metre. It does not identify a particular grid, and does not resolve the outstanding density-grid choice or unlock the held Geopédia article.
- Independent checkpoint QC, estimator uncertainty, territory attention and masked products remain separate from truth, hostile execution and raw evidence. The glossary changes none of their gates.

Reading or matching a term grants no article unlock, mission progress, reward, sensor output or acceptance result. The existing [article crosswalk](../geopedia-original-index/0.1.0/catalog.json) and progression rules remain separate.
