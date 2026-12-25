# HIST-05 — wider convergence is not always more accurate

The [three-view worksheet](../fixtures/hist-05-pair-range-lesson/0.1.0/cases.json) is an illustrative synthetic exercise, not historical mission lore, a newly accepted geometry rule, a noise distribution, or a pair-selection algorithm. It preserves the [shared orientation-independent 5° gate](camera-conformance.md#convergence-gate), strictly forward rays, and the [original 250 m per-ray range](hist-05-stop-ray-range.md). A geometry pass is not a guarantee of absolute accuracy.

In a local horizontal ENU slice, let a held-out target have E=N=U=0. For each distinct shutter, use range `r` and bearing `a` from the worksheet to position the camera at `(r sin a, −r cos a, 0)`. Its aimed direction before perturbation is `(−sin a, cos a, 0)`. Apply the listed signed pointing perturbation `e` to the angle in the direction formula, producing `(−sin(a+e), cos(a+e), 0)`. All three have the same absolute pointing error, 0.1°. The target truth is used only after reconstructing the selected pair, not as an input to the intersection.

| Pair | Smaller angle | Held-out position error | Ray separation |
|---|---:|---:|---:|
| A+B (both near) | 5.8° | 0.345 m | 0 m |
| A+C (one distant) | 14.8° | 0.750 m | 0 m |
| B+C (one distant) | 9.0° | 1.006 m | 0 m |

Each pair intersects forward within the original range limit. The widest pair misses the target by more than twice the narrowest pair's error in this controlled realization. A larger angle is not in itself a guarantee of greater accuracy: the same angular perturbation can produce a greater lateral displacement at longer range. The exact in-plane intersection (zero ray separation) also does not establish absolute accuracy.

Ask students to rank the pairs by angle, then reveal the independent target discrepancies. Keep technically usable image fraction, geometric eligibility and accuracy against independent control/check evidence separate. One held-out synthetic target is not the original mission's full independent-check RMSE requirement. Do not rank actual pairs by maximum angle, change any cutoff, or create a product or campaign credit from the exercise.
