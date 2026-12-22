# São Datum bicycle dog encounter · Encontro de bicicleta com um cão

The original everyday encounter belongs to the bicycle route, not to
the parking attendant or a survey mission. Its city caller checks
proximity, visibility and a protected-state policy before initiating
the incident. The original coordinator admits a bicycle at **30 m
or less**; the tracker ends when the distance becomes **greater than
40 m**, or at **10 physical seconds** from admission, including the
warning. If both end conditions occur in one step, the original tracker
reports distance first. The dog gives **2 physical seconds** of warning
before moving. These are gameplay values, not surveying tolerances.

Dismounting, giving a free treat or entering Calm protection ends the
encounter. Leaving Calm protection does not restart the same encounter.
An original contact is a brief bicycle stumble, not an injury to
Gimbalina. A dog startle can affect new photos according to the
[separate Gimbalina stabilizer rules](gimbalina-recovery.md).
Neither a contact nor the end of an encounter edits existing photos,
makes payment or gives mission credit.

The [prepared cases](../fixtures/original-bicycle-dog/0.1.0/cases.json)
exercise admission and tracker outcomes only. Each state is
`[phase or final reason, elapsed physical seconds]`. For a non-bicycle
or a protected arrival the coordinator never creates an encounter, so
`no_offer` is distinct from cancelling a chase already underway.
Prepared reloads preserve the outstanding phase and elapsed time.
These cases do not place NPCs, test movement or collision, grant a treat
inventory, or specify a connection to live saves.

Sources: [original city behavior][city], [tracker][tracker], and
[coordinator][coordinator].

[city]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-everyday-encounters.md
[tracker]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Traffic/UrbanHazardsAndCalmPolicy.cs#L91-L187
[coordinator]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Gameplay/CityEverydayEncounters.cs#L21-L129
