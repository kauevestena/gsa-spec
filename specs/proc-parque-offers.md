# Optional Central Park photo commissions

The original [mission specification][f10] lists a calm photographic contract commissioned by an insurer. The [original generator][generator] calls it `PROC-PARQUE` (client ID `insurance_co`, product `images`, area `central_park_calm` in Old Center). Keep the original titles: **Central park calm photo survey** and **Levantamento tranquilo no parque central** ([English][en], [Português][pt]). It is neither [Gimbalina’s Park Sprint](gimbalina-park-sprint.md) nor a neighborhood parking offer. A sprint medal or payment of a parking tip is not evidence for the photo commission.

## The offer

- The inner route draws three or four targets from benches 01–04; the perimeter route draws three or four from benches 05–08. Both are calm by default and require platform level 0, a camera and basic GNSS. The route certificates declare 10 and 12 storage units respectively. No story completion is required by the [authored offer][offer].
- The original [city board][board] considers eligible variants; the [city wrapper][wrapper] supplies the actual board clock. Its due time is at least 28,800 game seconds, then 14,400 further game seconds before expiry. The standalone generator has shorter values; do not treat those as the playable city-board clock.
- The [fixture][fixture] pins four example seeds and their original target IDs. Three targets quote **295 Coords and 90 XP**; four quote **320 Coords and 95 XP**. These are original base quotes, not promised net settlements or a new balance target. Keep the accepted targets tied to that accepted offer.

## The clock depends on where the offer was created

For both park routes, the [standalone generator][generator-clock] gives a due offset of 7,200 game seconds and an expiry offset of 12,600. The playable [city board wrapper][wrapper] keeps neither offset: it sets 28,800 and 43,200. For a sample acceptance at 22:00, the city board therefore displays 06:00 due and 10:00 expiry on the next day. The raw generator alone would give 00:00 and 01:30. Treat the day change explicitly rather than comparing two time-of-day labels.

The [prepared clock examples][clock-fixture] distinguish the two paths without changing either clock, judging a late delivery, or implying a live job in either port.

## The photo review

The original [city requirements][review] expect every selected target, at least **85%** coverage of the park reference planes, at least **80%** valid images, privacy redaction and a valid delivery format. Meeting the area percentage cannot replace an omitted bench. An unselected bench is not a substitute. The [prepared review cases][fixture] test these independent conditions, not capture geometry, new story progression, or whether an engine currently exposes the job.

[f10]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L45-L55
[generator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L447-L457
[offer]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L460-L543
[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L260-L261
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L260-L261
[board]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L290-L303
[wrapper]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L237-L249
[review]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L17-L43
[fixture]: ../fixtures/proc-parque-offers/0.1.0/offers.json

[generator-clock]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/MvpCampaignAndProceduralGenerator.cs#L490-L493
[clock-fixture]: ../fixtures/proc-parque-clock/0.1.0/cases.json
