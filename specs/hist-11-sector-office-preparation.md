# HIST-11 · Original Office input preparation

The [original Office](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/FinalCityPavementQuality.cs#L45-L54) groups **protected** batches by their upload sector, then reads their LiDAR slices. An uploaded slice still counts as an upload if its rack needed calibration, but its points and camera frame do not enter the quality inputs. Pending vehicle data are not included.

For [a sector review](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/FinalCityPavementQuality.cs#L160-L190), georeference the eligible slices. Keep points no more than 0.4 m vertically from the authored **surface** at their own easting and northing, not merely from the driving elevation or sector start height. Drop returns marked as synthetic rain for this original finale review. This is **not** the separately playable [Night of Rain filter](hist-08-rain-filter-conformance.md), which must not inspect the rain flag.

The cloud evaluator receives all points that pass this first filter and separately applies its footprint and check planes. The pavement-profile fitting input additionally assigns points to one-metre bins. Easting includes the west start but excludes the east end; northing is within 1.25 m of the centreline, including the edges. The east endpoint is still in the first-filter cloud input but is not assigned to profile bin 64. Keep the associated pavement frames from calibrated slices even when an individual protected slice contains no LiDAR return.

The [fixture](../fixtures/hist-11-sector-office-preparation/0.1.0/inputs.json) begins after range and mount reconstruction; sample points are already in the common ENU frame. [Expected outputs](../fixtures/hist-11-sector-office-preparation/0.1.0/expected.json) contain sample IDs before cloud QC, the camera frame IDs, and station-bin membership. The uncalibrated Port upload and still-pending Waterfront collection intentionally lead to different upload states but neither yields samples. The Serra probe distinguishes the sloping surface from the flat-start shortcut.

Run: python -m unittest discover -s tests -p test_finale_sector_office_preparation.py. This reference does not sample, fit, scientifically approve, upload, or complete the campaign.

For the subsequent cloud-only check, see the [independent reference patches](hist-11-sector-cloud-planes.md).
