# HIST-05: Entering the bus lane versus capturing a sweep

The original Bus Corridor 360° briefing places the survey in the Port and Waterfront off-peak window. The [original clock rule](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/World/BusSurveyCorridor.cs#L31-L34) opens at 10:00 inclusive and closes at 16:00 exclusive, on each game day.

[Movement and the shutter apply different rules](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityBusCorridor.cs#L43-L75). Outside the window, normal travel cannot cross from outside to inside the lane. A vehicle already in the lane can stay or leave; a move entirely outside the lane is unaffected. Sandbox bypasses the entry restriction only. It does not make a closed-window sweep eligible, even if the vehicle is inside.

The [12 reference cases](../fixtures/hist-05-lane-window/0.1.0/cases.json) separate a vehicle's current position and proposed destination. For example, at exactly 16:00 it can drive out if already inside, but cannot capture a sweep. A proposed move into the lane at 10:00 does not authorize a capture at the still-outside current position. Day two repeats the boundaries.

Here “place and time pass” assumes the required platform and checks only the window and lane at the current shutter position. It does not establish observed navigation, available storage, six-face capture, accepted Office quality, any payout or Kombi unlock. Read [original lane geometry](hist-05-original-layout.md) and [Office face scope](hist-05-intermediate-face-conformance.md) separately.

## Original localized briefing

The [read-only briefing card](../fixtures/hist-05-original-briefing/0.1.0/card.json) preserves the original [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1190-L1194) and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1190-L1194) mission title and summary. It is not a new mission trigger. The printed range is shorthand for the precise capture window above. The reference to unlocking the Kombi describes original campaign progression, not access or ownership granted by reading the briefing or running an isolated practice.

## Contract time is elapsed, not time of day

The [original City Hall contract](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/SaoDatumTablet.cs#L408-L415) is due 30 game hours after acceptance and expires after 36. The original contract machine stores [absolute due and expiry instants](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Contracts/ContractStateMachine.cs#L388-L393) and expires an active contract [only after the expiry instant](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Contracts/ContractStateMachine.cs#L347-L359). Neither time resets when the lane opens or crosses midnight. The original delivery replay [rejects a late-expired submission and separately settles a valid late one](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L336-L349).

The [elapsed-clock example](../fixtures/hist-05-delivery-clock/0.1.0/cases.json) accepts at 22:00 on day one. On day three the due instant is 04:00, before the lane opens. At 10:00 the lane opens and the still-active contract reaches its last eligible instant. One second later the lane remains open, but the contract is expired. This checks the clock only: it does not approve missing evidence, perform a capture, compute a payout or alter career progress.

The [original panoramic shutter readiness](hist-05-capture-readiness.md) additionally checks mounted platform, observed navigation, remaining autonomy and capacity for six face samples. Passing place and time remains separate from a successful or accepted survey.
