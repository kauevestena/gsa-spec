# HIST-11 · Original finale sector review

City Hall commissions a pavement profile of the **contracted** roads in [The Great Survey](progression.md#hist-11--the-great-survey--finale-handoff). The original [four-sector manifest](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/FullCityAndGeodeticNetworkAssembler.cs#L166-L172) keeps the Old Center, Port, Waterfront and Serra separate.

**Before starting the delivery review:** if the van still has any pending LiDAR returns, the [original Office asks Elias to upload them first](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurvey.cs#L94-L103) and does not run review or settlement on that attempt. This remains true after earlier uploads cover all four sectors. It is an entry gate, not a change to the separate rule about which observations count toward review. Use the pending sector’s matching upload pad; do not clear the buffer merely to pass the gate.

At this Office boundary, a sector has uploaded evidence only if **protected** batches tagged for that sector contain LiDAR slices. An empty batch, a different tag or observations still in the vehicle do not fill the gap. The sector then passes only when both its point-cloud and pavement-profile evaluations pass. The original [review](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/FinalCityPavementQuality.cs#L9-L64) requires all four sectors to pass; [a separately matched upload](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/FinalCityPavementQuality.cs#L161-L212) does not stand in for either quality check. Four batches can fail if two cover one sector and another has nothing. Report IDs in the original manifest order, independent of upload order.

The [inputs](../fixtures/hist-11-sector-delivery/0.1.0/inputs.json) supply prepared cloud/profile verdicts, not sensor samples. Some witnesses intentionally supply positive verdicts without matching uploads to check that a port does not confuse synthetic quality, pending records, or unrelated evidence with sector protection. Read [expectations](../fixtures/hist-11-sector-delivery/0.1.0/expected.json) only after computing reviews. Run `python -m unittest discover -s tests -p test_finale_sector_delivery.py`.

This reference does not generate or verify physical observations, choose thresholds or geometry for a port, authenticate tags at capture, perform settlement or unlock the finale. The original [end-to-end smoke](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurveySmoke.cs#L92-L140) separately checks the wrong-sector upload, reloading protected evidence, and actual settlement.

The [original corridor geometry reference](hist-11-sector-geometry-reference.md) gives the four drive lanes, check patch heights and three-dimensional pad boundaries separately from this prepared acceptance review.

The [field selection reference](hist-11-sector-field-reference.md) describes how the original van chooses a lane and validates its matching upload pad before this review.

The [Office input-preparation reference](hist-11-sector-office-preparation.md) explains which uploaded slices, points and camera frames reach the quality evaluators.

The [pavement station fit](hist-11-sector-pavement-fit.md) gives the original centred plane, sample and gap rules, and simulated roughness calculation before sector-wide pavement QC.

The [per-sector pavement quality review](hist-11-sector-pavement-qc.md) applies the original coverage and independent RMSE gates to supported station observations.

The [original cloud footprint and density](hist-11-sector-cloud-grid.md) keeps useful cell coverage and mean density separate after sample selection.

The [composed cloud replay](hist-11-sector-cloud-replay.md) combines exact sample identity, footprint metrics and the two independent patches without mission settlement.

The [Office summary roll-up](hist-11-sector-report-rollup.md) selects each worst prepared row without averaging across sectors and keeps the recollection areas associated with the separate reports.
