# Scope review of upstream 2e481fa: local native axial comparison

**Assessed revision:**
`2e481fa5653aebfe6736e47b9dfef44e2fb295e7`,
“Identify the local Majorana axial anomaly with the reconstructed cell charge.”

**Decision: no new milestone completion and no score change.** The
reviewed additions strengthen the already established native axial
structure. They do not close the physical supersymmetry-defect,
renormalization or current-collision gates. The separate route totals
remain `native_original=24`, `native_corners=26`,
`wilson_majorana=30`; these totals are not added together.

The new proof is `n1/chiral_comparison_current.md`, Sections 1–6.
The change to `n1/local_pontryagin_charge.md`, Section 6, links its
earlier global bounded-flow construction to the new local construction.
The additions to `n1/local_pontryagin_charge.py` replay the comparison
operator and the finite source-bearing axial trace algebra. The other
changed files are explanatory indexes. This is a milestone-scope review;
it does not independently reprove the external reconstruction and local
index inputs, and assigns no new completion on their basis.

## 1. What the new statement supplies

The note uses the original native reconstructed continuum Dirac
operator, its original smooth sampler and its original site operator
on the periodic four-torus. It constructs a uniformly invertible
comparison of the continuum and site Weyl complexes. Physical kernels
of either operator remain allowed. This comparison inverse is not an
inverse of the massless physical Dirac operator.

After subtracting the short-time continuum inverse, the graded trace
identity identifies the difference between the site axial density and
four times the reconstructed fundamental cell charge as the divergence
of a real antisymmetric bond current:

\[
 \sum_{j\text{ neighboring }i}J_{ij}
 =\operatorname{tr}(\widehat P_--P_+)_{ii}-4q_i,
 \qquad J_{ji}=-J_{ij},\qquad |J_{ij}|\le C.
\]

Here the symbols denote the modified negative and ordinary positive
site chirality spaces and the charge of the corresponding reconstructed
cell, with the conventions of the cited note. The improvement over the
earlier bounded global-flow construction is its stated exponential
insensitivity to links changed outside a neighborhood of a bond.
Distances and constants are in fine cell units. The first original-link
variation also has a localized bond-current representation, including
the variation of the reconstructed charge.

Section 6 then performs an even axial change of the entire retained
Majorana field, holding the links fixed. Its finite Berezin Jacobian,
action commutators, source variation and comparison current give

\[
 \langle X_f\mathcal O\rangle_{g,0}
 =4\left\langle\left(\sum_i f_iq_i\right)\mathcal O\right\rangle_{g,0}
 +\sum_{(i,j)\text{ positive bonds}}(f_i-f_j)
       \left\langle(j_{ij}+J_{ij})\mathcal O\right\rangle_{g,0}.
\]

The notation is the original note's: `X_f` is its local axial
variation, `j` its fermion-bilinear current, and `J` the comparison
current above. At constant `f` the current term vanishes and the
global anomaly is `4q`. The identity is polynomial before gauge
integration and before division by the source-free partition function.
It therefore retains saturated coefficients when the scalar Pfaffian
vanishes. This is substantive finite axial/source information.

## 2. Comparison with the unchanged milestones

| Gate | Assessment of the new evidence |
|---|---|
| A09 | Both native routes already have completion for their regulated axial/center laws, index selection and mixed response. The local cell-charge formula strengthens that evidence; it does not earn a second point. The new note does not replace the earlier center-background proof. |
| C14 | The comparison inverse is gapped by construction, but no new normalized estimate for the retained physical near-zero source sectors or their relative weights is proved. The massless source-integrability gate remains incomplete. |
| E07 | A local axial comparison and its first link derivative do not bound the full physically normalized supersymmetry defect. The gauge-action variation, differentiated source minors, reconstruction terms and source-weighted low-energy contributions still require their common physical-limit estimate or signed cancellation. |
| E08 | The note supplies one local axial identity. It does not prove a common nonperturbative local expansion of the complete supersymmetry-breaking insertion, its relevant/marginal and source-contact coefficients, or a uniform remainder on the fluctuating measure. |
| E09–E12 | There is no convergence and physical normalization of a renormalized supercurrent, nor all continuum equation-of-motion, separated supersymmetry or single-current transformation contacts. |
| E13 | No overlapping or nested multi-supercurrent collision has been renormalized, and no current-current stress-tensor contact or compatibility of collision orders has been established. An axial comparison current is a different insertion. |
| E14–E15 | The local axial anomaly does not construct the renormalized stress tensor or prove full supersymmetry/gauge/translation consistency on the renormalized physical source functional. Existing global anomaly information is not counted twice. |

The first derivative in Section 5 permits gluino-valued tangent
coefficients algebraically. That observation is useful input to a
supersymmetry variation, but it supplies neither the other terms in
that variation nor their source-weighted expectations. The note
itself distinguishes this axial current from the dynamical
supercurrent.

## 3. Why locality and bounded bonds do not close the physical estimate

Let the fixed physical period be `ell`, let `a=ell/N`, and sample a
fixed smooth physical scalar test as `f_i=f(ai)`. The displayed bond
bound alone gives

\[
 \left|\sum_{(i,j)\text{ positive bonds}}(f_i-f_j)J_{ij}\right|
 \le 4C N^4 a\,\|\nabla f\|_\infty
 =4C\,\ell N^3\|\nabla f\|_\infty.
\]

This is only an upper bound; it is not a lower bound or a claim that
the sum diverges. It demonstrates the missing estimate: bounded
fine-cell coefficients and exponential dependence on nearby links
do not themselves produce a vanishing physically summed remainder.
Extra source insertions require their own normalized control. A
special cancellation for a constant test or an uninserted expectation
does not establish the all-source E07 condition.

The original native measure is the one used in the new note's
normalized identity. Its pointwise operator algebra does not depend
on the choice of native gauge weight and can be inserted under the
four-corner weight with its own existing normalization. This does
not transfer a dynamical expectation estimate or change any native
completion status. The Wilson regulator has a different axial
breaking law and receives no result from this comparison.

## 4. Certificate scope and accounting

The added exact replay checks the finite comparison-operator square,
its inverse on the active comparison spaces and the graded trace
identity. Its short-time multiplier is replaced by a rational
resolvent with the same algebraic relation; it therefore does not
test continuum heat-kernel remainder or locality estimates.
The source test keeps a four-source Pfaffian equal to `-16/9` at
a kernel and `-100/81` away from it, and verifies the local axial
variation with its nonzero Jacobian trace. These are finite algebra
checks and retain their stated scope.

The appropriate ledger change is an updated assessed upstream
revision and supporting evidence for the native axial/local-defect
work. No acceptance criterion, weight or route status changes.
The previously reviewed Wilson completion at `30/100` remains
supported by its own immutable proof packet and independent reviews.
