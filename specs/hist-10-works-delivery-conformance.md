# HIST-10 · Original Port worksite Office review

City Hall commissions a LiDAR survey of the Port worksite in [Ghost Construction](progression.md#hist-10--ghost-construction--briefing-handoff). The [original perimeter](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/PortWorksSurvey.cs#L21-L34) orders the independent sides south, east, north, west. The [Office review](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PortWorksQuality.cs#L30-L55) requires at least 90% covered cells on **each** side in addition to the underlying cloud review. Exactly 90% passes the side check. A survey with 360 of 400 cells covered can still fail if one side has 89 of 100.

Cloud quality alone cannot pass delivery. The original review also requires at least one qualifying field upload, plus a nonempty set of protected batches and eligible returns. At the input boundary, the [original caller](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityPortWorksSurvey.cs#L88-L102) counts a protected batch only if it records a field pad and contains a calibrated slice from this worksite. An Office-only upload does not satisfy the field gate. The [original test](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/PortWorksQualityTests.cs) separately checks a missing side, a complete cloud without a field upload, and delivery with both.

The [inputs](../fixtures/hist-10-works-delivery/0.1.0/inputs.json) use prepared counts, already-evaluated cloud quality before the extra side gate, and an already-qualified upload count. They do not infer transfer eligibility from a tag or re-evaluate density, independent panels, physics, survey routes or a port-specific acceptance profile. Contradictory witness cases intentionally separate the original format, upload and quality predicates; they are not valid field data. Read [expectations](../fixtures/hist-10-works-delivery/0.1.0/expected.json) only after computing the review. Run `python -m unittest discover -s tests -p test_port_works_delivery.py`.

The [original scientific sample query](hist-10-works-office-window-reference.md) specifies which scientific returns enter the cloud calculation before these delivery gates.

The [original survey-cell calculation](hist-10-works-office-density-reference.md) supplies the covered and total cell counts for each side.

The [original height panel calculation](hist-10-works-office-panels-reference.md) supplies absolute and relative vertical quality separately.

This reference does not start HIST-10, award Coords, unlock a vehicle, or validate a playable port.
