# Optional municipal pavement profile · original city handoff

The [original campaign design][design] lists `PROC-PAVIMENTO` as an advanced municipal pavement commission alongside, not inside, the eleven historical jobs. Its bilingual title is [Municipal pavement profile][en] / [Perfil municipal de pavimento][pt]; client `city_hall`, product `pavement_profile`. Neither the generated offer nor the single-corridor city review is HIST-11, The Great Survey.

| Region | Original route witness | Estimated seconds | Storage units |
| --- | --- | ---: | ---: |
| Old Center | pavimento_old_center_corridor | 900 | 160 |
| Port | pavimento_port_corridor | 1050 | 180 |
| Waterfront | pavimento_waterfront_corridor | 1100 | 180 |
| Serra | pavimento_serra_corridor | 1350 | 210 |

The [authored generator][generator] chooses the default region by seed modulo four; an explicit region overrides that selection. All require level 6, LiDAR and camera, and are not starter-compatible. The base quote is 9,200 + 150 × (seed modulo five) Coords, 240 XP and three client reputation; the required feature list, story prerequisites and story unlocks are empty. The quote does not promise payment. The generator is calm for seeds divisible by three or when explicitly forced calm. Its due and expiry offsets are 18,000 and 25,200 game seconds for these four routes.

The [playable board][board] lists one offer per unlocked region only when the currently mounted, owned platform is at least level six ([mount gate][mount]). The [city wrapper][wrapper] keeps the quote, identity and witness, replaces the generic requirements with the original finale pavement requirements, and uses **28,800 / 43,200 seconds** for due / expiry. Do not substitute the standalone generator's five-hour/seven-hour clock or the HIST-11 24-hour/30-hour clock. The city path passes a region override and no forced-calm argument; do not confuse it with the separate standalone full campaign board.

The [original handoff][handoff] binds an optional contract to **one** existing 64 m finale corridor by region. The [transfer][transfer] requires Van mode, its own pending sector, distance at most 5 m from that sector's upload point and absolute speed at most 0.5 m/s. The [Office][office] refuses pending returns; the [single-sector evaluator][review] selects only protected batches tagged to that sector. A passing upload, cloud review and pavement review are distinct. The original [pavement QC][pavement] and [sector cloud geometry][cloud] remain as specified; this reference does not add an independent density threshold or conflate nominal generator quality with the live city review.

The [fixture](../fixtures/proc-pavimento-handoff/0.1.0/cases.json) supplies six quotes, four board eligibility examples, seven synthetic transfer cases and five prepared Office examples. Prepared cloud and pavement reports are already evaluated inputs, not raw LiDAR data or a new quality model. No historical mission completion, payment, purchase, unlock or map geometry is implied.

Run `python -m unittest discover -s tests -p test_proc_pavimento_handoff.py`.

[design]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F10-missoes/spec.md#L45-L57
[en]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L2480-L2481
[pt]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L2480-L2481
[generator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act3CampaignAndPavementTemplates.cs#L40-L125
[board]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L293-L328
[mount]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L141-L145
[wrapper]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L278-L291
[handoff]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurvey.cs#L25-L35
[transfer]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurvey.cs#L141-L152
[office]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityFinalPavementSurvey.cs#L105-L114
[review]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Quality/FinalCityPavementQuality.cs#L74-L104
[pavement]: hist-11-sector-pavement-qc.md
[cloud]: hist-11-sector-cloud-grid.md
