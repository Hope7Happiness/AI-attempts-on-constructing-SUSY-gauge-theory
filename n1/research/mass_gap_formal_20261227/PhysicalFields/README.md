# A conditional spectral gap from short-distance measurements on physical rays

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · [Local bounds](../LocalBounds/README.md) · [Physical rays](LABORATORY.md) · [Sampled currents](CURRENTS.md) · [Observable quotient](QUOTIENT.md) · [Parity samples](SAMPLES.md) · [Stress, readout and hypotheses](MEASUREMENT.md) · [Reproduction](REPLAY.md)

Shaoyang Guo operated GPT-6.3 Astra for this AI-assisted development and verification on 28 December 2026 (UTC+8). The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), especially §§3, 6–7 and Appendices C–E. This is a conditional result for a common vacuum sector. It leaves open both H1 and U1 of the [completion standard](../COMPLETION.md).

## What the theorem says

Read [`XuGap.Compose.gap_from_matrix_elements`](LocalBounds/MatrixGap.lean#L25) to use the original field products on the common domain. The [comparison of inputs](LABORATORY.md#starting-from-matrix-elements) explains the weighted error and the order of limits. Use [`XuGap.Compose.gap_from_laboratory`](LocalBounds/LaboratoryGap.lean#L25) if the restored fields and fixed-cut errors are already available. Its [short-distance data](LABORATORY.md) allow separate restoration powers for the two radial words and a vanishing error at each fixed low-energy cut for the scalar product. The [sampled current theorem](LocalBounds/SampledGap.lean#L23) uses a common tensor expansion instead. Its [finite version](LocalBounds/CurrentGap.lean#L24) permits extra generators with explicit compact variation and rotation laws. The [quotient argument](QUOTIENT.md) recovers the measurements when compact tests fail to distinguish field vectors. Each route gives a single $d>0$ such that

* every reconstructed tensor component `D1.values` at cut $2d$ vanishes,
* $HP(d)=0$ and the range of $P(d)$ is the span of the vacuum, and
* every point $(p_0,\mathbf p)$ of the joint support of the physical spectral measure satisfies $p=0$ or $p_0^2-\|\mathbf p\|^2\ge d^2$.

The measure belongs to the given translation action. The proof gives no numerical value for the gap. The field evaluated in the conclusion contains the physical metric correction. [The stress argument](MEASUREMENT.md) derives its conservation from compact measurements of the mixed block and current. The [angular proof](ANGULAR.md) explains how finite samples replace the low-energy bounds. Its intermediate entry uses the zero trace representative. For physical measurements use the corrected entry above.

## What still has to be supplied

1. The sector, translations, generators, point family with the specified regular extension, charges, locality, cyclicity and a common strongly continuous spin action. Supply the physical dotted-charge and translation laws. The direct theorem assumes the parity samples cover the generators. [An alternative entry](LocalBounds/CurrentLaboratory.lean#L25) keeps compact variation and rotation identities.
2. A label realizing the compact test action of each parity component, plus scalar and unit samples. Supply the ordinary stress Ward identity as a [weak limit on vacuum words](LocalBounds/CurrentWard.lean#L38). The construction derives the current labels, both measurement identities, the readout, its distributional differentiation and the divergence law.
3. A linear spin group action on the field vectors with [compact covariance](LocalBounds/SlotSmear.lean#L30), the transformation laws of the scalar, vector current and a single quartic tensor realizing the primitive, $\xi\ne0$ and the vacuum value $v$ with $v^2=\xi$.
4. The compact statistics law and [directional expansions](LocalBounds/LaboratoryLines.lean#L35). Fix the angular data, gradient, finite part and two basis comparisons for each spatial direction before varying the spinor. The [matrix version](LocalBounds/MatrixLines.lean#L62) asks for a weighted remainder bound and radial limits on pairs of smooth vectors. The [operator version](LABORATORY.md) asks for the resulting statements at fixed energy cuts. The [earlier route](LocalBounds/TensorExpansion.lean#L44) uses a common collision system across the requested frames.

In particular this result leaves the actual nonvanishing proof, the realization of the continuum inputs and the microscopic matching of the Wilson data to the construction. It makes no change to the project score.

## Earlier reductions

The [earlier entry from translations](../LocalBounds/A2Gap.lean) starts from displacement hypotheses. The following steps construct progressively more of its input.

* [Time-line restriction](LocalBounds/LineLift.lean), [the two-site fields](LocalBounds/TimeSites.lean) and [the common seed](LocalBounds/CommonSeed.lean) relate compact point tests to actual separated words. [The displacement argument](LocalBounds/SharedDisplacement.lean) keeps the ordinary readout and both vacuum columns on the same regularization. Making separate primitive choices for different tests would not justify this step.
* [Ordered products](LocalBounds/WordBounds.lean) put the low-energy cuts only on the outside of a word. The [strong limit](LocalBounds/WordStrong.lean) treats the adjoint and original columns together. [The tilted time-line comparison](LocalBounds/BoostSites.lean) reduces the transformation of an ordered product to single-field weights.
* [Inward motion](LocalBounds/ActualSegment.lean) gives the identity on a finite logarithmic segment. [The collision identity](LocalBounds/CollisionStart.lean) uses the common finite part and the angular term. [Closed-subspace integration](LocalBounds/LocalIntegration.lean) and [the primitive construction](LocalBounds/PrimitiveLocal.lean) prove localization of the even output. The energy order is common while the constants may depend on the finite segment.
* [Polarization](LocalBounds/Polarization.lean), [the symmetric tensor span](LocalBounds/TensorSpan.lean) and [the dotted decomposition](LocalBounds/DottedRead.lean) give the finite high-spin readout. [The two-column argument](LocalBounds/C5Read.lean) obtains the strict timelike estimates from the field data. The [earlier reduction](LocalBounds/TensorRequests.lean) then passes the very same witnesses to the preceding implication.

The files under [LocalBounds](LocalBounds/) here extend the sibling [LocalBounds](../LocalBounds/) source root. Both use the module prefix `LocalBounds`. The [verifier](verify_fields.py) rejects duplicate modules, duplicate public theorem names, missing imports and unpinned source files.
