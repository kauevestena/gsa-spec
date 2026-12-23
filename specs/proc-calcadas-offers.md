# Optional University sidewalk commissions

The original [mission specification](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L45-L55) distinguishes the HIST-03 story assignment from the optional `PROC-CALCADAS` template. The University offers **Accessible sidewalk network / Rede de calçadas acessíveis** ([English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L254-L255), [Português](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L254-L255)). Its product is a sidewalk feature inventory from the Old Center. There are no story prerequisites; unlike HIST-03, one variant is starter-compatible.

## Offer and contract identity

- The original [template](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L425-L435) includes two certified routes. `sidewalks_loop_a` starts at bicycle level 1 and draws from segments 01–04; `sidewalks_loop_b` starts at handcart level 0 and draws from 05–08. Both declare basic GNSS, camera and 16 virtual storage units. A seed selects three or four targets from its own route, never from the other route to make up the count.
- The [city board](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L293-L303) tries the next seed once if the first route does not fit the current platform; the [same eligibility is rechecked at acceptance](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L330-L337). In the original city it is the currently mounted platform that must be owned and meet the minimum, not merely a vehicle somewhere in the fleet ([check](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L138-L145)). A port with different staging should check the actual platform used for acquisition, not merely an unlock.
- The [original generator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L460-L543) binds the offer to its route and seed. The base quote is 295 or 320 Coords and 90 or 95 XP for three or four targets respectively, with one University reputation. These are base values, not guaranteed settlement or new balance targets. Persist the accepted route, offer ID and exact target list; rerolling the board or reloading must not replace an accepted assignment.

## Original playable sidewalk geometry

Use the [runtime assembler](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/OldCenterMvpSectorStreaming.cs#L153-L189) for a port that wants the original playable corridor. It places the segments along north 7,400,310 m, every 52 m from east 500,040 m. The older [authored region template](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/content/regions/old-center.json#L788-L799) instead lists seed 3's segment 05 at east 500,125 m, north 7,400,015 m; that is not the streamed playable coordinate. The runtime segment 05 centre is east 500,248 m, north 7,400,310 m.

The [pinned geometry fixture](../fixtures/proc-calcadas-runtime-geometry/0.1.0/segments.json) keeps each segment's three published camera-adjustment controls separate from the withheld curb, back and foot reference coordinates. The curb-to-back horizontal distance is sidewalk width; curb elevation minus foot elevation is step height. The equal marker-height offset cancels in the step; the foot marker's horizontal displacement makes it visible separately and is not part of the step measurement. Only publish the control coordinates to the field camera solver. Keep the withheld reference coordinates in validation, not in the fit or as prefilled player results.

The fixture records the original runtime geometry, not a new requirement to copy coordinates into a different map. It does not alter acceptance gates, adopt the MTA synthetic training coordinate frame, or settle any triangulation-angle question.

## City review versus the generic generator

The generic generator's inventory rules are not the original playable city rules: the [city replaces them](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L237-L247). Its [Office requirements](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L17-L51) require **every selected segment**, at least 80% valid images, valid format, privacy redaction, and relative RMSE no more than 0.20 m, not the generic absolute 2 m gate. The [Office reconstructs from protected selected evidence](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L315-L363); controls support the fit, while checks evaluate it. An incomplete review remains eligible for rework, not partial payment.

Pay the approved optional delivery only once to the career ledger. The [original settlement](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L406-L442) applies story consequences only when a story assignment is active. This commission must not advance HIST-03, award a training payment, unlock the scooter or alter the HIST-04 car purchase gate. This handoff does not adopt the original clock or bonus schedule for a port.

The [offer examples](../fixtures/proc-calcadas-offers/0.1.0/offers.json) and `python -m unittest discover -s tests -p test_proc_calcadas_offers.py` document source-bound identities and platform gating, not native gameplay, scientific acceptance, settlement or payout. Geography and presentation remain adaptation choices. See [HIST-03](progression.md#hist-03--accessible-sidewalk--adaptation-handoff-proposed) for the separate story assignment.

The [coverage examples](../fixtures/proc-calcadas-offers/0.2.0/offers.json) retain those four cases and pin one original seed for each remaining target subset. All four three-segment selections and the full four-segment selection appear for each loop. These ten cases are not a new mission board or a promise of ten guaranteed payouts: the original generator has other seed identities that can select the same segments, and any accepted offer still requires its own verified evidence.

## Compare the original offer clocks

At an example acceptance of 22:00, the standalone generator gives loop A
00:00 due and 01:30 expiry on the next game day. Loop B gives 00:26:40 and
01:56:40, keeping the original seconds. The original city board uses 06:00
and 10:00 for either loop because it raises both due offsets to eight
game hours and adds four more hours before expiry. These are clock
values, not a claim about how many digits the interface shows.

The [prepared inventory clock cases](../fixtures/proc-inventory-clocks/0.1.0/cases.json)
also cover a due time before midnight and an expiry after midnight. They
use the original [route estimates][inventory-routes],
[standalone calculation][inventory-generator] and
[city-board wrapper][inventory-board]. They neither grade a delivery nor
change any story, shared, or port timer.

[inventory-generator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L490-L493
[inventory-routes]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L414-L435
[inventory-board]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L237-L247
