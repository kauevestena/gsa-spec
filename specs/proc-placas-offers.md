# Urban corridor traffic signage · Sinalização viária de corredor urbano

`PROC-PLACAS` is the original optional traffic-sign inventory in the Old
Center, commissioned by the map company (`map_company`). Use the original
[English title][en] and [Brazilian Portuguese title][pt]. It is not the
HIST-05 Bus Corridor mission or the University's optional sidewalk inventory.
The [original mission design][design] lists it separately; the
[authored generator][generator] requires no story prerequisites.

| Original route | Selected signs | Minimum mounted platform | Declared storage |
| --- | --- | --- | ---: |
| Western corridor | 3–6 from signs 01–06 | Level 2, scooter or higher | 20 |
| Eastern corridor | 3–6 from signs 07–12 | Level 0, starter handcart eligible | 24 |

Both routes require a camera and basic GNSS. The [original city board][board]
tries the next seed once if the first offer does not fit the current
platform. It checks the [currently mounted, owned platform][mount] again
at acceptance. For example, seed 0 offers the western route. A player on
their starter handcart can instead receive seed 1, the eastern offer for
signs 08, 10 and 12. This does not change the existing scooter purchase gate,
the platform price, or the starter loadout.

A three-sign offer quotes **295 Coords and 90 XP**; a six-sign offer quotes
**370 Coords and 105 XP**. The original generator also quotes one point
of client reputation. These are base quotes, not guaranteed settlements.
Keep each accepted offer's ID and selected sign IDs together.

## What the original city checks

The [playable city][city-review] replaces the standalone generator's
85% completeness and absolute 2 m requirement. It requires **every
selected sign**, at least **80% usable images**, privacy redaction,
a valid delivery format, and **relative RMSE no greater than 0.15 m**.
The [inventory reference][pairs] compares 3D distances between adjacent
entries in the selected-ID list. It does not fit published sidewalk
controls or compare every possible pair.

For example, seed 0 selects signs 02, 04 and 05. The reference pairs
02–04 and 04–05, not 02–05. A uniform shift can preserve both distances
while all coordinates are wrong in absolute terms. The
[quality evaluator][metric] computes relative RMSE over available finite
pairs; finding zero relative error on 02–04 still does not excuse missing
sign 05. No available pair gives insufficient data.

### Prepared 3D checkpoint exercise

The [six synthetic coordinate cases](../fixtures/proc-placas-offers/0.1.0/relative-pairs.json) use seed 0's exact selected IDs but fictional ENU positions, not the original map or the disputed historical HIST-04 spacing. Each original pair is 5 m. Raising sign 05 by 2 m leaves the horizontal lengths unchanged, but the second 3D distance becomes √29 m and the combined relative RMSE is approximately 0.272 m, failing the 0.15 m limit. Removing sign 04 leaves **no adjacent selected pair**; never bridge 02 directly to 05. Removing only sign 05 leaves one exact pair, so relative RMSE is zero but the complete inventory still fails. A common translation preserves both relative lengths, not absolute accuracy. The 0.149 and 0.151 m cases bracket the original threshold. The horizontal-only value is a diagnostic contrast, never the sign-inventory acceptance metric. All examples are practice; other delivery requirements remain separate.

The [six prepared offers](../fixtures/proc-placas-offers/0.1.0/offers.json)
and `python -m unittest discover -s tests -p test_proc_placas_offers.py`
check the original selection, gating and example review rules. This
reference does not add a contract to a port, choose world coordinates,
change a timer, or award campaign progress.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L257-L258
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L257-L258
[design]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L45-L55
[generator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L437-L545
[board]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L293-L303
[mount]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L141-L145
[city-review]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L17-L51
[pairs]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CitySurveyInventory.cs#L92-L106
[metric]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/QualityEvaluator.cs#L719-L766
