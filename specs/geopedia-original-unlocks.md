# Original Geopédia unlock chronology

The [original catalog][catalog] registers 30 entries. The [original article index](../fixtures/geopedia-original-index/0.1.0/catalog.json) is a **read-only** crosswalk; reading it must not grant entries. The [original unlock reference fixture](../fixtures/geopedia-original-unlocks/0.1.0/cases.json) separates the original book's persistent entry IDs from educational preview, collectible tracking and campaign rewards.

- Calling the original milestone coordinator for M1, M2 and M3 on an empty book adds 2, 4 and 2 noncollectible entries respectively. The 8 landmark and projection-card entries are excluded from milestone-only calls, even though registered with M3. This matches the [original unit test][m3tests]. The dedicated card and occupation rules remain separate.
- Calling the advanced platform-level coordinator with level 2 adds none; level 3 adds 9 M4 entries, level 4 adds 4 M5 entries, and level 5 adds 1 M6 entry. The accepted argument domain is 0–6 inclusive. A lower level after a higher one does not remove any IDs. Repeated calls only count newly added IDs; export and restore retain the existing set. The milestone routine can also add entries registered with an advanced milestone if called explicitly.
- In the original city, switching to an enabled vehicle invokes the advanced coordinator using the target platform profile's level ([source][switch]); merely reading a paragraph is not switching equipment. The city invokes M2 after a successful delivery settlement, not before ([source][delivery]). The prepared coordinator replay does not prove that every milestone is currently invoked by a particular engine or that the original city is fully playable in either port.

The replay ends with 22 noncollectible IDs, leaving the other 8 for their separate original acquisition routines. It preserves the identifier for the held LiDAR density heading without choosing its content, measurement grid or mission acceptance rule. The advanced unlock threshold is not a new requirement for shared missions, nor does this reference authorize an account write, award, collectible, equipment purchase or changed progression.

[catalog]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs#L62-L159
[m3tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M3MvpClosureAndGateTests.cs#L29-L60
[switch]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1816-L1840
[delivery]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L406-L417
