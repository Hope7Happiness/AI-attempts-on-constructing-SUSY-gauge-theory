# Independent AI review of the all-compact repeated fermion reference

**24 November 2026. Human operator: Li Botao. AI reviewer: ChatGPT,
GPT-6 Astra Pro, coordinating agent. Author: separately tasked scope-review
agent. This is an AI mathematical scope review, not human refereeing or
formal verification.**

Reviewed: [all_compact_curvature_gap.md](all_compact_curvature_gap.md),
including its complete inverse/logarithm extension, equations (25)–(40).
The reviewer proposed the simultaneous cutoff/degree choice used in that
extension and checks the author's complete implementation here. The local
curvature-penalty argument was independently developed by the author.

## 1. Full-field coercivity

I checked the inherited full-spinor free inequality, its cover compression,
the 24-path reversal symmetry, the forest averaging term, and the source
localization estimate. The complete local comparison error is bounded by
`R[72S_1+288]` times the square root of the sum of adjoint plaquette defects
squared. Young's inequality costs exactly `1/(4M_f)` plus the multiplier
in equation (5), with no overlap-count multiplier.

For every point where a localization function is nonzero, its entire box
lies in the radius-`6R` neighborhood of that point. Summing its squared
localization weights therefore bounds the negative curvature term by the
one displayed diagonal multiplier. The free lower bound `1/M_f` loses
`1/(4M_f)` in Young's inequality and `1/(4M_f)` in localization, leaving
exactly `1/(2M_f)`. A signed scalar mass of absolute value at most
`1/(4M_f)` leaves `1/(4M_f)`.

The cover-to-quotient application retains integer-offset multiplicities,
including small tori and temporal winding signs. The added multiplier
has zero endpoint first moment, so it adds no localization error. Its
dependence on all background plaquettes is retained in its declared paths.

The algebraic scalar identity
`Tr_ad[(1-Ad U)^T(1-Ad U)]=8-2(Tr_fund U)^2` is valid both on SU(2) and
under the stated inverse-word complex continuation. It has values in
`[0,8]` on the real compact domain. Its coefficient variation is at most
`8(exp(12s)-1)`, and its complete small-curvature coefficient bound is
`8 delta^2+96 delta s+1728s^2` on the declared domain. I checked the
derivative and factorial constants rather than treating the real bound
as an analytic coefficient estimate.

## 2. The reference really has complete local inverse atoms

The new section (25)–(40) establishes more than pointwise inverse decay.
The complex accretivity constants are fixed before any truncation. For
the homotopy, the real-part bound is `1/(8M_f)=2c`; omitting a Dirac tail
of norm at most `c` leaves the required `c`. The full curvature multiplier
and all averaging terms are retained in every polynomial matrix.

The common truncation range and polynomial degree are the same integer
`K`. This is a valid noncircular choice: the number of endpoints in a
matrix power is polynomial in `K`, while `q^K` and the Dirac tail decrease
exponentially. The partial inverse bound `B_K` has degree eight in `K`.
The two inequalities (33) therefore have a finite solution. The very small
positive support exponent and coefficient radius are chosen only afterward.

The Cauchy bound is applied separately to each matrix block before its
compact supremum and endpoint sum. The box contains at most `12V_K`
complex link coordinates; the selected radius gives
`(1-s/rho)^(-12V_K)<2`. This avoids exchanging the supremum and the
support sum. The support of every residual long path and every curvature
term remains explicit.

In (34), the full remainder has row norm at most `1/8`. Its root norm is
at most `V_K/8+B_K root(tail)`. The geometric sums are `8/7` and `64/49`,
so (35)–(36) follow from the original row/root product rule. The final
inverse is exact: the finite polynomial and truncation are only used to
organize the convergent full remainder, not to discard operator terms.

The oriented Pfaffian logarithm uses the complete identity homotopy and
its trace-integral formula. The factor six in (38) is half of the full
twelve-dimensional block trace estimate. Charge compatibility, real
adjoint structure and accretivity keep the oriented reference Pfaffian
positive at real fields. No physical ungapped inverse is introduced.

## 3. Exact physical scope and verdict

The theorem preserves the repeated free symbol at flat fields and is
uniform in depth, volume and every real compact background. Its new mass
interval is explicitly narrower than the earlier first-Wilson-step
interval. The physical interacting density is preserved by equation (22)
only with its entire opposite quadratic compensator retained.

The compensator is globally bounded but is not uniformly small in the
global interaction norm. Neither the reference theorem nor its inverse
atoms control its connected gauge/fermion rough-block contraction or
the scalar compensator of the positive gauge reference. They do not
construct a critical mass trajectory.

**Verdict: the all-compact reference gap, positive analytic neighborhood,
complete local inverse/source atoms and oriented Pfaffian logarithm pass
review at their stated scope. C12 and C13 remain partial.** The associated
complete strong-compensator source estimate is a separately authored note
and receives its own independently attributed review.
