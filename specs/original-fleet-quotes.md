# Original São Datum fleet quotes and city purchase gates

The [original platform profiles][profiles], [fleet catalog and quote
routine][shop] and [playable city purchase wrapper][city] define distinct
facts. The [prepared reference](../fixtures/original-fleet-quotes/0.1.0/cases.json)
preserves all seven offered profiles, their original base prices, core
reputation and story restrictions, and the city-facing story requirements.
This is an original campaign balance reference; it does not change a
training wallet, authorize a transaction, or assert that a port has
implemented the later platforms.

| Platform | Level | Base Coords | Original core quote prerequisite | Additional city story gate |
| --- | ---: | ---: | --- | --- |
| Handcart | 0 | 0 | None; already owned | None |
| Bicycle | 1 | 400 | HIST-02 | None |
| Scooter | 2 | 1,200 | HIST-03 | None |
| Survey car | 3 | 4,500 | Global reputation ≥ 10 | HIST-04 |
| Kombi | 4 | 14,000 | City Hall reputation ≥ 20 | HIST-05 |
| Pickup | 5 | 30,000 | Global reputation ≥ 40 | HIST-07 |
| MMS van | 6 | 60,000 | Global reputation ≥ 60 | HIST-10 |

The original manager initially owns on-foot and handcart modes, with the
handcart active. On-foot is not a separate shop offer. For bicycle and
scooter the original core coordinator accepts the required mission from
the supplied completed set or the progression story-unlock set. The
playable city separately checks the four later story prerequisites before
calling the same purchase coordinator. Sandbox bypasses only that city
wrapper, not the underlying core quote restrictions. The city completion
set in the fixture is a prepared result of the original completion query;
it is not a substitute for a passed contract.

## Price and ownership are separate

The platform quote uses global reputation only:
`d = clamp(max(0, global_rep) / 1000, 0, 0.15)`.
The discount in Coords is the base price multiplied by `d`, rounded to
the nearest integer with an exact midpoint rounded away from zero.
The final quote is base price minus that discount, never negative.
For example, the original survey car at reputation 16 costs 4,428 Coords,
and at reputation 9 its quoted price is 4,459 even while the reputation
gate rejects purchase. City Hall reputation 20 qualifies the Kombi but
does not lower its 14,000-Coords quote if global reputation is zero.
Client-specific service discounts elsewhere are not this platform quote.

The [original core tests][tests] independently exercise car/Kombi
reputation and restored ownership. A quote is not purchase evidence:
the original purchase function also rejects duplicate ownership and
requires a successful ledger debit before adding or equipping a platform.
The city performs its own story check first. A pre-existing owned vehicle
does not become an additional reward, and this fixture does not determine
how a port physically deploys it or replaces historic saves.

The 25 prepared cases cover exact prices, story and reputation boundaries,
sandbox scope, midpoint and cap, and duplicate ownership. They model
eligibility **before debit**, not a balance, award, client playtest,
equipment purchase, sensor installation, or scientific acceptance. They
leave the original survey thresholds, settlement rewards, and existing
port behavior unchanged.

[profiles]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/PlatformProfile.cs#L72-L199
[shop]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Economy/FleetShopAndProgression.cs
[city]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L490-L517
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M4EconomyServicesAndCosmeticsTests.cs#L73-L133

## Original core operational service quotes

The [service fee reference cases](../fixtures/original-fleet-service-quotes/0.1.0/cases.json) preserve the original [FleetServiceAndInsuranceCoordinator](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Economy/FleetServicesAndInsurance.cs) and [original economy tests](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M4EconomyServicesAndCosmeticsTests.cs#L141-L192). They preserve the original ten core quoted fees: fuel or corn 10/50, maintenance 1% per started ten damage points, policy 2% and matching active-policy claim deductible 10%, base setup 20, storage 1%, valet 10, escort 10%, disguise 200, and community authorization 5%. Positive percentages use the source's minimum-one and midpoint-away-from-zero rounding. Example: a 14,000-Coords Kombi plus 5,000 in sensors produces a 380-Coords policy quote and a 1,900-Coords active matching claim deductible. A 20-point damage example quotes 280. The original custody test confirms that restoring insured vehicle and sensors cannot restore lost pending batches; previously protected batches survive.

The optional negotiation quote uses 10% per rank only when expressly requested in the helper, never for a claim. A quote alone does not prove that the city's separate service action is eligible, discounted, paid, or executed. The reference uses prepared contract values, does not select campaign rewards, does not change wallet balances or prices in either port, and grants no protection, authorization, insurance or restoration.

## Original core skill tree (non-scientific benefits)

The [prepared skill-budget reference](../fixtures/original-skill-tree/0.1.0/cases.json)
preserves the original coordinator's six skill tracks, XP conversion, rank
cap, and rejection ordering. Every 500 accumulated XP earns one skill point
(integer division; negative XP is treated as zero). Spent points are the sum
of the six ranks; available points are the nonnegative difference. Increasing
one rank consumes one available point, with rank three the maximum. A maxed
track is rejected before the available-points check, even if the budget is
empty. No XP or Coords are awarded by this reference.

| Track | Original listed benefit |
| --- | --- |
| Defensive Driving | Impact/fine reduction |
| Navigation | Autonomy efficiency |
| Calibration | Calibration fee reduction |
| Processing | Processing time reduction |
| Negotiation | Service fee discount where explicitly eligible |
| Night Shift | Night stamina bonus |

The original inspection advertises a fraction of 0.10 × rank for each
track, and `skill.guarantee.no_qc_mutation` for every track. The source's
[scientific-invariance check][shop] compares quality pass status, sample and
matched counts, ordered metric identifiers, statuses, boolean results,
numeric presence and numeric values (absolute tolerance 1e-12). This is a
comparison of reports, not an acceptance threshold or an estimator setting.
Do not use skill rank to change survey quality, coverage, independent
checks, or mission eligibility.

The [original skill-tree test][skill-test] buys one rank in all six tracks
using a prepared 3,500-XP state, then a second Defensive Driving rank:
seven earned and seven spent, no point remaining. The fixture also covers
boundaries at 499/500 and 999/1,000 XP, max-rank precedence and over-spent
budget clamping. It is a prepared core reference, not a live port purchase,
save migration, campaign XP policy, or a declaration that all six effects
are implemented in a port. Existing mission rewards and XP are unchanged.

[skill-test]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/M4EconomyServicesAndCosmeticsTests.cs#L73-L135

## Original core sensor and grade quotes

The [prepared sensor quote reference](../fixtures/original-sensor-quotes/0.1.0/cases.json)
separates the original `QuoteSensorUpgrade` and `QuoteGradeUpgrade`
helpers in the [fleet manager][shop]. Both require level four for an
explicit LiDAR slot or a sensor ID containing "lidar", case-insensitively.
The grade helper also takes the maximum of this requirement and its
explicit minimum platform level. A blocked quote still computes a price;
its eligibility must be checked separately. The source uses the LiDAR
rejection key even if an explicit minimum is above four.

The original catalog constants are 180 Coords for the navigation GNSS
upgrade and 5,000 for basic LiDAR. The basic helper discounts on global
reputation only. The grade helper instead discounts on the larger of
global or the specified client's reputation (a blank or absent client
does not contribute). Both use the same 15% cap and midpoint-away
rounding as the original platform price formula. In the [original
core test][skill-test], a prepared 3,500-Coords RTK centimetric quote with
the capped discount costs 2,975; this is a **test input**, not a universal
RTK catalog price.

The 22 cases preserve the original quote, LiDAR and grade boundaries,
distinct discount sources, cap, midpoint and zero-price behavior.
The [original fleet tests][sensor-tests] demonstrate LiDAR is blocked
on the bicycle even with high reputation. A quote does not purchase,
own or install equipment; the original basic purchase path separately
rejects duplicate ownership and requires a successful ledger debit.
The reference does not establish sensor availability in a port, change
its price or grade, grant scientific capability, change calibration,
or award XP or campaign rewards.

[sensor-tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/FleetShopAndProgressionTests.cs#L54-L100

## Original DGNSS base rental

The separate [DGNSS base-rental and recording reference](original-dgnss-base-rental.md)
preserves the original 20-Coords fee, low-balance Calm subsidy and
validated-mark recording checks. A quote does not establish a correction
source; it neither waives the scientific conditions nor changes RTK
fix timing or campaign settlement.
