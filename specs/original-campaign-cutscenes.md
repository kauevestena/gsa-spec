# Original campaign chapter recording archive

The [original authored catalogue][catalog] defines eleven skippable chapter cutscenes, each with a fixed metadata duration; the [recording manifest][recording] uses that duration as the fallback and includes a generic narrator line in English and Brazilian Portuguese. The [read-only fixture](../fixtures/original-campaign-cutscenes/0.1.0/catalog.json) preserves the exact generated IDs, mission IDs, authored acts, narrator, subtitles, skip flag and fallback duration.

| Act | Mission IDs | Original fallback seconds |
| --- | --- | --- |
| 1 | HIST-01–HIST-04 | 30, 35, 35, 45 |
| 2 | HIST-05–HIST-09 | 50, 50, 55, 60, 65 |
| 3 | HIST-10–HIST-11 | 70, 90 |

A port may preview these original recordings without playing the scenes. The duration is recording metadata, not a new deadline or mandatory wait. The generic line refers to approved progression, not proof of a completed contract or a particular equipment grant. The [original skip-state coordinator][skip] applies the same gameplay effects for full watch and skip, idempotently; the shared [progression specification](progression.md) retains the existing specific approved-delivery rules and distinction between purchase eligibility and ownership. No award, purchase, mission start, weather or protected survey state is implied by reading the archive. No unresolved title, location, density, or acceptance decision is resolved here.

Run `python -m unittest discover -s tests -p test_original_campaign_cutscenes.py`.

[catalog]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L245-L310
[recording]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L632-L642
[skip]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L112-L147
