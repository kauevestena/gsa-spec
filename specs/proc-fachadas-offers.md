# Commerce block building facades · Fachadas comerciais do centro

`PROC-FACHADAS` is an optional Old Center photo commission from City Hall,
separate from HIST-01. Keep the original [English title][en] and
[Brazilian Portuguese title][pt]. The [original design][design] lists this
optional template separately, and the [authored generator][generator]
gives it no story prerequisites.

| Original route | Selected facade IDs | Minimum mounted platform | Declared storage |
| --- | --- | --- | ---: |
| West | 3–10 from 01–10 | Level 0, starter handcart eligible | 20 |
| East | 3–10 from 11–20 | Level 0, starter handcart eligible | 24 |

Both require a camera and basic GNSS, and the [city checks the currently
mounted, owned platform][mount]. Keep the selected IDs with the accepted
offer. Seed 0 selects facades 02, 08 and 09 for a base quote of **295 Coords
and 90 XP**; seed 49 selects all ten east-side facades for a base quote of
**470 Coords and 125 XP**. The original quotes one City Hall reputation in
both cases. These are base quotes, not guaranteed settlement amounts.

## Optional City Office review

The [original Office][city-review] checks at least **85% area coverage**,
**every selected facade**, at least **80% usable images**, privacy
redaction and a valid delivery format. The coverage reference is built
only from the [accepted facade surfaces][coverage], not every facade in
the original street. An unselected facade cannot stand in for a missing
assigned one.

For example, a prepared review for seed 0 still fails at 95% area
coverage if facade 09 has no matching target evidence. Conversely, all
three target IDs do not rescue area coverage of 84.9%. The optional 85%
threshold is not the story mission's 90% gate. Previous story conditions,
unlock rules and current campaign state stay unchanged.

The [six seeded offers and six review examples](../fixtures/proc-fachadas-offers/0.1.0/offers.json)
pin the inherited selection and separate checks, not field camera
footprints, geography, a live contract, a new deadline, or payment
behavior. Run `python -m unittest discover -s tests -p test_proc_fachadas_offers.py`.

[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L248-L249
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L248-L249
[design]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L45-L55
[generator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L401-L413
[mount]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L141-L145
[city-review]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L17-L51
[coverage]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CityPhotoCoverage.cs#L130-L135
