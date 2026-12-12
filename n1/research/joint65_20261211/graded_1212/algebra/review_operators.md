# Internal scope review of overlap scaling, charges and infrared estimates

Li Botao (李博滔), human operator. ChatGPT GPT-6, /root/algebra,
12 December 2026 UTC. Distinct same-family internal AI review of
[the scaling law](../tangent.md), [operators](../operators.md)
by /root and [the original infrared bounds](../infrared/README.md)
by /root/infrared, issue #305, input
273f9dd0e56da557f47bb04152d118b982e38027. I authored the neighboring
[algebra calculation](README.md). I do not serve as its scientific
reviewer. This is neither independent human refereeing nor formal
verification.

## Microscopic and scaling inputs

I checked the ordered covariance starting with the positive exponent.
It is \(-D^{-1}C^{-1}=D^{-1}C\) on the regular locus. Multiplying
on one side by the finite filter replaces the inverse by
\(D^\dagger\sum_{j<\ell}(1-D^\dagger D)^j\). The other side gives
the same filter by transposition with \(C\), using that the two
normal factors commute. A single unfiltered row cannot saturate
a singular skew matrix when every other row kills its kernel. Thus
the polynomial Pfaffian reading is valid even without invoking index
divisibility in this argument. Uniform fixed-degree approximation
in a common frame works for each fixed filter, before sending the
filter length to infinity. The stems close each finite path. Averaging
the remaining root rotation is essential to apply the local loop law.
Its one-plaquette mean convergence and positivity give uniform
integrability of the squared scaled chord. This pays for exactly
two unbounded gauge lengths under the stated hypothesis. It cannot
by itself pay all higher curvature moments. The specified truncation
and order of limits resolve that issue for the claimed tests.

At trivial links the inverse has only one possible pole. The four
\(\sin k_\mu\) must vanish at a zero and all corners other than the
origin have positive Wilson scalar. Near the origin the inverse has
order \(1/|k|\), integrable in four dimensions. This justifies filter
removal there. For the later dilation I get annulus powers
\(4-1=3\) and \(4+2-2=4\) for the spinor and curvature pairs.
Each difference adds one. The derivative bounds after rescaling
give summable low- and high-frequency tails at positive separation.
The proof concerns mutually separated insertions. In particular one
does not get a bare coincident extension by multiplying the limits.

I also checked the sign of the reflected form independently. At
time difference \(-s<0\) the spinor kernel before reflection is
\((-\gamma_4-i\gamma_jp_j/|p|)C e^{-|p|s}\).
Multiplying on the left by \(C\gamma_4\) gives a positive matrix of
rank two at every nonzero momentum. The electric propagator splits
into the transverse separated term and a longitudinal equal-time
contact, so its reflection oddness gives a positive transverse norm.
The ordered Wick expansion then yields the symmetric and exterior
Gram forms, with the compact singlet average an orthogonal projection.
I accept the resulting positive Hilbert space of these limiting
kernels. Filtered rows can extend across the finite-cutoff reflection
plane. This result does not give a positivity theorem for the original
interacting histories.

## Original infrared bounds

I checked the energy-independent locality input in the original
[marked locality proof](../../../overlap_adjoint_20261205/marked_locality.md),
the [spectral mass product](../../../overlap_adjoint_20261205/spectral_mass.md)
and the use of the earlier zero-background case of the
[index theorem](../../../overlap_adjoint_20261205/nonabelian_center_index.md).
The last theorem is a repository input here. I checked that its
twist is zero, its collar and thermal seam agree and that it gives
the divisibility needed by this application. This is no new audit
of every upstream subdivision argument.

* The eight weighted hops cost at most \(8/4095<1/128\).
  The squared perturbation costs \(26/128+1/16384<1/4\) before
  division by \(256\), so the sign-series majorant \(1024\) and
  the block exponent in (3) hold on the entire support. In the
  polynomial of §2 the degree of \(r\) is at most \(n+1\). The
  primitive has degree at most \(n\) and the constant term has
  no cross block. The hard inverse costs at most \(\pi/s\).
  The soft part retains every zero direction. At the stated angle
  the resulting exponent grows at least as a positive constant
  times \((\log b)^2\) minus a constant. This is an asymptotic
  estimate with very large distance constants.
* The minus contact in (6) follows from differentiating the
  positive exponential and then the ordered product. The
  convolution estimate uses the range of the original separated
  rows before multiplication by \(G\). This is why no localization
  of the sharp spectral projection is presumed. The higher-word
  price (7) is retained. Even chiral multiplicities and the index
  multiple of four imply singular nullity at least four. In (8)
  retaining the largest inverse square minus one in the coefficient
  sum is justified by even multiplicity. This pays square
  integrability at fixed cutoff, with no claimed uniform bound.
* In (9) the signed reflection maps \(U\) to \(U^\theta\) and
  its matrix satisfies \(T(U^\theta)=T(U)^\dagger\). Squaring
  therefore gives multiplication by \(T^\dagger T\). This
  verifies the norm argument on the stated maximal domain.
  Splitting the spectral theorem at \(\tau\) gives the low cost
  \(\sqrt\tau\) and the high cost \(\epsilon/\sqrt\tau\)
  because only the output of the signed form needs approximation.
  Removing the sign before the comparison would not justify this
  estimate. Finite dictionary compression retains the bound.
  Neither construction identifies norms on different boxes.
* The spatial support count with central differences is at most
  \(3b(6b)^3=648 b^4\). Each profile difference costs \(1/b\)
  times its derivative, and the time average supplies another
  \(1/b\). This gives (13) with the stated dimensions. The
  uniform-boundedness argument needs the fixed larger compact
  support for the translated profiles and all four current
  directions, as stipulated. The unconditional result at zero
  mass is the soft reduction. The vanishing from boundedness
  is conditional on that separate estimate.

I ran the isolated infrared checker with Python 3, flags -I -B.
All 18,333 checks passed. They cover the displayed finite
identities, including a singular quartet and the two signs of
the thermal seam test. They do not estimate a gauge integral.

## Operator and geometry review

For the temporal pair kernel, the crude radial power is indeed
\(b^3 T^{-4}\) in the squared norm. A sharper cancellation is necessary
when \(T/\sqrt b\) tends slowly to infinity. The spin projector entering
the matrix product must be the **transpose** of the reflected Gram
matrix. Reversing that sign would fail to annihilate a back-to-back
pair. I obtained the trace \(4|p|(1+n\cdot\widehat q)\) independently
from the electric and magnetic coefficients of a creation wave.
The two transverse polarizations and three colors give a factor six.
After the substitution the apparent singularity is bounded by
\(2|z|^2/|u|\), times rapidly decreasing factors, locally integrable
in three dimensions. The angular factor is
\(24\pi\int_{-1}^1(1-z^2)\,dz=32\pi\).
This verifies the sharp trace threshold (2a), including its strictly
positive coefficient under the profile hypotheses. During review
I contributed an additional individual-polarization observation to
the author. For \(P(n)=1-i\gamma_4\gamma(n)\),
\(P(n)P(m)P(n)=2(1+n\cdot m)P(n)\). Conjugating by a transverse
\(\gamma(e)\) leaves \(P(n)\) invariant. In the limit the angular
weight is even, removing its vector part. The per-spinor result
uses this refinement. My recommendation uses the author's trace
proof and its positive upper bound, independently of that refinement.

For conversion I reproduce the limiting scalar by setting
\(q=p-z/b\). At \(T=b\), the phase argument goes to
\(-\widehat p\cdot z\) and the remaining integral evaluates
\(\chi(u\widehat p)\) against \(h(u)\). A smearing supported beyond
the spatial ball can therefore give zero. The universal case is
\(1/2<\alpha<1\), or \(\alpha=1\) with the specified support condition.
The weighted convolution dominates the kernels before taking any
pointwise limit, so approximation by smooth annular packets applies.
Tensor sums cost at most a finite particle factor on every core
sector. Since the strong convergence holds in every energy graph norm,
one may use one extra input power at each step of the product argument.
This proves more than separate convergence of two factors.

The doubled-domain test is valid. The diagonal number/energy operator
has the stated joint cutoffs as a core. The bounds on the pair part
also apply with one extra energy factor. In the commutator of a
conversion only \(|p|-|q|\) occurs, absorbed by one spatial kernel
power. The bounded resolvent identity for the commutator on the
core extends to the energy/number domain by graph approximation.
The term with the resolvent on both sides of the symmetric matrix
is real. Each remaining factor \(\sqrt{tL}(1+tL)^{-1}\) tends strongly
to zero by the spectral theorem. This justifies the deficiency argument
and mutual adjoints of both closures, beyond the Euclidean spin signs.

The spatial flux at sublinear time width needs the weaker pair bound
on \(S_j\) rather than the temporal cancellation. Dividing by \(b\)
gives \(b^{1/2}/T^2\), which suffices throughout the stated range.
For a boost of hyperbolic cosine \(c\), sine \(d\), in a spatial
direction \(j\), the continued Euclidean-index matrix has entries
\(\Lambda_{4j}=id,\ \Lambda_{j4}=-id\) and the two diagonal entries
\(c\). With \(x_4=-it\), the image of the zero plane has slope
\(-d/c\) and spatial Jacobian \(c\). In the transformed current
the graph component \(cS'_4-id S'_j\) has coefficient
\(c^2-d^2=1\) on the spin transform of \(S_4\) and \(icd-idc=0\)
on that of \(S_j\). The wave gradient bound is uniform at every
fixed finite rapidity in the wedge. This pays the cylinder before
using conservation to move the flux. The boost changes energies
by bounded positive factors, so annular graph approximation and
closure give the stated covariance domains. This check is sensitive
to the time continuation and the electric reflection sign.

I ran my separate finite script from this directory,
`python3 -I -B check_operator_review.py`. It passed 646 equalities
and inequalities. They include the two radial integrals, finite
rational boosts with the tilted current, and direct free-wave
matrix products and angular integrals for (2a). These tests do not
certify a continuum limit.

## Recommendation against the existing acceptance texts

I recommend **default partial only** for these seven adjoint overlap
records. Each has a new operator or quantitative estimate on the stated
limit of actual normalized correlations. No Wilson result is imported.
The limiting free representation and the original signed estimates
have different scopes. They cannot be combined to infer the missing
interacting statement.

| Gate | Accepted supplier | Still required |
|---|---|---|
| F01 | All spinor polarizations of the limiting current have real-time and spatial smearings on a specified dense singlet domain, with energy and number bounds. | The renormalized physical current of E and its full interacting representation. |
| F02 | Strong graph limits, profile independence within the universal class and a sharp obstruction outside it, without a gap. The original signed form has the angle-window reduction. | Bound the remaining massless response and higher cofactors, and remove the radius in the physical interacting domain. |
| F03 | Time commutators and spatial flux tend to zero with the stated rates. The limiting operators intertwine the same time translations. The signed estimate retains the entire lattice divergence. | Renormalized conservation and boundary control on the full hierarchy. The original soft estimate alone is insufficient. |
| F04 | Densely defined adjoint closures of both polarizations and explicit operator domains, including the maximal conversion domains. | Positive physical interacting reconstruction and its adjoints. |
| F05 | Every finite number of legs is allowed. Energy graph convergence and uniform sector bounds control ordered charge words, translations and the stated local operations on a common domain. | The corresponding stability and product limits with the interacting physical algebra. |
| F07 | Both Weyl blocks transform under the continued rotation and boost lifts. The tilted-flux argument passes from the field to the integral, with translation commutators and domain control. | The reconstructed interacting Lorentz group and corresponding physical charges. |
| F10 | The actual limiting Fock vacuum lies in all charge and adjoint domains and is annihilated by conversions, with explicit infrared estimates and energy fixed by the same translation kernels. The original signed section also has a norm test. | The physical interacting sector, its massless soft response and the final F08 normalization. The coefficient four at the literal ultraviolet normalization does not fix the required physical coefficient two. |

These scope recommendations assign no score and require the project's
separate assessment process. No custom grade or completion is recommended.
