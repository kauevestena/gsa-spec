# Original F16 nonviolent countermeasures and community authorization

The [prepared cases](../fixtures/original-f16-countermeasures/0.1.0/cases.json) preserve the [original F16 requirement][feature] and [coordinator][coordinator]. In the fictional city, the neighborhood association is the legitimate interlocutor for community authorization, **distinct from the five fictional factions**.

For a zone, escort, intact disguise and off-peak scheduling each multiply the original attention gain by 0.5. Reductions multiply; the result is floored at 0.25. A broken disguise contributes no reduction even when its active flag remains true. With all three intact measures, the raw product is 0.125 but the effective gain multiplier is 0.25. Calm protection or active community authorization instead gives 0.0 and suppresses threats. This is a multiplier on new attention gain and a threat-suppression flag, not a reset of a recorded attention score or scientific QC.

The original negotiation method checks **the exact identifier `associacao_bairro` first**. Any other counterpart is rejected with `authorization.error.bribery_not_allowed`, even in Calm. The player then needs negotiation rank at least the required hostility rank; a lower rank yields `authorization.error.negotiation_skill_insufficient` even in Calm. At an eligible rank, Calm grants the prepared authorization result with `calm.zero_fee` without calling the service. Otherwise the original calls controlled-zone authorization service, granting the prepared result on success or propagating its failure reason (falling back to `ledger.error.insufficient_funds` if absent).

The 19 attention and nine authorization reference cases do not call the live tracker or service, create an encounter, debit Coords, grant a skill rank or actual authorization, alter contract scope, change original prices, or modify any survey, RTK or campaign gate. The supplied service result is a prepared witness rather than evidence of a real transaction.

[feature]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F16-faccoes/spec.md
[coordinator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Economy/FactionSabotageAndCountermeasuresCoordinator.cs
