# MMS camera kernel conformance 0.2.0 (Gate A)

The [inputs](../fixtures/mms-camera/0.2.0/inputs.json) exercise the engine-independent camera kernel in MMS-02. Pass only these inputs to the adapter. Supply its evidence to the evaluator, which owns the [analytical answers](../fixtures/mms-camera/0.2.0/expected.json). The [JSON Schema](../fixtures/mms-camera/0.2.0/schema.json) defines the input and evidence formats.

| Operation | Inputs | Successful result |
| --- | --- | --- |
| `project` | Named intrinsics and camera coordinates in metres, ordered right, down, forward | `pixel` in continuous (u,v) coordinates. Accept 0 ≤ u < width and 0 ≤ v < height. Reject Z ≤ 0 before division. |
| `ray` | Named intrinsics and a measured pixel | Unit `direction` in the camera frame after inverting the declared radial distortion. |
| `triangulate` | Two estimated ENU origins in metres and ENU directions, which need not be unit vectors | `enu_m` at the midpoint of the closest points on the forward rays and their `ray_separation_m`. |

Return only `reason` on rejection. The skew case shifts one ray 0.2 m north, so the midpoint shifts 0.1 m north while the ray separation is 0.2 m. The asymmetric camera isolates the vertical focal length and fourth-order radial term.

## Convergence gate

For both ports, normalize the ENU directions to `u` and `v`, then compute `c = clamp(dot(u, v), -1, 1)`. Use `acos(abs(c))`, in [0°, 90°], for the convergence test. Return `insufficient_parallax` when this smaller angle is below 5°; the gate includes 5°. Keep the sign of `c` for solving the closest points, and require both distances along the original forward rays to be strictly positive. A large oriented angle alone does not give reliable depth.

For an analytical check, set origins A=(0, 0, 0) and B=(10, 0, 0) metres ENU, with direction vectors (5, y, 0) and (−5, y, 0). Their forward rays meet at (5, y, 0) and have zero separation. Use these additional checks without changing the frozen 0.2.0 fixture:

| y (m) | Smaller crossing angle | Expected result |
| --- | --- | --- |
| 0.1 | 2.292° (oriented angle 177.708°) | `insufficient_parallax` |
| 5 × tan(4.9° / 2) | 4.9° | `insufficient_parallax` |
| 5 × tan(5.1° / 2) | 5.1° | Accept (5, y, 0) with zero separation |
| 5 | 90° | Accept (5, 5, 0) with zero separation |

The [original feature-inventory implementation](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Core/Sensors/Camera/FeatureInventoryTriangulator.cs#L470-L485) used the oriented angle for its test. That is a historical reference, not the rule for the ports. These synthetic cases do not establish a Bus Corridor route outcome or change tunnel survey rules. The [three-view range/angle worksheet](hist-05-pair-range-lesson.md) illustrates why a qualifying wider pair is not necessarily more accurate, without changing the gate, range or mission approval.

Run `python tools/check_camera.py` to validate the fixture package. Emit one evidence document with suite, implementation, full implementation revision, runtime, SHA-256 of the raw inputs.json bytes, and a cases object keyed by every input case ID. Run `python tools/check_camera.py --results camera-results.json`. The evaluator compares metre fields to 1e-6 m, pixels and unit vectors to 1e-8, and diagnostic strings exactly. Pin the spec commit in each adapter. Cross-engine parity requires both adapters to pass the same suite and digest.

The separate 0.1.0 suite covers control surveying. Gate B covers the interactive facade contract, including field acquisition, recollection and delivery.
