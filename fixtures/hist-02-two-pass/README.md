# Original HIST-02 two-pass survey replay

The [original city smoke](https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/src/Gsa.Engine/World/CityDeliverySmoke.cs#L131-L158) approaches each of the twelve drains on the handcart. For the first pass, it places the platform 1.5 m west and 5 m south of the target; for the second, 1.5 m east and 5 m south. Platform height is 100 m ENU in both passes. Heading aims toward the target on each pass. These are platform positions, not camera centers: capture must still apply the platform's calibrated camera mount. The two platform positions are 3 m apart.

The first protected review fails for missing parallax, despite observing all twelve targets. Rain begins before the second pass. After the second set is protected, the original review passes with twelve samples contributing to absolute RMSE. That sample count records the original smoke, not a new port acceptance minimum.

These offsets are a synthetic replay recipe for the [existing scene truth](../hist-02-drainage-layout/README.md), not observations, adjustment inputs, independent field check data, or a new live map. Do not substitute the offset geometry or target truth for reconstructed positions. The contract's quality, weather, payout, and unlock rules are unchanged. Earlier port teaching routes may keep their own placement and observations.
