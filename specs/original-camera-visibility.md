# Original initial-camera feature visibility reference

These [prepared feature cases](../fixtures/original-camera-visibility/0.1.0/cases.json) preserve the original [visibility implementation][source], [initial profile][profile] and [observation tests][tests]. They are not a replacement for the shared [camera and reconstruction rules](mms.md) or [convergence gate](camera-conformance.md#convergence-gate).

The original initial camera excludes the ground-tagged objects. It requires the candidate centre to be in front of the camera (camera-frame forward depth > 0), no farther than its 100 m profile depth limit, and visibly projected in the image. The original then samples five points on the box face toward the camera, selected by the dominant centre-to-camera component normalized by the corresponding half-size: its centre and four points 65% of the way from that centre towards each corner. Each ray must project visibly, be within range, and be unoccluded to count. At least three of five rays must qualify. All four face corners must have forward depth strictly greater than 0.05 m when constructing the bounds. The minimum of the *unclipped* pre-distortion perspective bounding width and height must be at least 16 pixels; the stored bounds are clipped to the image afterwards.

Examples: exactly three of five samples and a 16×18 pixel bounding box pass; two visible rays do not, and a 15.9 pixel minimum fails even if all samples are visible. The 100 m centre-depth boundary is inclusive, while a centre at zero depth fails. A tagged privacy-review target may be visible but requires the privacy review flag in the output. Visibility alone does not establish a measured 3D point, adequate overlap or a successful reconstruction. A two-view ray pair still follows the shared acute-angle rule, and the independent quality and privacy requirements remain unchanged.

The fixture supplies prepared synthesis-only gates and dimensions, not a raycaster or an actual photograph. The accepted prepared output contains only feature attributes the original observation exposes (ray counts, minimum projected dimension, privacy flag); it does not carry the source depth, true geometry or occlusion oracle to reconstruction or player truth. No changes to camera, mission, acquisition, privacy, storage, price or progression logic.

## Original city raycast adapter

The original city scene's [occlusion callback][city-ray] first checks the independent commerce-car obstruction (except in the city save smoke). It then treats a ray whose squared Godot-space length is less than `1e-8 m²` as clear, and queries the world collision layer. No hit is clear. If the first hit belongs to the requested semantic target, it is also clear. Otherwise the hit must be strictly closer than the intended point minus **0.01 m** to block it. For example, a non-target hit 9 mm before a 10 m endpoint is clear, while a hit 11 mm before it is blocking. Use those brackets rather than assuming exact floating-point equality at the 10 mm boundary.

The [prepared city callback cases](../fixtures/original-city-camera-occlusion/0.1.0/cases.json) cover these ordered checks. They describe the original city's callback, not an engine-independent requirement to reproduce its collision layer, native objects or smoke bypass. They do not establish live visibility, capture readiness, observation quality or mission acceptance.

### Original commerce traffic and marathon precheck

The original [dynamic obstruction helper][dynamic-ray] checks a separate axis-aligned ENU box for each commerce car (size **4.0 × 1.9 × 1.55 m**, centre 0.8 m above its position) and, if active, the marathon group (size **3.2 × 3.2 × 1.8 m**, centre 0.9 m above its position). It does not rotate these boxes with a vehicle heading. A ray of length at most 0.0001 m is clear. The [original ray-box intersection][ray-box] starts at distance zero, treating a unit-direction component with absolute value below 10⁻¹² as parallel to that slab. A hit blocks only if its **entry distance is strictly greater than 0.1 m and strictly less than ray length minus 0.1 m**. An origin inside a box has entry distance zero and is not blocked by that box. A different box can still obstruct it.

For a 10 m ray, an entry 9 cm from either end is not an obstruction under this precheck; 11 cm is. These margins are distinct from the static first-hit 10 mm endpoint margin above. The [16 prepared cases](../fixtures/original-city-dynamic-occlusion/0.1.0/cases.json) cover the original axis-aligned extents, parallel/diagonal rays, origin inside a volume, multiple objects and active marathon. The enclosing city callback still controls its original save-smoke bypass. This is source-pinned reference geometry, not a requirement that a port invent dynamic actors or infer their position from an image, and not proof of native visibility, a capture, quality acceptance or progression.

[dynamic-ray]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Engine/World/CityEarlyHazardsAndAutoCapture.cs#L336-L358
[ray-box]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Core/Sensors/Camera/CameraVisibilityEvaluator.cs#L168-L196

[city-ray]: https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/src/Gsa.Engine/World/SaoDatumCityScene.cs#L1728-L1742

[source]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraVisibilityEvaluator.cs
[profile]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/CameraSensorProfile.cs
[tests]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/tests/Gsa.Core.Tests/CameraObservationTests.cs
