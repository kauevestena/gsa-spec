# Original F20 scientific export reference (planned E1)

The [original F20][f20] specifies an **unimplemented** expansion after 1.0, consistent with the [shared MMS scope](mms.md) and [data contracts](data.md). This reference preserves the original proposed behavior; it does not enable export, add a mission prerequisite or certify a port.

- Export only the selected protected processed estimate and revision, with available uncertainty; never write hidden reference coordinates or truth labels. Show destination, reference system, content and anonymization; image-associated personal data must be anonymized first. Cancellation must leave the original hash unchanged and no incomplete final file.
- The original proposed LAS 1.4 point format 6 uses 0.001 m XYZ scale, local offsets, synthetic GPS Week Time (global encoding bit 0 clear, seconds modulo 604800 and synthetic week in the sidecar), default unclassified points, and intensity/return information where available. LAZ must decode to equivalent integers and attributes. Document the fictional local datum, origin, model and recipe; do not invent an EPSG code. The 0.5 mm per-axis quantization illustration uses non-tie values, not a new tie-breaking rule.
- Trajectory CSV uses UTF-8, comma separation, decimal point and header `time_s,e_m,n_m,h_m,H_m,qx,qy,qz,qw,solution`, preserving enough precision to round-trip.
- The original proposes opt-in GeoJSON anchored synthetically at longitude −30°, latitude 0°, ellipsoidal height 0 m. Rotate local ENU into ECEF on the specified WGS84 ellipsoid, then convert to longitude, latitude and ellipsoidal height. Preserve the original ENU, local CRS, `synthetic_world=true` and orthometric height H in properties. The coordinate Z is synthetic ellipsoidal height, **not** H. No custom CRS member redefines longitude/latitude. This anchor does not establish a real geographical São Datum.

## Numerical illustration (not an exporter)

The [fixtures](../fixtures/original-export-reference/0.1.0/cases.json) use three invented points with no personal or real survey data. ENU (100, 200, 5) m converts to approximately (−29.9991016854°, 0.0018087375°, 5.00394077 m). The curvature term makes ellipsoidal height differ from the local Up coordinate. A separate H of 3.25 m remains a property. The test converts the stored longitude/latitude/height back to ECEF and local ENU with less than 1 mm error. It does not create GeoJSON or LAS/LAZ files.

The actual original interoperability gates remain future work: compare LAS/LAZ attributes and counts, round-trip CSV/GeoJSON, check protected product immutability and cancellation, and open products in independent readers including CloudCompare/QGIS. A redistribution-compatible dependency still needs verification.

[f20]: https://github.com/kauevestena/gsa/blob/bb4b6fc15fde66c893e6b1059a47b3425388e0f4/specs/features/F20-exportacao/spec.md
