# MMS camera kernel conformance 0.2.0 (Gate A)

The [inputs](../fixtures/mms-camera/0.2.0/inputs.json) exercise the engine-independent camera kernel in MMS-02. Pass only these inputs to the adapter. Supply its evidence to the evaluator, which owns the [analytical answers](../fixtures/mms-camera/0.2.0/expected.json). The [JSON Schema](../fixtures/mms-camera/0.2.0/schema.json) defines the input and evidence formats.

| Operation | Inputs | Successful result |
| --- | --- | --- |
| `project` | Named intrinsics and camera coordinates in metres, ordered right, down, forward | `pixel` in continuous (u,v) coordinates. Accept 0 ≤ u < width and 0 ≤ v < height. Reject Z ≤ 0 before division. |
| `ray` | Named intrinsics and a measured pixel | Unit `direction` in the camera frame after inverting the declared radial distortion. |
| `triangulate` | Two estimated ENU origins in metres and ENU directions, which need not be unit vectors | `enu_m` at the midpoint of the closest points on the forward rays and their `ray_separation_m`. |

Return only `reason` on rejection. Test the acute angle between the ray lines against the five-degree minimum and require both closest points to lie ahead of their origins. The skew case shifts one ray 0.2 m north, so the midpoint shifts 0.1 m north while the ray separation is 0.2 m. The asymmetric camera isolates the vertical focal length and fourth-order radial term.

Run `python tools/check_camera.py` to validate the fixture package. Emit one evidence document with suite, implementation, full implementation revision, runtime, SHA-256 of the raw inputs.json bytes, and a cases object keyed by every input case ID. Run `python tools/check_camera.py --results camera-results.json`. The evaluator compares metre fields to 1e-6 m, pixels and unit vectors to 1e-8, and diagnostic strings exactly. Pin the spec commit in each adapter. Cross-engine parity requires both adapters to pass the same suite and digest.

The separate 0.1.0 suite covers control surveying. Gate B covers the interactive facade contract, including field acquisition, recollection and delivery.
