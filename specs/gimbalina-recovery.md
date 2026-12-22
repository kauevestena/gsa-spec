# Gimbalina’s original stress and safe recovery

In the original early campaign, Gimbalina’s stress runs from 0 to 100. [The original stabilizer][state] assigns these prepared startle inputs: horn **+10**, pothole **+15**, dog **+20**, fireworks **+25**. Rest lowers stress by **5 points per second**. A successful corn feed takes off **30 points**, clamped at zero, and starts a **10-second** cooldown. Non-resting time also counts toward that cooldown.

At continuous maximum stress for **5 seconds**, Gimbalina retreats to safety unharmed. A rest or successful feed before she leaves interrupts that continuous hold. Once she has left, time, startle events, and corn do not return her. The Office recovery clears stress, cooldown and the flight flag, preserves the number of retreats, and does not remove earlier observations. The original [locomotion test][witness] confirms that a departed Gimbalina stops new eligible camera capture until recovery.

The [prepared state cases](../fixtures/gimbalina-recovery/0.1.0/cases.json) cover cooldown at its boundary, rest, an interrupted 5-second hold, restoration during a hold, and an unharmed Office return. They use already classified inputs and elapsed physical seconds. They do not decide where hazards happen, move Gimbalina, spend corn in a port, define camera motion, or change its [head-attitude model](gimbalina-head-attitude.md) or the separate [Park Sprint](gimbalina-park-sprint.md).

### Original mascot subtitle

The [bilingual recording cue](../fixtures/gimbalina-voice/0.1.0/cue.json) preserves Gimbalina’s original reaction after a corn treat. A port can label it as a quote from the original script in recovery practice. The subtitle does not give corn, change stress or cooldown, guarantee zero camera jitter, alter a saved capture, or imply a live recording. The [original script entry][mascot] supplies the speaker and both languages; the prepared state cases above still govern recovery.

[mascot]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Missions/Campaign/Act1ClosureAndFullCampaignScripts.cs#L665
[state]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Mobility/GimbalinaStabilizer.cs#L31-L160
[witness]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/GimbalinaStressTests.cs#L105-L129
