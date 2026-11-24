# Replacing the thin-path reference by an exact compact averaged block

## Target and unchanged acceptance

Route: Wilson gauge action with one full adjoint Wilson Majorana field.
Target: C11, especially the all-depth gauge reference and its nonlinear input.
C11 requires the actual local gauge charts, complete gauge integration with the
full determinant and retained sources, and constants uniform in volume and step
number. A repaired quadratic reference alone does not close C11.

Assessed input: proof commit `255e23b6e4dfc9ea0522f70b12f82e95eaeb534a`, ledger
commit `a25ea6491ecb34f4d2ba52b31e75d47cc308b63a`, score 32 under map 1.0.0.
Use the exact Wilson source/Berezin identities, full compact fine covariance
gap, and the all-depth free fermion family. The preceding thin-path theorem
shows that its free plaquette variance is at least `g^2 b/4` after `b=3^j`.

## First missing estimate and proposed mechanism

Replace the auxiliary gauge block, while leaving the original physical
compact integral and every source coefficient unchanged, by a normalized
SU(2) probability kernel built from all translated path transports. The common
root connector is a coarse gradient at linear order. On closed currents it
cancels exactly, leaving a volume average of long straight paths. Derive the
actual free covariance, including all momentum aliases and all gauge/color
modes, and bound it above and below by the coarse Maxwell covariance with
constants independent of `b` and volume.

An exact normalized kernel insertion is different from a deterministic Haar
disintegration; it does not retroactively alter the existing C05 proof. Any
replacement must prove its own full coefficientwise identity and repeated
source normalization. The exact nonlinear block must then be checked against
C11's uniform analytic and locality requirements.

## Counterexample checks and review artifacts

Check the unaveraged path limit against its known linear growth. Verify the
finite Fourier formula against direct full-lattice current lifting. Verify
coarse-gauge-gradient cancellation, normalized kernel covariance, all aliases,
and scale composition. Explicitly test whether a soft kernel adds a new
variance at every step or whether its scale sum is bounded. Do not use a
stationary average as if it were the old composed thin-path map.

Expected artifacts: exact compact-block identity; all-depth free covariance
proof; finite exact certificate where feasible; explicit nonlinear and
repeated-source gaps. Request an independent scope review before any closure.

## Results subsequently obtained in this packet

1. `averaged_compact_block.md` proves the exact normalized compact insertion,
   its coefficientwise source identity, actual scale composition and uniform
   full free covariance bounds. `verify_averaged_block.py` and its saved
   certificate check exact finite current, alias and composition identities.
2. `averaged_free_locality.md` proves a common holomorphic gauge kinetic
   family, full forest conditional gap and exponential inverse locality.
3. `kernel_normalization_review.md` independently audits the parent packet's
   complete denominator, zero-free complex domain and all-order remainder.
4. `non_gaussian_majorana_interface.md` proves an explicit connected norm
   bound for all even degrees, all source marks and the retained vacuum
   logarithm, with its actual input-radius loss.
5. `uniform_small_field_operator.md` and `lohmann_domain_audit.md` establish
   the fixed-flat-chart operator and exact common smallness rectangle. This
   result alone is explicitly outside the frozen C11 completion scope.
6. `curved_fermion_reference.md` now supplies a complete covariant reference,
   full fine gap and analytic inverse bounds under an intrinsic plaquette
   condition, as well as the full oriented-Pfaffian logarithm identity.
7. `curved_gauge_hessian.md` uses the independently developed staircase and
   compact loop reference to prove the actual normalized-soft-kernel
   conditional gap on nonflat reconstructions, coefficient derivative bounds,
   exponential inverse and the explicit nonlinear force.
8. `cover_quotient_gap.md` proves an exact boundary estimate that passes both
   cover gaps to every compatible finite torus, retaining all winding paths
   and the original spin structure. There is no minimum-volume restriction.

9. `analytic_majorana_gram.md` proves the full background coefficient
   Pfaffian bound, including positive interpolation replicas, without a
   replica-count loss or an invalid coefficient-norm square-root inference.
10. `composed_reference_atoms.md` verifies the actual support, radius and
    accretivity hypotheses after the nonlinear mean. The complete positive
    square root and its determinant then have proved connected representations.
11. `curved_operator_extension.md` assembles the actual intrinsic curved
    operator. It whitens every fine fluctuation coordinate, integrates the
    complete non-Gaussian Majorana interaction, and applies one joint product
    theorem to all Gaussian balls and all independent forest Haar variables.
    Positive source radii retain every original coefficient; the full source
    cross/contact polynomial is inside that joint integral. Every scalar
    normalization and the complete Pfaffian remain explicit.

## Final scope assessment of this packet

The complete operator, rather than the earlier fixed-flat-chart result,
now supplies the three frozen Wilson C11 clauses: the actual intrinsic
good-field coordinates and region; the volume- and step-uniform connected
joint integration with all sources and determinant factors; and the full
nonlinear compact reconstruction/normalization and stationary mean.
The independent final pass is recorded in
`../compact/curved_operator_independent_review.md`; the separate source,
normalization and composed-reference pass is in
`../sources/curved_operator_source_review.md`.
The product theorem and its independent review are linked from the operator.

The physical compact measure is unchanged by the normalized auxiliary
insertion. The old ordered-product disintegration can remain before that
insertion and its auxiliary variables can subsequently be integrated.
The new exact reference marginal and source transport have their own proved
identities; no old cell-factorized bound is silently inherited.

This closes the stated C11 operator obligation for the Wilson route, subject
to the repository's final pinned assessment. It does not award any credit
for output-to-next-input induction, the large-field complement, critical
mass tuning, signed physical denominator estimates or the continuum and
supersymmetry-algebra limits. The earlier flat-chart proof and its scope
limitations remain as historical intermediate results.
