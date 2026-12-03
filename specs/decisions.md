# Design decisions

| ID | Status | Decision |
| --- | --- | --- |
| D-01 | Agreed | Public name GSA. Four repositories as listed in the README. Original GSA is the design and scientific reference; gsa-spec governs the new engine adaptations. |
| D-02 | Scoped to control training | Carry both GNSS receivers. Reach sunlight and safety to establish the base. Traversal and rover surveying outside the safe zone carry risk. Base occupation is roughly 30 seconds, followed by quicker rover fieldwork. |
| D-03 | Prototype interpretation | Exactly 1,800 ticks, known mark, on foot, uninterrupted eligibility, measured pole heights and a 120-tick shot occupation. The two-metre setup radius, RTK thresholds and checkpoint geometry are prototype defaults. |
| D-04 | Preferred, verification pending | Base gsa-ota on Open Theft Auto if the exact Godot upstream, license, assets and standalone distribution check out. MTA/San Andreas is the other track. Earlier OpenMW exploration does not select the engine for this package. |
| D-05 | Open | Dynamic sunlight/safe-zone boundaries, pressure during setup, hazard types, damage/retreat and emergency save policy. The prototype uses fixed environmental flags and one scripted interruption. |
| D-06 | Open | Whether GSA uses combat. Creature encounters and fictional defensive gear were brainstormed. The original design excluded usable weapons for the player. A change needs an explicit design and rating decision. |
| D-07 | Open | Fictional enhanced canopy reception discussed under the label “Galileo L6/E6”. Settle the name, educational framing, obstruction effects and balance before inclusion. |
| D-08 | Open | Adjustment progression, base relocation, unknown-base positioning, resource economy, recovery penalties and exact adaptation of legacy missions into the new campaign. Automated setup/height accounting is part of the prototype, with the backpack presentation and calibration detail pending. |
| D-09 | Open | Project licensing and asset redistribution. Upstream leaves institutional licensing unresolved. This package uses newly authored text, schemas and synthetic data with upstream references. Select terms with the project owner and verify derivative dependencies before importing code or assets. |
| D-10 | Open | Full stochastic parity, correction age limits and PPK acceptance. Prototype equality uses injected errors and explicit availability. |

| D-11 | Agreed (scope correction) | GSA centers on MMS as in original gsa. Mobile acquisition, processing, QC, contracts and fleet progression are core. Portable RTK is supporting training/infrastructure. Do not import a survival-first GNSS campaign or combat from Datum Stranding. |
| D-12 | Proposed sequencing | First MMS product is a camera/facade contract, then integrated navigation and LiDAR field products. Use the original no-player-weapons baseline; changes require an explicit design decision. Exact balance and cross-engine fixture values remain to be versioned. |
