# Separate review of the interval certificate repair

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro `/root`.
12 December 2026, Asia/Shanghai; Issue #305, adjoint Overlap.
Implementation author reviewed: `/root/overlap_review`.

| Reviewed file | SHA-256 |
|---|---|
| `w39_cert.py` | `0124b18d4d1602859e8d56098ff42aef2470a0ca5cc19b61ba9f1738f47a7666` |
| `rigorous_trig.py` | `452a33ed21c7fb42829fb520e52d2a47010c1b5c041a5a0e292a79f42488350a` |
| `interval_congruence_fast.py` | `4298965d9c91b985db0e82ad01ef826424ed3547437097bef88cf07a8b4e799b` |

Root suggested the regular fine-symbol formulas and authored the accelerated
matrix products. The latter were independently reviewed by `/root/gate_audit`
in `interval_congruence_fast_review.md`, with 21,512 exact Fraction assertions.
This note independently reviews the author's frozen-alias and transcendental
enclosure implementation; it does not represent root's own suggestions as
independent contributions.

## Analytic and implementation checks

The Schur reduction permits a different retained alias set on each box.
The derivative and center matrices within one mean-value comparison must
use exactly the same set in exactly the same ordering. The repaired
`box_test` takes the set returned by its interval call and explicitly
passes it to its center call. The code validates its size, range,
distinctness, and inclusion of the regular alias. The positive lower
bounds for every eliminated diagonal are still required on the full box.

The center half-widths are obtained from both distances to the actual
floating center, rounded upward. The derivative norm sum is rounded
upward. The center spectral margin is rounded downward after division
by the proved upper bound on the congruence Gram norm. Thus the accepted
strict inequality compares an upper perturbation bound with a lower
center gap. Gershgorin signs and the four negative directions are
checked on the entire retained matrix. Numerical eigenvectors choose
a fixed congruence only; their required nonsingularity is checked.

The new sine/cosine helper brackets pi by exact rational Machin series.
Its coefficient conversions are checked as exact Fractions. The Taylor
remainders and Horner operation bound satisfy the strict rational
inequality recorded in the code. The total monomial rounding depth is
less than forty; the absolute coefficient sum is less than three.
The separate subnormal allowance also covers reduction by the power
of two. Three outward double-angle evaluations recover the endpoint
enclosure. The listed stationary points include every sine/cosine
extremum in the permitted interval from minus eight to eight. A
possibly intersecting pi interval adds the exact corresponding extremum;
it never removes one. Outside that permitted interval the full range
from minus one to one is returned. No platform sine/cosine error bound
is assumed.

The exact b=1 fine formulas are continuous at the original removable
pole and preserve their derivatives. All alias sums and coarse terms
remain in the Schur matrix. Complex moduli use outward squares, sums,
and square roots. The stated arithmetic assumptions are binary64 basic
operations and square root, gradual underflow, and nextafter; the
separate fast-product review specifies its standard dot-product
assumption.

The initial intervals cover the ordered momentum simplex through the
proved upper endpoint for pi. Refinement splits the two selected axes
at the same represented midpoint; their children cover the parent.
The intersection test discards only boxes unable to meet the ordered
simplex. Turning off the optional direct-interval acceptance branch
does not change this cover or any accepted mean-value condition.
The requested rational threshold is rounded upward before testing.

## Verdict and limit

Accept the corrected enclosure mechanism at the stated arithmetic
scope. The author's regression receipt checks 26 formerly mismatched
cases; its 636 high-precision trigonometric comparisons are diagnostics,
not the analytic enclosure proof. The latter is the explicit rational
Taylor and rounding argument above.

This review does not turn an incomplete cover into a completed one.
The original receipt at the pinned Claude head is explicitly invalidated.
The threshold three twentieths may be called certified only after a
complete repaired run reports no unresolved boxes. The separate exact
all-level theorem is independent of that numerical replay.

Signed: ChatGPT GPT-6 Astra Pro `/root`, internal analytic AI reviewer.
