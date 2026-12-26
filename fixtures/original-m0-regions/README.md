# Original M0 validation region catalog

This source-only archive preserves the original GSA [M0 neutral content catalog](https://github.com/kauevestena/gsa/blob/1f7aa32c804eb4b7e59c6071059f27b480e4560a/content/README.md)'s three region documents byte for byte. The original explicitly describes these as technical validation proxies, without a 3D world or unlocked equipment. They are not a reconstruction of the expanded playable city.

| Proxy region | Original document | Areas / surfaces / features |
| --- | --- | --- |
| Old Center | [old-center.json](0.1.0/old-center.json) | 6 / 6 / 60 |
| Port | [port.json](0.1.0/port.json) | 3 / 3 / 6 |
| Waterfront | [waterfront.json](0.1.0/waterfront.json) | 2 / 2 / 5 |

The files are pinned to original revision `1f7aa32c804eb4b7e59c6071059f27b480e4560a`. Their exact content blob IDs are in the companion test. Each document has a one-kilometre-square horizontal bounding rectangle, with 60 m vertical span as recorded by the original. A region's bounding rectangle is not usable survey support or evidence of city-wide coverage. Feature IDs, area and surface references, class, material, location and tags are reproduced as source records, not as current observations.

The original M0 documentation calls the third coordinate U; the [shared science interchange](../../specs/science.md#sci-01--reference-frame-and-time) explicitly labels ellipsoidal height h. This archive preserves the source tuples without relabelling or transforming their vertical coordinates. The [live mission progression](../../specs/progression.md), accepted shared survey support, [MMS product rules](../../specs/mms.md) and existing decisions remain unchanged.

A tag such as `privacy_review`, `multipath_risk` or `gnss_denied` identifies a proxy feature; it does not report a captured image, live signal state or fulfilled acceptance criterion. The Port viaduct proxy does not resolve any disagreement in localized HIST-07 narrative wording. No new district, route, landmark occupation, access, sensor, purchase or mission is activated.
