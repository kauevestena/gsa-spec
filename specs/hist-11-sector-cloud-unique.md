# HIST-11 · Original Office cloud sample identity

Before the [Great Survey](progression.md#hist-11--the-great-survey--finale-handoff) cloud evaluator sees points for footprint cells and [independent check patches](hist-11-sector-cloud-planes.md), it makes a stable pass over the already prepared samples. Keep the original [scientific sample selection](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/PointCloudAndPavementQualityEvaluator.cs#L286-L313):

1. Skip a null entry. Reject a SampleId already seen. Otherwise remember the ID **before** checking the spatial key.
2. Build a key from the physical acquisition timestamp in nanoseconds (seconds × 10⁹), the three map ENU coordinates in units of **10 μm** (metres × 10⁵), and the return number. Round each scaled time or coordinate to the nearest integer, ties to even, as in the original double-precision operations. Do not round the return number.
3. If the key is already retained, reject the new point but leave its ID marked as seen. Otherwise retain its original record and key. Keep submitted order and do not snap or average the stored measurements.

A repeated ID does not reserve a second spatial key. The same position can contribute a different time or return number and a spatial duplicate cannot contribute another count. The raw report count includes null and rejected entries; the unique count does not. This is the evaluator's own selection, not a definition for visual LOD, encoding the ID in the sensor, or storage-side compaction.

The [prepared inputs](../fixtures/hist-11-sector-cloud-unique/0.1.0/inputs.json) are ordered rows `[fixture label, SampleId, physical seconds, east m, north m, up m, return number]` or null. Fixture labels distinguish records only; canonical decimal strings represent exact original signed integer IDs without losing precision in JSON/Lua. The [expected output](../fixtures/hist-11-sector-cloud-unique/0.1.0/expected.json) checks non-reuse of a spatially rejected ID, signed coordinate and timestamp ties, all ENU axes, return number, and distinct adjacent IDs above the exact double-integer range. No density, mission or settlement action is assessed here.

Run `python -m unittest discover -s tests -p test_finale_sector_cloud_unique.py`.
