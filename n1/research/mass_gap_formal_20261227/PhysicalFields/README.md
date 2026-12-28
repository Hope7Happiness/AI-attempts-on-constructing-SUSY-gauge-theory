# A conditional spectral gap from local fields and finite angular samples

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · [Local bounds](../LocalBounds/README.md) · [Proof and hypothesis changes](ANGULAR.md) · [Reproduction](REPLAY.md)

Shaoyang Guo operated GPT-6.3 Astra for this AI-assisted development and verification on 28 December 2026 (UTC+8). The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), especially §§3, 6–7 and Appendices C–E. This is a conditional result for a common vacuum sector. It leaves open both H1 and U1 of the [completion standard](../COMPLETION.md).

## What the theorem says

Read [`XuGap.Compose.gap_from_angular_samples`](LocalBounds/AngularGap.lean#L30) together with [`from_angular_samples`](LocalBounds/AngularRequests.lean#L36). Once the field and symmetry data in the signature have been fixed, the proof chooses two finite families of probes and additional finite samples. If their requests are met, there is one $d>0$ such that

* every reconstructed tensor component `D1.values` at cut $2d$ vanishes,
* $HP(d)=0$ and the range of $P(d)$ is the span of the vacuum, and
* every point $(p_0,\mathbf p)$ of the joint support of the physical spectral measure satisfies $p=0$ or $p_0^2-\|\mathbf p\|^2\ge d^2$.

The measure belongs to the given translation action. The proof gives no numerical value for the gap. The earlier entry [`gap_from_tensors`](LocalBounds/TensorGap.lean#L32) is still available with its [original requests](LocalBounds/TensorRequests.lean#L33). It takes operator estimates as input. The new entry derives those estimates, with stronger requirements on the physical field and collision data.

**Stress normalization.** This entry uses `PhysicalHook.Primaries M C encode (D1.fzTensor M κ 0)`. In particular it identifies the unadjusted symmetric mixed block with the stress used in the Ward law. [Xu v2, Appendix B.1](https://arxiv.org/html/2612.20720v2#A2.SS1) gives $S=T-g\,\mathrm{tr}_g(T)/3$ in four dimensions. The physical stress therefore has to be recovered as $T=S-g\,\mathrm{tr}_g(S)$. The [projection identity](../LocalBounds/Projection.lean#L1211) removes a metric term from the hook, but gives no corresponding invariance for the original stress law or divergence. The implication here is conditional on the stated identification. Applying it to the measured stress requires a separate trace correction.

## What still has to be supplied

1. **One theory.** The sector, translations, generators, point family, charges, locality, cyclicity, point variations, physical currents, stress law and divergence must hold on the same spaces. The compact primary tests and the real smears at every positive cut have to agree with the displayed readout and packet. One strongly continuous spin action must implement the transformations of translations, fields, axial tests and dotted charge.
2. **One choice of state and collision data.** Supply $\xi\ne0$, $v^2=\xi$ and [the scalar vacuum identity](LocalBounds/ScalarCenter.lean#L29) for this $v$. The point rotations, labels, expansion system, finite part, readout maps and two output families are fixed across both probe lists. Each probe requires [compact field identities](LocalBounds/CompactFields.lean#L37), explicit parities, the [four boost weights](LocalBounds/SiteWeights.lean#L47) and a [tensor expansion](LocalBounds/TensorExpansion.lean#L44). The latter includes the positive-cut reading of the inward $M(t)$, the point contribution and identification of the high-spin tensors. The older coarse request alone does not supply this expansion.
3. **Field identifications and angular samples.** There are at most six extra [null probes](LocalBounds/OddOrders.lean#L58). Two further finite sets require [axis samples](LocalBounds/AxisSample.lean#L40) of the current and of a single [quartic tensor realizing the rotated primitive](LocalBounds/PhysicalTensor.lean#L56). The bound of six applies only to the null probes. Compact test identities and boost laws are quantified over the stated test spaces and parameters. Finite sampling in direction still leaves continuum requirements.

In particular this result leaves the actual nonvanishing proof, the realization of the continuum inputs and the microscopic matching of the Wilson data to the construction. It makes no change to the project score.

## Earlier reductions

The [earlier entry from translations](../LocalBounds/A2Gap.lean) starts from displacement hypotheses. The following steps construct progressively more of its input.

* [Time-line restriction](LocalBounds/LineLift.lean), [the two-site fields](LocalBounds/TimeSites.lean) and [the common seed](LocalBounds/CommonSeed.lean) relate compact point tests to actual separated words. [The displacement argument](LocalBounds/SharedDisplacement.lean) keeps the ordinary readout and both vacuum columns on the same regularization. Making separate primitive choices for different tests would not justify this step.
* [Ordered products](LocalBounds/WordBounds.lean) put the low-energy cuts only on the outside of a word. The [strong limit](LocalBounds/WordStrong.lean) treats the adjoint and original columns together. [The tilted time-line comparison](LocalBounds/BoostSites.lean) reduces the transformation of an ordered product to single-field weights.
* [Inward motion](LocalBounds/ActualSegment.lean) gives the identity on a finite logarithmic segment. [The collision identity](LocalBounds/CollisionStart.lean) uses the common finite part and the angular term. [Closed-subspace integration](LocalBounds/LocalIntegration.lean) and [the primitive construction](LocalBounds/PrimitiveLocal.lean) prove localization of the even output. The energy order is common while the constants may depend on the finite segment.
* [Polarization](LocalBounds/Polarization.lean), [the symmetric tensor span](LocalBounds/TensorSpan.lean) and [the dotted decomposition](LocalBounds/DottedRead.lean) give the finite high-spin readout. [The two-column argument](LocalBounds/C5Read.lean) obtains the strict timelike estimates from the field data. The [earlier reduction](LocalBounds/TensorRequests.lean) then passes the very same witnesses to the preceding implication.

The files under [LocalBounds](LocalBounds/) here extend the sibling [LocalBounds](../LocalBounds/) source root. Both use the module prefix `LocalBounds`. The [verifier](verify_fields.py) rejects duplicate modules, duplicate public theorem names, missing imports and unpinned source files.
