# Shared gameplay

## Campaign premise

**São Datum** is the fictional city at the center of the campaign. The player follows **Elias Anacleto**, an unemployed recent graduate in cartographic engineering who inherits a handcart and **Gimbalina**, a hen, from his grandmother. The handcart starts Elias's mobile-mapping career, which progresses toward an MMS van. Outdated maps help sustain land grabbing, clandestine construction and bureaucratic obstacles; Elias challenges those interests by delivering survey products that pass quality control. **Coords** are the in-world currency.

This premise applies to campaign-facing material in both ports. It does not require a particular opening scene, engine map, starting ledger balance or training sequence. A standalone training slice can omit the introduction without replacing the campaign's identities. See the original [product vision](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/visao.md#objetivo), [Gimbalina requirement](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F03-mobilidade/spec.md#req-f03-02--galinha-estabilizadora) and [economy requirement](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F08-economia/spec.md#req-f08-01--livro-caixa).

For the progressive full-city expansion approved on 31 December 2026, consult the [original expanded horizontal layout](original-city-layout.md). Its 8 km² gross ENU envelope is a reference, not evidence that an implementation has built traversable streets or completed all districts. Preserve original survey distances and distinguish shipped playable districts from reference geometry. The existing campaign and stand-alone training boundaries remain unchanged.

### Gimbalina and the early camera

Gimbalina accompanies Elias on the early survey routes and helps stabilize the camera. Rest and corn help her settle; if she gets too startled, she retreats to safety. Elias can recover her unharmed and resume collecting without losing observations already recorded. This is part of the campaign portrayal, not a prerequisite for standalone training. The [original stress and recovery reference](gimbalina-recovery.md) supplies the timing and safe-return rules for prepared tests.

When an adaptation simulates this camera mount, residual motion can cause blur during exposure. An animation, costume or stress score alone must not change scientific observations or QC. See the original [mobility requirements](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F03-mobilidade/spec.md#L13-L15), [playable observation and recovery behavior](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-everyday-encounters.md#L21-L27) and [cosmetic boundary](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md#L13-L15).

The [original level-four Kombi rig and resource planner](original-kombi-rig.md) explains the prepared finite-budget examples without changing the actual HIST-06 tunnel rules.

The [original level-five pickup rig and slope reference](original-pickup-rig.md) separates paired LiDAR configuration and prepared dry/wet traction examples from live route completion and fleet acquisition.

At the original engineering MMS van tier, Gimbalina is a happy retired dashboard mascot. Her bobble is visual only and does not introduce sensor stabilization error. See the [original van rig reference](original-van-rig.md) for the separate level-six configuration and replay; it is not a purchase or an automatic retirement trigger.

The optional [Gimbalina’s Park Sprint](gimbalina-park-sprint.md) is a separate Central Park handling exercise, not a survey acceptance test or a campaign prerequisite.

### Campaign voices

In the [original authored campaign cues](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L659-L664), **Arnaldo** gives workshop advice: a hard curb strike can shift the sensor alignment, so check calibration at the bench. **Inspector Bia** coaches Elias on quality review: keep independent check references out of the trajectory fit so they can test the result.

These cues can inform campaign dialogue. They do not require recorded voice, a physical character appearance, a new interface, or a mission gate. The [versioned mentor cue catalog](../fixtures/campaign-mentor-voices/0.1.0/catalog.json) preserves three original bilingual lines and their speaker IDs: Dona Clara's office greeting, Arnaldo's workshop advice, and Inspector Bia's independent-check reminder. The authoring source is pinned at [the recording manifest](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L659-L664).

Treat these as dialogue, not sensor or campaign commands. Dona Clara does not replace City Hall as the client; reading the greeting does not accept the job. Arnaldo's line is a warning about a possible mounting shift, not evidence of a hit or a substitute for calibration. Bia's line preserves the independent check boundary in [SCI-02](science.md#sci-02--observation-and-estimation); it does not disclose check coordinates or approve a product.

### Original field activity dispatch

The [original activity dispatch catalog](../fixtures/original-field-dispatch/0.1.0/catalog.json) preserves two bilingual lines. Radio Dispatch reminds the field time-trial driver not to sacrifice frame overlap for speed. Dona Clara tells the player to stand still for five seconds to record a geodetic landmark. Keep the speakers distinct. The five seconds refer to the [original landmark occupation](survey-landmark-occupation.md), not the [shared RTK fix timer](science.md#sci-03--base-correction-and-solution-quality). Reading these lines does not start a clock, capture an image, count a landmark occupation, unlock a page, or credit Coords.

### Geodesy FM · Geodésia FM

The original [technical broadcasts](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L673-L675) assign these three short cues to **Professor Helena** (`host_prof_helena`). Preserve the bilingual station name from the original [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1043-L1044) and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1043-L1044) localization. A port can present them as read-only transcripts under **Geodesy FM** / **Geodésia FM**:

| Cue | English | Portuguese |
| --- | --- | --- |
| GNSS multipath | Reflections between glass-fronted buildings can distort GNSS readings. Check suspicious jumps before relying on the position. | Reflexos entre prédios envidraçados podem alterar leituras GNSS. Confira saltos suspeitos antes de confiar na posição. |
| Lever arm | The antenna and camera are in different places. As the vehicle turns, account for that calibrated separation. | A antena e a câmera ficam em lugares diferentes. Ao virar com o veículo, considere essa separação calibrada. |
| Zero-velocity update | A confirmed stop can give the filter a zero-velocity observation. A traffic signal alone does not prove the vehicle stopped. | Uma parada confirmada pode fornecer ao filtro uma observação de velocidade zero. O semáforo sozinho não comprova a parada. |

These lines do not guarantee GNSS fix, expose the true pose, or authorize a calibration or mission step. The [shared navigation and calibration rules](mms.md#mms-03--integrated-navigation-f05f14) still determine measurement eligibility. This is one existing show, not a station roster, a live weather bulletin, or a requirement for audio playback.

The [original bilingual broadcast archive](../fixtures/geodesy-fm-original/0.1.0/catalog.json) preserves Helena’s three authored lines alongside these plain-language summaries. Present the original wording as fictional radio dialogue, not as acceptance criteria: a signal does not make a moving receiver stationary, and the lever-arm line is not a universal centimetre-for-centimetre drift formula. Reading the transcript does not affect navigation or survey progress.

### São Datum News

The [local news reference](sao-datum-news.md) preserves anchor Lucas’s three original bulletins: Calm Route corridors, a Port survey-mark investigation, and the municipal cadastre milestone. They are read-only story material, separate from Geodesy FM.

### Orla Trópica FM · Tropica Waterfront FM

The [waterfront radio reference](orla-tropica-radio.md) preserves DJ Sol’s three original cues, separate from Technical and Local News. The station’s forecast is part of the fictional broadcast archive, not a weather trigger or advice for an active survey.

### Original localized radio subtitles

The [separate localization archive](../fixtures/original-radio-locales/0.1.0/catalog.json) preserves Geodesy FM’s short localized lines, Multipath Radio / Rádio Multicaminho, Carrier Wave / Onda Portadora, and the Radio Off label. It uses the original [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L1040-L1077) and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L1040-L1077) localization, not the separate campaign recording manifest. Do not attribute these Geodesy FM lines to Helena or replace her authored broadcasts. No cue is added to the playable station selector or scheduling.

Keep Multipath Radio’s caller and the host’s correction together and in order; the caller’s line is a joke about a bad position, not an explanation of it. The 2 km line is dialogue, not a different threshold or dwell rule. [SCI-03](science.md#sci-03--base-correction-and-solution-quality) still governs the inclusive 2,000 m limit and the shared timer. Carrier Wave’s boresight reminder does not record an actual incident or alter calibration. None of these archived lines changes the existing news, waterfront programming, weather, audio, or campaign progress.

### Fictional factions and neighborhood permission

Preserve the five fictional factions and their bilingual names from the original [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L659-L687) and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L659-L687) catalog. For any read-only port adaptation:

| English name | Portuguese name | Role in São Datum |
| --- | --- | --- |
| Crooked Benchmark Syndicate | Sindicato do Marco Torto | Disputes cadastral boundaries by moving survey marks. |
| Cement Cartel | Cartel do Cimento | Tries to keep clandestine construction out of official surveys. |
| Old Map Mob | Máfia do Mapa Velho | Defends the outdated paper parcel maps from 1974. |
| Flat Earth Society | Sociedade da Terra Plana | Interferes with navigation observations and survey imagery. |
| EasyMap Inc. | MapaFácil S/A | A rival contractor that competes for mapping jobs. |

The [bilingual faction catalog](../fixtures/sao-datum-faction-catalog/0.1.0/catalog.json) gives the ports a read-only reference for these names and roles. The neighborhood association is explicitly separate, and reference data must not activate an encounter, grant permission, or mark a mission playable.

The [original faction visual-identity reference](../fixtures/original-faction-visual-identity/0.1.0/catalog.json) preserves all five exact code identifiers, fictional emblem keys and color pairs, narrative clue identifiers, and primary region identifiers from [FactionCatalog.AllFactions](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Traffic/FactionsAndTerritoryAttention.cs). The identifiers are source data, not translated dialogue or encounter triggers. The colors and symbols are strictly fictional; their appearance does not create territory, change permission, activate hostile events, or grant a reward. Region lists preserve the original internal IDs without asserting port geometry or sector access.

These are roles in the fiction, not claims about people or places outside the game. The [original faction specification](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F16-faccoes/spec.md#L29-L39) makes the neighborhood association a legitimate, separate contact for survey permission. Permission belongs to the applicable contract and territory; the association is not a sixth faction. The original implementation guide notes that EasyMap’s contract rivalry is [still narrative](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/docs/city-hazards.md#L80-L82); a reference entry does not make an encounter playable.

The [original territory-score trace](../fixtures/original-territory-score/0.1.0/trace.json) pins the original score-only temporal behavior: active collection, reductions, idle threshold, zone exit, suppression and recovery. It is a separate domain witness; it neither places zones on the port maps nor implements interruptions, mission credit or rewards. The original tracker applies decay to the whole sample that reaches the idle threshold, not merely the fraction after it. Calm suppression decays the current score without advancing its idle timer.

The [original zone membership fixture](../fixtures/original-territory-zones/0.1.0/catalog.json) preserves the thirteen original ENU rectangles, faction and region identifiers, inclusive edges, and region-filtered lookup. Hills and Serra overlap in source coordinates; the caller's authoritative region is required and must not be inferred from coordinates alone. These are original source rectangles, not port-map placement or encounter permission.

The [original territory survey-context fixture](../fixtures/original-territory-survey-context/0.1.0/catalog.json) records the original named benchmark references and fictional synthetic GNSS coordinate-offset vectors for all thirteen zone IDs. Empty lists and zero vectors are intentional. These are source-reference data, not live disturbances: membership or faction identity alone does not establish a displaced benchmark, a bad position, or permission to survey. A correction or quality decision still needs actual independent evidence.

The [prepared countermeasure-to-score trace](../fixtures/original-territory-countermeasure-score/0.1.0/trace.json) joins the original F16 effective gain, score decay and displayed meter classification in 12 semantic samples. An active authorization or Calm flag suppresses the response and causes the recorded score to decay, not reset; idle time is frozen during suppression. This reference does not execute a service, create permission, place a zone, trigger an encounter, or apply a survey quality decision.

The [original Calm City and calm-contract coordinator](original-calm-policy.md) combines the two flags, clears pending hostile events and does not restore them when protection ends. See the [prepared trace](../fixtures/original-calm-policy/0.1.0/trace.json).

This catalog does not place encounters or change any mission, territory, reward, or quality criterion. Calm City can suppress hostile interruptions without approving a product or replacing its independent checks. Keep contract-specific weather and survey rules as documented in [progression](progression.md).

For the separate original city parking interaction, see [parking offer and cosmetic-only boundaries](original-parking-offers.md). This does not introduce a new encounter or change any original price.

The [original bicycle dog encounter](original-bicycle-dog.md) describes a separate, time-limited city interruption. Calm, a free treat, or dismounting ends it; it cannot edit photos already taken.

[Mestre Bastos’s original dock warning](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L663) gives the player fictional context for that distinction. The [exact English and Portuguese dialogue](../fixtures/port-foreman-cue/0.1.0/cue.json) is optional reading, not a forecast of which yard is blocked, an instruction to switch modes mid-mission, or evidence that a port implements the encounter. Preserve the speaker and the original wording without changing the mode, access, weather, or acceptance rules.

### Old Center survey landmarks

The **Zero Stone of São Datum** (*Marco Zero de São Datum*) is the origin pillar for local control traverses past the sidewalks and facades of Old Center. The **Old Commerce Clock Bench** (*Referência do Relógio do Comércio*) is a brass height reference from the city's early railway surveys that connects that leveling to drainage on Commerce Street.

The original Geopédia uses the pair to distinguish position references from height references. These stories are optional context: reading them does not replace a contract's independent checks. See the original [English text](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L470-L492), [Portuguese text](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L470-L492) and [Geopédia catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Presentation/GeopediaAndMvpLocalizationCatalog.cs#L72-L73).

For a port’s read-only catalog, test names, regions and optional Old Center notes against the [versioned landmark fixture](../fixtures/survey-landmark-catalog/0.1.0/catalog.json). The Zero Stone’s original English collectible label “São Datum Zero Stone” and its Geopédia heading “Zero Stone of São Datum” refer to the same ID. Use the historical heading for this catalog; the alternate label does not add a landmark. The fixture does not define a route or awards.

The separate [occupation reference](survey-landmark-occupation.md) describes the original optional Old Center activity. It does not activate the catalog or place a mark in a port.

### Survey landmark names in the other regions

The [original landmark catalog](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Activities/MvpCollectiblesCoordinator.cs#L66-L76) also names six sites outside Old Center. Preserve these names and regions:

| Region | English name | Portuguese name |
| --- | --- | --- |
| Port | Customs Wharf Pillar | Pilar da Alfândega do Porto |
| Port | Harbor Breakwater Mark | Marco do Quebra-Mar Portuário |
| Waterfront | Waterfront Tide Gauge Reference | Referência do Marégrafo da Orla |
| Waterfront | Promenade Geodetic Obelisk | Obelisco Geodésico do Calçadão |
| Serra | Serra Triangulation Beacon | Farol de Triangulação da Serra |
| Serra | Viaduct Control Monolith | Monólito de Controle do Viaduto |

These are catalog names, not new historical accounts or a requirement to place the landmarks or make them visitable. They do not define coordinates, an occupation or reward rule, or control and check points for any survey contract. See the original [English](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/en_US.po#L302-L318) and [Portuguese](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/game/localization/pt_BR.po#L302-L318) names.

### Golden eggs

The [original golden egg reward reference](golden-egg-ledger.md) keeps blocked slots available for later, caps each campaign day at five eggs, and credits a day-and-slot ID only once. It does not place eggs or grant progress in a port.

### Projection cards

Preserve the six original F18 examples in their catalog order: Mercator, Robinson, Gall-Peters, UTM Transverse Mercator, Lambert Conformal Conic, and Stereographic. The [versioned reference fixture](../fixtures/projection-card-catalog/0.1.0/catalog.json) retains the original English and Brazilian Portuguese card titles, applications, and distortions from the [pinned F18 specification](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F18-atividades/spec.md).

This fixture is for read-only reference text. It does not define locations, unlocks, rewards, player inventory, or campaign progress. The original collectible placement and unlock rules are unchanged. The separate [projection-card pickup reference](projection-card-unlocks.md) preserves only the original claim and Geopédia unlock behavior for prepared eligible pickups. A card does not change São Datum's local metric ENU or any survey coordinate, measurement, or acceptance result. The [Geopédia survey reference](geopedia-survey-reference.md) shows why the engine offset, ellipsoidal height, and orthometric height are different quantities.


### Blooper Album

The [original local album](blooper-album.md) keeps up to 30 prepared, privacy-masked thumbnails. A full album requires explicit replacement of a named entry; a duplicate never evicts another thumbnail. These prepared cases do not capture or export images or award progress.

### Temporary city events

The [original city-event reference](urban-event-detours.md) names the Trio Elétrico, street marathon and pigeon flock. A closure needs a valid directed detour and ends within two physical minutes. The prepared route and elapsed-time cases do not spawn events or change surveying.

The [original erratic traffic reference](original-erratic-traffic.md) preserves contextual classification, warning cues, the checkpoint and replacement boundaries, without making a port’s traffic simulation playable or changing survey acceptance. The [original rack-impact reference](original-rack-impact.md) distinguishes closing speed, Δv, condition damage and a changed physical mount from native vehicle health and survey acceptance. The [original safe-recovery reference](original-vehicle-recovery.md) documents the original custody, contract incident and safe Office mobility reset as separate outcomes.

### Fleet cosmetics

The [original fleet catalog](fleet-cosmetic-catalog.md) records three paints, three stickers and three horns, including the chicken cackle. Catalog choices do not change surveying science. The reference does not add gameplay or purchases.

## Main loop: mobile mapping

Accept a contract, plan coverage and platform, mount/calibrate sensors, drive or walk acquisition routes, download immutable observations, process the product, review QC and recollect if required, then deliver and earn Coords or equipment/region access. Driving, planning and measurement quality are the main challenges. Arcade and Technical provide different assistance, not different science. See [MMS requirements](mms.md) for the primary playable slice.

### São Datum dispatch payphones

The [original bilingual payphone archive](../fixtures/dispatch-payphone/0.1.0/catalog.json) preserves the **Dispatch Payphone / Orelhão de Despacho** signage, dispatcher title and no-compatible-offer response. The [original street scene](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityStreetInteractions.cs#L20-L26) places dispatch phones in the Old Center, Port, Waterfront and Serra. These are original district identities, not required coordinates in either port.

Keep the original distinction between a [ringing phone](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityStreetInteractions.cs#L293-L307), a compatible [procedural offer and explicit acceptance](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityStreetInteractions.cs#L735-L768), and a story assignment. A visible or ringing phone is not a promise that the player has a compatible offer. When answering, the original prefers eligible local offers before checking elsewhere; the separate story marker is not a phone. The text archive does not open a dispatch screen, start a contract, alter the offer pool, or make the original keyboard shortcuts mandatory in either port.

## Supporting control-survey training (0.1.0)

The requirements below describe one optional/introductory control workflow, not the primary campaign or a prerequisite for every mapping contract. The fixed scenario remains normative for the existing fixture release.

**PLAY-01 · Plan and deploy.** The player starts with a portable base and rover. Travel toward a marked, sunlit safe zone through hazardous ground. In the prototype the player must be on foot at an eligible known mark with both receivers. The mark has the declared coordinate and datum used by the survey, with a separate antenna-height record. Use an uninterrupted 1,800-tick setup (30 seconds). The start tick counts as zero elapsed. Leaving the mark or safe zone, losing setup eligibility or aborting returns setup to idle. Base activation opens a correction stream only after the first valid base reading. Base state and corrections remain available after the player leaves the safe zone until a declared loss or removal. Prototype fixture inputs use semantic zone and mark eligibility so different maps can reproduce the same task.

**PLAY-02 · Survey under exposure.** Travel with the rover to required marks, including an exposed field location. The player can monitor correction state, sky openness and acquisition readiness. Let the player navigate on an autonomous solution but require a valid fixed solution and completed occupation for a mission shot. A hazard can interrupt travel or an occupation. An interrupted pending shot is cancelled. Accepted shots remain available for QC and retain the conditions under which they were acquired. Loss of correction alone degrades the RTK state through SCI-03. Re-establish dwell when eligible conditions return.

**PLAY-03 · Check, recover and submit.** Return to a safe handoff or use its engine equivalent. Process the collected observations, present missing marks and residual failures and allow recollection. Keep base observations and accepted shots in a save. Restore committed results and unlocks idempotently. For a resume of an in-progress occupation, require new dwell before any new shot, unless the engine can restore exact sample continuity. Frozen test sessions with continuous ticks can restore exact dwell. The 0.1 mission fixture serializes at a completed-collection boundary.

**PLAY-04 · Calm variant.** Give the player the same survey objective, field geometry, environmental observability, QC criteria and unlocks with hostile interruptions disabled. The calm route must remain playable. Hazards change access, time or acquisition continuity. Renderers and hazard presentation have no direct effect on QC or scientific imagery. Release calibration of the pacing and difficulty remains open.

Low light, fog and exposed routes can be used in particular contracts; the urban MMS game also supports ordinary day/night and weather conditions. The prototype requires distinct safe and exposed areas, one interruption and one recovery. Hazard species, combat and art are outside its conformance gate.
