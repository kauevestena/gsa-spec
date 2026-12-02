# GSA

Engine-independent specification · Initial draft 0.1.0 · 2 December 2026

GSA is a surveying game about re-establishing geodetic control across hazardous terrain. Carry a GNSS base and rover to a sunlit safe zone, occupy a known mark, then collect and validate rover measurements beyond the safe zone. Accepted survey work opens the next region.

| Repository | Responsibility |
| --- | --- |
| `gsa-spec` | Shared requirements, survey models, mission and data contracts, deterministic fixtures and conformance protocol |
| `gsa-mta` | Multi Theft Auto implementation using a compatible GTA San Andreas installation supplied by the player |
| `gsa-ota` | Standalone Godot implementation. Open Theft Auto is the preferred starting point, pending review of the exact upstream and redistribution terms. |

The original GSA project is a separate upstream reference. This draft defines a narrow common prototype and a backlog of reusable modules. Terms **must** and **required** apply to the 0.1 prototype unless a section is marked candidate, compatibility or deferred.

| Start here | Contents |
| --- | --- |
| [Scientific model](specs/science.md) | ENU and height conventions, information boundaries, GNSS, RTK, quality control |
| [Fieldwork loop](specs/gameplay.md) | Safe zones, base installation, hazardous fieldwork, recovery |
| [Mission progression](specs/progression.md) | First shared mission, calm variant, follow-on milestones |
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
