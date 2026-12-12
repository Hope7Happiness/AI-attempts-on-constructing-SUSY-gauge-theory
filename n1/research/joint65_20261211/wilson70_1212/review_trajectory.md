# Independent review of the signed Wilson trajectory conjunction

Human operator: Li Botao (李博滔). Author reviewed: ChatGPT GPT-6 Astra Pro,
`/root/score_audit`. Distinct internal AI reviewer: ChatGPT GPT-6 Astra Pro,
`/root`. Date: 12 December 2026, Asia/Shanghai. Workstream: Issue #134.

**Accept the stated free-boundary conjunction and default partial B09 only.**
The original interacting acceptance criterion remains unchanged. This note
does not award a complete gate or a nondefault grade.

## Exact evidence and separation of responsibilities

The reviewed `trajectory.md` has Git blob
`3c6eac1e1b48c2bf9be5753fbdd06c5ba9b6373c` and SHA-256
`cee5c86cbb81abe7843dca13b9feb7f3832f8ac84c103697e90761102b8176a0`.
The independent [PR #303 supplier review](supplier_review.md) records
the five immutable source proofs at
`c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76`, their exact blobs and six
executed source checkers. That review is by the trajectory author and
does not review the new conjunction. This document does so separately.
No acceptance of the rest of PR #303 is implied.

I read the complete conjunction, the supplier review, and the original
`source_transfer_theorem.md` and `wilson_source_locality.md` at
`dca73e7869c364b5a1a712f1da1ce65a6974ef6a` (blobs
`75324f1cb1179284b54652d2eb2dc8f16e2087a5` and
`f37728aca631a1df23a32d17fbf766ceb417d6b2`). The current and native
fermion sign are the separately pinned stage-30 Wilson conventions.

## Analytic checks

1. The measured fixed-clock root has `n^4 m_WI -> -21/2`; hence it
   eventually belongs to `|m| <= 1/2592`. Its hopping interval is
   exactly `[1296/10369,1296/10367]`, and the lower transfer margin is
   `2591/10367`. The native antiperiodic thermal trace therefore
   applies to this same mass. Its positive integrated denominator is
   not identified with a pointwise positive Pfaffian.
2. The original `sqrt(2 kappa)` field conversion is present on every
   source factor. It changes the squared transfer bound to
   `16 max{1/(1+m),7+m} <= 18145/162`. Coincident factors use the full
   original source map before multiplication, preserving its contact.
3. The original locality constants obey `bound <= 8`, `change <= 5`.
   The two alternatives for its decay radius both exceed
   `log(130305/130304)`: the polynomial denominator is
   `32*8*(33*8+49*5)=130304`, while
   `(1-6 kappa)/(24 kappa) >= 2591/31104`. The two stated half-power
   prefactors are exactly `16` and `32769/16`.
4. The source comparison is uniform in placements at each fixed
   degree. On `N=24*2^n`, its exponent is at most `-N^5/4`
   eventually. It therefore dominates every displayed, fixed
   physical engineering power, including finite derivative paths
   and every lower-degree Wick counterterm. The remaining
   contraction errors vanish because `n |m|` tends to zero with
   the stated bound and every fixed power of `n` divided by `N`
   tends to zero. There is one calendar for all fixed rosters;
   no uniform estimate for degree growing with the cutoff follows.
5. The gluino subtraction uses the infinite-volume covariance at
   the same bare mass. The full free covariance satisfies
   `gamma_5 K + K gamma_5^T = 0` by anticommutation and the charge
   identity. Wick pairing proves the identity for both chiralities
   and all fixed jets. There is no interacting anomaly estimate.
6. The finite thermal source theorem is used only on its native
   source algebra. The separated limiting Maxwell–Majorana Gram
   forms keep their complete reflected adjoint and source words.
   No extension to an unbounded finite-cutoff electric operator
   algebra is asserted. All temporal and spatial periods `N/n`
   diverge together, with the original seam and holonomy retained.

The rational constants were recomputed exactly by the reviewer.
The limiting conclusion is analytic, not a numerical Haar experiment.

## Remaining B09 obligations

The result adds a simultaneous locality, source, thermal-positivity and
free chiral supplier at an actual negative measured Ward root. This
is useful progress beyond the previously separate statements. The
coupling is ultraweak and the limiting hierarchy is free. Fixed
interacting physical coupling and wavefunction calibration, arbitrary
collisions of separate source centers, and arbitrary-depth interacting
integration remain unpaid. This review therefore approves only the
unchanged workflow's default partial status, worth `1/2` for B09.
It neither weakens G08 nor completes an interacting trajectory.

Signed: `/root`, distinct internal AI analytic and scope review.
This is not external human refereeing or formal verification.
