# Optional City Hall drainage commissions

The original [PROC-DRENAGEM template](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L414-L423) offers City Hall a feature inventory for the Old Center drainage area. These optional contracts are separate from HIST-02, Lost storm drains, and do not complete it or unlock a platform or story mission.

## Route and evidence

- Both variants start at handcart level 0 and require a camera and basic GNSS. West draws from manholes 01–06 and declares 14 virtual storage units; east draws from 07–12 and declares 16. The [source generator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L460-L543) selects three to six targets from one variant by its seed. Persist the exact offer ID, variant and selected targets once accepted. Two four-target examples are seed 7 (east: 07, 09, 11, 12) and seed 8 (west: 01, 03, 04, 05).
- The normal [city offer](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L237-L249) uses at least 28,800 game seconds to the due time and then another 14,400 before expiry. The [scripted rain delay](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L147-L156) applies only to the HIST-02 story contract, not to the optional board. This does not promise dry weather or require a port to adopt the original clock.
- [Office review](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L278-L317) considers only protected evidence belonging to that contract. A different offer’s observations cannot replace it. Reference checkpoints used for grading must not enter the reconstruction fit. Local route geometry, camera controls and visual presentation are adaptation choices.

## Review and credit

The [playable city requirements](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L17-L51) require **every selected target**, absolute 3D RMSE at most **2 m**, at least **80% usable images**, privacy redaction and a valid delivery format. Do not substitute the starter HIST-02 acceptance rule or the generic offer’s completeness ratio. Targets outside the selected set do not count toward a missing selected target.

A four-target example has a **base** quote of 320 Coords, 95 XP and one City Hall reputation; the final credit can differ. [Settlement](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L406-L442) must not advance story state, and an accepted receipt can credit the career only once. The [fixture](../fixtures/proc-drenagem-offers/0.1.0/offers.json) pins original offers and review boundaries, not a new bonus schedule or a guaranteed purchase budget.

The [expanded fixture](../fixtures/proc-drenagem-offers/0.2.0/offers.json) also pins seed 21 (all six eastern drains) and seed 22 (all six western drains). The generator gives each a base quote of 370 Coords and 105 XP. They are distinct original contracts, not a higher payment for resubmitting the same field batch. A port must collect and protect a fresh batch for the accepted offer and award it no more than once. The shorter examples, original starter platform, and Office quality thresholds are unchanged.

## Compare the original offer clocks

At an example acceptance of 22:00, the standalone generator gives the
western route 00:00 due and 01:30 expiry on the next game day. The eastern
route gives 00:20 and 01:50. The original city board uses 06:00 and 10:00
for either route because it raises both due offsets to eight game hours
and adds four more hours before expiry.

The [prepared inventory clock cases](../fixtures/proc-inventory-clocks/0.1.0/cases.json)
also cover a due time before midnight and an expiry after midnight. They
use the original [route estimates][inventory-routes],
[standalone calculation][inventory-generator] and
[city-board wrapper][inventory-board]. They neither grade a delivery nor
change any story, shared, or port timer.

[inventory-generator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L490-L493
[inventory-routes]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L414-L435
[inventory-board]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L237-L247
