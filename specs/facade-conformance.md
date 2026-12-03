# Facade contract replay 0.3.0

This is the automated portion of MMS Gate B. It exercises a single synthetic training contract across acquisition, reconstruction, QC, recollection and settlement. Run each adapter against the same [trace and scene](../fixtures/mms-facade/0.3.0/inputs.json). Only its evaluator receives the separate [check coordinates](../fixtures/mms-facade/0.3.0/evaluation.json). Keep the [expected snapshots](../fixtures/mms-facade/0.3.0/expected.json) outside the adapter.

## Contract and camera

Use an east/north/up frame in metres. Each of the three target centers belongs to a vertical, south-facing 2 × 2 m panel. Each panel contains four square cells of 1 m². A cell qualifies if its center and all four corners pass image bounds, incidence (cosine ≥ 0.5) and motion blur (≤ 2 px). There are no obstructions in this scene. Union qualified cell IDs across views of each panel. Reject an exposure for the panel when its center fails.

The camera is level and looks north with image right eastward and image down toward the ground. The trace supplies already-mounted optical centers and instantaneous ENU velocity. Use the 320 × 240 standard pinhole calibration with fx = fy = 160 px, cx = 160 px, cy = 120 px, zero distortion, half-open image bounds and 1/125 s exposure. At each fixed scene point, translational blur is the magnitude of its instantaneous image velocity times exposure duration. The near views are taken while stopped at successive positions. Step index starts at one and supplies synthetic time at one-second intervals.

Reconstruct each feature using its measured pixels, their camera calibration and estimated poses (ideal for this trace). Use at least two distinct viewpoints with baseline ≥ 1 m, convergence ≥ 5° and ray separation ≤ 0.10 m. Require three reconstructed features, independent 3D RMSE ≤ 0.10 m, ≥ 90% valid area and ≥ 80% qualified records. The fixture ledger starts at zero and awards 400 Coords once. These values define this fixture contract.

## Replay and evidence

Run the ordered steps in one contract session. Record snapshots at named probes.

| Operation | Semantics |
| --- | --- |
| `capture` | Attempt the three panels in ID order. Emit one outcome per panel. Store only accepted observations. Give each a stable ID formed from its step and feature. |
| `repeat_last_capture` | Resubmit exact copies of the accepted records from the last capture, including their IDs. Emit their custody outcomes in panel order. |
| `deliver` | Request normal contract settlement and emit the rejection reason or settlement status. Read the ledger from the resulting state. |
| `reload` | Serialize the contract and restore a new session from those bytes. Emit `restored` once restoration succeeds. |

After each named step, process the committed observations and evaluate the result. Report the operation outcomes, stored observation count, reconstructed feature count, unique covered area, QC reason or approval, RMSE (null until sufficient), settlement flag and ledger. The close views cover only the six lower cells. At the overview position, 30 m/s eastward motion produces 3.2 px of blur. A 3 m/s pass produces 0.32 px and fills all twelve cells. Check coordinates sit 0.03 m above the acquisition centers, yielding a 0.03 m RMSE for correctly reconstructed points.

Run `python tools/check_facade.py` for package validation. The [schema](../fixtures/mms-facade/0.3.0/schema.json) specifies the evidence envelope. Bind results to the exact files using SHA-256 over the concatenated binary SHA-256 digests of inputs.json and evaluation.json, in that order (`python tools/check_facade.py --input-digest`). Compare a submission with `python tools/check_facade.py --results facade-results.json`. Counts, outcomes and ledger values must match exactly. RMSE tolerance is 1e-6 m.

Playable acceptance separately requires the normal player entry point, movement, field acquisition, QC, recollection and delivery in both ordinary and calm variants. Engine-to-engine comparison requires verified submissions from both implementations.
