# Original DGNSS base rental and recording reference

The source-pinned [prepared cases](../fixtures/original-dgnss-base-rental/0.1.0/cases.json)
separate the original [rental service][rental] from the
[base recording simulator][base] and [career ledger][ledger]. This is a
reference for the original post-processed DGNSS workflow, not a change
to the shared real-time RTK rule or a live port purchase.

## Rental quote and eligible offer

A validated mark carries a known ENU coordinate, a mark identity,
an operating window and a minimum openness. The original quote is 20
Coords. If the optional Calm low-balance subsidy is enabled, the
contract is Calm, and balance is **strictly below 50 Coords**, the quote
is zero. Balance 49 qualifies but 50 does not. There is no general
free rental for non-Calm contracts, and disabling the option preserves
the normal fee.

The rental path first rejects a mark whose specified minimum openness
is below 0.8, even if the quote is zero or the wallet cannot pay.
The reason is `gnss.dgnss.base_unavailable`; only thereafter does the
original ledger attempt the fee. A fresh transaction without enough
funds fails with `ledger.error.insufficient_funds` and keeps its
balance. Success returns the same mark specification, not a guarantee
of a valid observation. The 11 prepared cases model only fresh
transactions (no replay or account write); the original source
also handles transaction identity through its ledger.

## Base observations, independent of rental fee

For each prepared timestamp, the original base simulator records a
correction sample only if:

- the timestamp lies in the **inclusive** mark operating window;
- observed base openness is at least the larger of 0.8 and the mark's
  specified minimum;
- the simulated observation is available and has a measured position.

An observation at exactly 0.8 meets a 0.8 requirement; 0.799 does not.
A stricter 0.85 mark still requires 0.85. Neither money nor Calm mode
changes these predicates. The correction is known base ENU minus its
measured ENU. For example, a measured offset of (+0.60, −0.40, +0.20) m
requires (−0.60, +0.40, −0.20) m of base correction. This is a prepared
numeric example, not a claim about real receiver accuracy or equal
rover error.

The 11 recording cases preserve exact window and openness boundaries
and unavailable/absent observation semantics. They do not invent
missing observations, change the shared RTK timer or sky threshold,
grant an RTK state, alter correction interpolation or acceptance,
or award any Coords or mission progress.

The original [rental tests][tests] explicitly demonstrate commercial
payment, refusal for insufficient funds, and the Calm subsidy. A
future port can use these cases to implement the workflow while
retaining independent scientific validation.

[rental]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Office/DgnssRentalService.cs
[base]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Gnss/DgnssBaseStationAndCorrection.cs
[ledger]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Economy/LedgerAndWallet.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Missions.Tests/FleetShopAndProgressionTests.cs
