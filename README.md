# GSA

Engine-independent specification · MMS-first direction · Existing conformance release 0.1.0

GSA is an educational open-world Mobile Mapping Systems (MMS) game. Players accept mapping contracts, choose and upgrade mobile platforms and sensors, acquire geospatial observations while moving, process and georeference products, evaluate their quality and earn rewards. Portable GNSS/RTK and control surveys support mapping; they are not the main campaign. Hazards affect fieldwork and access, not the scientific acceptance criteria.

| Repository | Responsibility |
| --- | --- |
| `gsa` | Original from-scratch Godot/C# MMS game and engineering reference |
| `gsa-spec` | Shared requirements, survey models, mission and data contracts, deterministic fixtures and conformance protocol |
| `gsa-mta` | Multi Theft Auto implementation using a compatible GTA San Andreas installation supplied by the player |
| `gsa-ota` | Standalone Godot implementation. The original GTA III's look and feel is its highest development priority. Open Theft Auto remains the preferred candidate, pending upstream and redistribution review. See [D-13](specs/decisions.md). |

The original GSA is the MMS design reference. The 0.1.0 fixture package is a foundational control-survey training slice, not the product MVP. The MMS-first requirements and staged acceptance plan below govern subsequent development; the shared MMS suites cover the [0.2.0 camera kernel](specs/camera-conformance.md) and [0.3.0 facade contract replay](specs/facade-conformance.md). Existing 0.1.0 inputs, expected results, schemas and checker remain unchanged.

| Start here | Contents |
| --- | --- |
| [Scientific model](specs/science.md) | ENU and height conventions, information boundaries, GNSS, RTK, quality control |
| [Original bilingual glossary](fixtures/original-bilingual-glossary/README.md) | 31 source terminology entries, definitions and usage notes; read-only reference |
| [Original expanded city layout](specs/original-city-layout.md) | 8 km² gross envelope, source-pinned avenue dimensions, regional IDs and 190 m Commerce façade witness; not native traversal evidence |
| [Original M0 region catalog](fixtures/original-m0-regions/README.md) | Three technical proxy regions, areas, surfaces and feature IDs; not playable map geometry |
| [MMS requirements and roadmap](specs/mms.md) | Product scope, first mapping contract, sensor progression, scientific gates and PR boundaries |
| [Fieldwork loop](specs/gameplay.md) | Safe zones, base installation, hazardous fieldwork, recovery |
| [Mission progression](specs/progression.md) | Control training and MMS campaign sequencing |
| [Original collectible coordinates](specs/original-collectible-coordinates.md) | Fictional landmark/card positions and daily egg candidate rotation, not port placement |
| [Original fleet quotes](specs/original-fleet-quotes.md) | Exact campaign vehicle prices, reputation discounts and city story gates |
| [Optional drainage commissions](specs/proc-drenagem-offers.md) | Original City Hall route offers and Office review boundaries |
| [Optional Central Park photo commissions](specs/proc-parque-offers.md) | Original insurer, calm routes and photo-review boundaries |
| [Optional Serra utility inventory](specs/proc-energia-offers.md) | Original foothill and ridge offers, protected photos and Office review |
| [Optional Serra earthworks handoff](specs/proc-obras-handoff.md) | Original generator versus single-sector city transfer and Office review |
| [Optional municipal pavement handoff](specs/proc-pavimento-handoff.md) | Original Van-only regional offers, city clock, transfer and Office review |
| [Optional Port tunnel offer handoff](specs/proc-tunel-handoff.md) | Original generator witnesses and disabled unsupported city row |
| [Data contracts](specs/data.md) | Profiles, missions, observations, save and evidence exchange |
| [Conformance](specs/conformance.md) | Adapter protocol, traceability, pass criteria |
| [Upstream mapping](specs/upstream.md) | Reuse, adaptation and engine ownership |
| [Open decisions](specs/decisions.md) | Discussion outcomes, provisional parameters, outstanding decisions |

## Verify

Requires Python 3.10+ and the dependency listed in `requirements.txt`.

```sh
python3 -m pip install -r requirements.txt
python3 tools/check.py
python3 tools/check.py --results /path/to/adapter-results.json
```

The first command after installation checks the checked-in documents, data and fixture expectations. The results command checks one implementation's submitted evidence against the same suite. See [the conformance protocol](specs/conformance.md) for engine integration and parity criteria.
