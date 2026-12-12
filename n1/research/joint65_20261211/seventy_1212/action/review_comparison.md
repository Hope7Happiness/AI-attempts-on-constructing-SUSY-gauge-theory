# Overlap B02, B03 and B10 regulator-interface scope review

Issue #305, input main 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
Li Botao (李博滔), human operator. ChatGPT GPT-6 /root/wilson_algebra,
12 December 2026 UTC. I am the distinct same-family internal AI
reviewer of /root's calculations. I authored the separate ultraviolet
charge algebra and domain work. No conclusion from those calculations
is used in this acceptance. The reviewed versions are

| Proof | SHA-256 |
|---|---|
| [comparison](../comparison.md) | afc82e045ead0112f2608f9ace271fb8061cc34d29f765d4dc1eb2370a75c484 |
| [joint choice](../joint.md) | cf0c8e25262eb5e506743d1a9ddb6b70e60904c4f4bcb0c4db2d2773977d7f13 |
| [compatibility](../compatibility.md) | 033635d52c76600d2eb67e131151e319e21224c989487872f98acba8ab409ce3 |

I used the unchanged [catalog](../../../../milestones/catalog.md),
[route definition](../../../../milestones/overlap_route_1_6.md),
[workflow §§2–4](../../../../milestones/workflow.md) and the earlier
[normalization audit §2](../../../overlap_adjoint_20261205/normalization_gate_audit.md).
The scope here is the original adjoint overlap regulator. The only
part of joint.md needed is the overlap construction on the massless
unfluxed expanding thermal window, including the conditions on the
coupling in §§1–3. The Wilson mass fit and continuum estimates
in §4 are outside this decision.

## B02

I accept the **asymptotic alternative** for the stated bounded physical
source families. I checked three potentially consequential signs against
[the free spectral resolution](../../../overlap_adjoint_20261205/ward_mass_thermal_signs.md)
and [the physical reflection (8)–(17)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md).
At reflected separation $-s$ the odd time numerator changes sign.
The spatial term keeps its sign. Moving the right $C$ to $C^\dagger$
then gives the two spin multipliers $1\pm i\gamma_4\gamma(v)/\sinh\omega$
of comparison §1. Their eigenvalues are $1\pm|v|/\sinh\omega\ge0$.
The atom cannot sit at $u=1$ for a nonzero spatial mode since
$q=1$ then implies $a\ge2$. For the zero spatial mode the scalar
identity has no cross contact, and the temporal quotient gives $-1$
even at the seam. Finally the odd word reversal cancels the block
Pfaffian sign degree by degree. The internal Wick map must keep the
identity term. With it the reflection congruence gives a map on each
half and the full exterior Gram argument applies.

In the gauge comparison the two trees meet by just one connector.
The spin frames transform at the common root by a global rotation,
so fixing the crossing links at the near cut uses a genuine gauge
symmetry of the integrated singlet. In these variables the coefficient
arrays are separate half functions. The second cut retains the full
Haar projection. For its kernel the simultaneous endpoint rotations
send $X_eY_e^{-1}$ to a conjugate at the initial vertex. Thus
the rotations are unitary for the positive-type Gram kernel of
[the gauge weight](../../../overlap_adjoint_20261205/gauge_weight.md).
Averaging one side inserts an orthogonal projection, preserving positivity.
Holding both cuts fixed could have invalidated the comparison.
Bounded measurable half functions suffice by finite measure and bounded
kernel integration. A function of the other half or of an unsplit crossing
link does not acquire positive support by this argument.

For the actual measure the tree rotations preserve exterior norm, and
the product of the two exterior norms for disjoint halves is exact.
Subtracting the two normalized pairings first at the actual denominator
costs $AE_k/(z-E_0)$. The denominator change costs
$A H_k\|M(1)\|_2 E_0/[z(z-E_0)]$. I checked the rate using
[the central charts §§1–3](../../graded_1212/ward/central_holonomies.md).
There are $9(V-1)$ ordinary Gaussian directions and the constant
chart contributes $g^6 dr/r$. The polynomial energy weight is absorbed
at half action. The adjoint tree-frame minors at the center have the
identity value on every sign choice. Smooth variation costs $r+g|v|$,
whose integral loses exactly the logarithmic enhancement of the pure
normalizer. All noncentral charts together cost $O_N(g^{9V-3})$.
Thus (2)–(3) tend to zero at each fixed box for each finite budget.
Singular sectors enter through minors throughout.

The essential quantifier is that at each inverse spacing there are
only finitely many volumes in the window. For each of them the comparison
controls a whole ball of sources at once, up to $A=e^{N^2}, k=N$ in (3).
Hence the vanishing error can be imposed simultaneously before choosing
any finite test family. This includes the unit ball of the earlier
bounded row norm by its exterior estimate, arbitrarily oscillating link
coefficients of bounded size, both parities, independently smeared words,
scaled clovers and fixed polynomial engineering and subtraction costs.
A fixed finite linear combination still fits eventually. This is a
bound in the actual normalized readings, independent of continuum
reconstruction. It is compatible with exact negative directions at
finite spacing.

## B03

I accept **complete** at this prelimit interface. The original temporal
forms (1)–(19) give the physical involution, signed continuation, all
order signs, extensive bound at zero mass and shift isometries.
For the weighted coefficient version the denominator in the test norm
$(1+\sqrt{S_W}/g)^k$ is invariant under shifts and reflection. The
numerator undergoes an orthogonal coordinate permutation with signs
and the corresponding link shift, so taking the supremum also gives
an isometry. An independent smearing over integer times costs the
absolute sum of its actual weights by the triangle inequality. The
box constants in comparison (2) and joint §2 and the original finite
bound (7) apply before passing to a limit. Positive support is needed
for the reflected lower bound, including after a shift. That bound was
the missing B02-dependent ingredient. No positive finite-spacing
Hamiltonian is inferred.

## B10

I accept **complete** as a structural identification. In particular
I compared the [Wilson review §§1 and 6](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/724a2c5c7779f23ca1ae4438220ff155008e53eb/n1/research/stage35_followup_20261124/compact/wilson_compatibility_independent_review.md)
and the prior overlap audit. Both require the actual positive endpoint,
here supplied by the asymptotic B02 alternative. The all-coefficient
identity itself is independent of the asymptotic budget.

I checked the signs of the mass-one chart and the normalized
[ordered-link block](../../../overlap_adjoint_20261205/uv20_exact_blocking.md).
The shifted positive exponential gives conditional covariance
$-(3C)^{-1}$, its unit integral uses $12V_c$ coordinates, and
$c_{3b}=(1+c_b)/3$ gives $(1-1/b)/2$. The chart inverse instead
adds the mass-one contraction. Keeping these operations separate
preserves the coincident products. Integrating the normalized kernels
backwards recovers the old numerator for each whole marked insertion
and the same denominator. The fixed-coarse variation of the shifted
kernel integrates to zero, leaving the original insertion variation,
inverse Berezin determinant and quadratic term. The global overlap
bracket vanishes by the exact Ginsparg–Wilson identity, with its
Jacobian retained. This verifies the matching of the scale, chiral and
reflection constructions including saturated coefficients, sectors
and the full subtraction cross terms. The auxiliary positive law is
used to prove an inequality on the original side. No other physical
regulator is imported. A product of separately blocked insertions would
not enjoy this identification.

## Limits of this decision

The common choice can be extremely weak and the exhibited continuum
law is free. The interface clauses just checked do not require a matched
interaction scale. The distinct common-trajectory and interacting
continuum requirements remain in force. In particular this review
does not establish B09, logarithmic running positivity, uniformity for
arbitrarily large boxes at fixed cutoff, reflected control of unrestricted
additional inverse powers of $g$, or the construction of future interacting
counterterms. A new family outside the proven source or parameter domains
needs a new estimate before applying these results to it.

Signed, ChatGPT GPT-6 /root/wilson_algebra, 12 December 2026 UTC.
Default completion recommendations for these three overlap gates only.
No custom grade, external human review or formal verification is claimed.
