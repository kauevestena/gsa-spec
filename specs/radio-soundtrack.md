# Shared soundtrack and radio playback

This is the incremental audio implementation contract for original GSA, GSA MTA and GSA OTA. It complements, rather than completes, [F17](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F17-arte-audio/spec.md). It preserves the [original localized radio identities](../fixtures/original-radio-locales/0.1.0/catalog.json). The three existing active stations and Off remain in this order:

| Selection | Original key | English / Portuguese | Musical direction |
| ---: | --- | --- | --- |
| 0 | radio.station.off | Radio Off / Rádio Desligado | Silence |
| 1 | radio.station.geodesia | Geodesy FM / Geodésia FM | Bright, warm, late-1990s-inspired pop-funk |
| 2 | radio.station.multicaminho | Multipath Radio / Rádio Multicaminho | After-dark electronic, synth-driven atmosphere |
| 3 | radio.station.onda | Carrier Wave / Onda Portadora | Relaxed electric-key lounge and nighttime grooves |

These are creative briefs, not compositions or licenses. The existing Orla Trópica FM archive and its distinct story identity remain intact; it is not silently substituted for an active station.

## Playback behavior

- Music has an independent 0–100 volume, with an initial default of 45 where no user setting exists. Off and zero volume never imply an alternate station or stream. Preserve existing user preferences when migrating.
- Select stations in the same cyclic order. Engine-specific controls must not override survey capture, interaction or vehicle input. Music transitions should avoid abrupt clicks and unintended overlapping tracks. Reserve mix headroom; lower music when genuine spoken instruction is playing, where that voice exists, and restore it smoothly. A subtitle alone is not proof of a recorded voice.
- The original game's existing audio may continue unchanged in musical content; improve playback/mixing without rewriting its musical material. A port may consume only locally available, explicitly authorized soundtrack assets. A missing, invalid or unavailable recording is a silent fallback, not a successful audio playback claim. No network radio, external streaming dependency, or copying copyrighted game soundtracks.
- Every released recording needs a manifest item with stable track ID, station key, relative packaged path, title, author/creator, license or rights basis, source/provenance, SHA-256 and measured duration. Reject path traversal and external URLs. Do not add invented durations, placeholder licenses, or unverified audio. A real soundtrack pack can be attached later without changing mission logic.
- Soundtrack and radio operations never change rewards, mission timers, acceptance, sensor data or campaign progression. Language changes preserve station identity and use existing localized subtitles. Engine adapters may keep user audio preferences separate from campaign state.
- The original F17 final acceptance bar still requires at least ten minutes of programming per station and language, at least two musical pieces, a scripted talk show, bilingual voice/subtitles, offline operation and provenance. A playback scaffold, procedural loop, read-only transcript or silent fallback is not completion of that requirement.

## Verification

For each port, record the exact tested revision, station/order and independent control checks, behavior with absent assets, and valid local playback only if an authorized recording is present. Confirm that switching/off/mute do not change survey or campaign state. Native listening and gameplay verification must be distinguished from headless or domain tests. Do not claim a new soundtrack from infrastructure-only work.

See [contract cases](../fixtures/radio-soundtrack/0.1.0/cases.json).
