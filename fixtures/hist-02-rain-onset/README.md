# HIST-02 original rain-onset reference

These engine-independent cases replay the [original GSA weather predicate](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityContractDelivery.cs#L147-L157). Sample the same monotonic **game calendar** used for acceptance and expiration, not time of day or a wall clock. The first example starts at 22:00, so 90,000 seconds is 01:00 on the following game day.

`starts_rain` describes only a new scheduled onset, not whether it is raining after evaluation. An already wet world does not start a second rain event; an expired or inactive job does not trigger it either. The predicate allows the expiration timestamp itself when the job is still active. Exposure counts are observational witnesses and do not feed the decision. Example expiration times exercise boundaries; they do not define a mission duration. The [original contract timings](../../specs/progression.md#hist-02--lost-storm-drains--adaptation-handoff-proposed) are recorded separately from these synthetic durations.

This is a reference for implementing the original timing, not port certification. It does not change the MTA teaching proxy, the calm variant, capture processing, payouts, or any installed game.
