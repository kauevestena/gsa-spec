# Persistent lens contamination and stopped cleaning in the original city

The playable city's [early hazard handlers][early] apply already-triggered persistent obstruction increments of 0.28 (mud), 0.35 (flyer), and 0.16 (pigeon clutter). The [faction hazard handler][faction] applies 0.45 for a paint event that actually takes the lens-splatter path. Other faction reactions (spoofing or benchmark displacement) are not paint increments. These are the specific city handlers, not the distinct generic urban-hazard model or the transient [shutter rain contribution](original-city-camera-environment.md).

The [tracker][tracker] clamps each accumulated increment to 1 and resets the stopped-cleaning accumulator on every splatter. The city only steps cleaning while obstruction is positive, the active warning does not block cleaning, and either an accepted cleanup request is latched or E is physically held. Otherwise it calls `StepStoppedCleaning(0, 1)`, resetting elapsed cleaning without changing obstruction. A speed of absolute 0.1 m/s or greater also resets it. Three accumulated seconds below that speed (with the original 1e-9 s numerical tolerance) clears persistent obstruction and the request latch, saving the hazard change. The tablet button sets the request latch; the contextual E key handler has its own interaction priority and <0.25 m/s admission, which does not replace the stricter ongoing <0.1 m/s cleaning condition.

A warning or moving tick resets the cleaning time, but does not itself clear a previously latched request. Once obstruction is zero, a subsequent tick resets the accumulated cleaning time; continuing rain may still obstruct a shutter. A [hazard state export/import][state] preserves persistent obstruction but reconstructs a tracker with zero accumulated cleaning time; this is not persistence of the scene's input latch.

The [prepared sequences](../fixtures/original-city-lens-cleaning/0.1.0/trace.json) model only received events and cleanup-input gates. They do not trigger hazards, implement physical warnings, make claims about native controls or camera success, or decide mission rewards. No existing acceptance threshold, cooldown, price, clock, or lore is modified.

[early]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Engine/World/CityEarlyHazardsAndAutoCapture.cs
[faction]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Engine/World/CityFactionHazards.cs
[tracker]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Core/Sensors/Camera/EnvironmentalCameraAndOverlap.cs
[state]: https://github.com/kauevestena/gsa/blob/babe171a62490d7e338d924fbfa574ca68148340/src/Gsa.Missions/Gameplay/CityHazardState.cs
