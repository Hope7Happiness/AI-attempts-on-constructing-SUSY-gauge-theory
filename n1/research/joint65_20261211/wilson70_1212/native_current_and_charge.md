# Native Wilson current normalization and charge algebra on the signed free scaling sequence

Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
internal research agent `/root/wilson_ward`. Workstream: original
Wilson–Majorana, Issues 134 and 270; bounded suppliers for E09, E11,
F06, F08 and F09. Main input:
`c1b58a6cf1d92f5b176565be6fc568571f6b93ce`.
The independent full-source input is Renko6626's PR 303, reviewed at
`c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76`. This note does not assess
that work as a new result, alter its mass fit, or change any ledger.

## 1. Inputs, statement and exact native conventions

Use the full signed source theorem in
[local_jet_sources.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/local_jet_sources.md),
the original-law estimates in
[signed_tensor_mass_window.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/signed_tensor_mass_window.md)
and [mixed_clover_rosters.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/mixed_clover_rosters.md),
and the actual mass fit in
[fixed_clock_ward.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/fixed_clock_ward.md).
Their separately attributed analytic review is
[continuation_review.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/092be37df94c2c3f7bfec78738516e8c7c595ac2/n1/research/november_d06_rotation_recovery_20261203/continuation_review.md).

The common sequence is

\[
 a=1/n,\qquad N=24\,2^n,\qquad
 0<g\le \exp[-\exp(N^5)],\qquad \beta=4/g^2,
 \qquad \lim_{n\to\infty}n^4m_{\rm WI}=-21/2.
 \tag{1}
\]

The original fit uses two measured Ward channels at physical separation
one; that measurement does not reduce the physical source algebra.
The mass is used here exactly as supplied. The local current below is
the stage-30 current, whose sign must be read from its own definition;
the notation for the fitted current in the mass packet is not a new
normalization condition on this current.

All covariance signs and factors below follow from
[the native Wilson action and Ward identity, (1)–(5), (13), (15), (21)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c1b58a6cf1d92f5b176565be6fc568571f6b93ce/n1/research/stage30_20261124/wilson/ward/current_and_ward.md).
The fermion exponent is **negative**:
\(\exp[-\lambda^T C D_W\lambda/2]\), with the full canonical
Wilson field. In contrast, the previously reviewed overlap calculation
used a positive exponent and a kinetic coefficient one half. Its charge
coefficient cannot be copied to this route.
Write the temporal direction as 4 in this note; it is the temporal
direction denoted 0 in the native source. This relabeling keeps its
antiperiodic seam. The Euclidean Clifford and charge matrices obey

\[
 \gamma_\mu\gamma_\nu+\gamma_\nu\gamma_\mu=2\delta_{\mu\nu},
 \quad C^T=-C,\quad C^2=-1,\quad
 \gamma_\mu^T C=-C\gamma_\mu,\quad
 \gamma^{\rho\sigma}=\tfrac12[\gamma_\rho,\gamma_\sigma].
 \tag{2}
\]

For the curvature, retain the actual four-leaf clover and all six
planes; \(\gamma(F)=\sum_{\rho<\sigma}\gamma^{\rho\sigma}
F_{\rho\sigma}\). The current is the original
\(S_\mu=\sum_i\gamma(F^i)\gamma_\mu\lambda^i\), with physical
factor \(a^{-7/2}/g\). The color index runs through all three adjoint
colors. Throughout this note the unadorned continuum \(F,\lambda,S\)
are the limits with factors \(a^{-2}/g,a^{-3/2},a^{-7/2}/g\),
respectively. Source monomials and their centered covariant derivatives
use the same mass-dependent local Wick prescription as the input.

The parameter in the native lattice Ward identity is
\(\xi_{\rm lattice}=a^{-1/2}\xi_{\rm physical}\), precisely as
in its §5. Thus its gluino variation after rescaling is
\[
 a^{-3/2}\bigl[-g^{-1}\gamma(g a^2 F)
                       a^{-1/2}\xi_{\rm physical}\bigr]
       =-\gamma(F)\xi_{\rm physical}.
\]
The link tangent is \(g a\lambda^T C\gamma_\mu\xi\), to its
native centered endpoint accuracy. Dividing by the canonical link
scale \(g a\) gives the gauge-field variation whose curl is (8).
Also \(\partial^c\xi_{\rm lattice}\) has physical leading factor
\(a^{1/2}\partial\xi\); multiplication by the native current
\(g a^{7/2}S\) gives exactly the volume factor \(g a^4\).
Consequently division of the original Ward identity by \(g\) gives
precisely the normalization used in (7), with the full physical breaking scaled as
\(a^{-9/2}B/g\). On separated tests its sum is controlled as in
§2; no contact limit for that full breaking at collisions is assumed.

**Result.** On (1), every fixed finite, pairwise separated roster of
these original local sources has the native massless free limit.
The limiting current has a spectator-independent transformation
normalization, and both spinor chiralities obey the separated divergence
identity for every fixed finite roster. The resulting positive free
Hilbert representation carries all four current charges on one dense
invariant domain. Their action, local symmetric current contact and
charge algebra are calculated below. With the native reflected adjoint,
the mixed charge coefficient is exactly **2**. Same-chirality brackets
vanish in this free vacuum sector.

This is a supplier on the signed ultraweak sequence. The common
interacting trajectory, arbitrary collision-compatible finite-cutoff
renormalization, and the interacting charge representation remain open.
The result supports at most default partial consideration for the five
named gates, with a distinct scope review. It completes none of them.

## 2. The original source limit and its sign

At identity links the Wilson symbol from the actual hopping terms is

\[
 D_W(m;q)=m+\sum_\mu(1-\cos q_\mu)
                       +i\sum_\mu\gamma_\mu\sin q_\mu.
 \tag{3}
\]

Its zero-mass inverse has leading homogeneous term
\(-i\gamma_\mu q_\mu/|q|^2\); the next constant term is \(1/2\).
The latter gives only a contact before separating centers. Native
negative-exponent Berezin integration gives covariance
\(D_W^{-1}C^{-1}\). Hence the full limiting kernels are

\[
 G(x)=\frac1{4\pi^2|x|^2},\qquad -\Delta G=\delta,
 \qquad
 \langle\lambda^i(x)\lambda^j(y)^T\rangle
       =-\delta^{ij}\gamma_\rho\partial_{x_\rho}G(x-y)C^{-1},
 \tag{4}
\]

and the Maxwell curvature kernel is the double curl of
\(\delta^{ij}\delta_{\mu\nu}G(x-y)\).
This description of the curvature kernel introduces no potential
observable into the original source family.

For completeness, the quantitative input in local_jet_sources.md
controls every fixed difference word at separation between \(rn\)
and \(Hn\). A gluino cross contraction, after engineering rescaling,
has three error bounds with powers \(n^{-2}\), \(n|m|\) and
\(n^{4+h}/N\), for fixed combined derivative order \(h\).
A clover cross contraction has powers \(n^{-2}\),
\(n^{5+h}/N\) and \(n^{4+h}/N^4\). Internal same-mass subtraction
errors have powers \(n^{3+h}/N\) and
\(n^{4+h}(N^{-1}+N^{-4})\). On (1) these are bounded by a
constant for the fixed roster times \(a^2\), eventually. The actual
signed compact comparison contributes at most the roster's engineering
power times
\(\exp(C_{\rm roster}N^4\log N)/\sqrt{\log(1/g)}\), which is
smaller than every inverse power of \(n\). These are the bounds of
the cited input, not new numerical constants or a new gauge law.

Expanding the finite local Wick polynomial and its paths leaves a finite
sum of products of cross kernels and internal subtraction errors.
The input therefore supplies convergence, uniformly on each fixed
compact separated envelope, for the current and each fixed collection
of derivative sources needed below. The original signed Pfaffian
denominator is common to the entire roster. Singular backgrounds are
estimated by undivided minors before normalization. Neither their
source-saturated coefficients nor the harmonic gauge contribution is
removed. The latter is integrated in the comparison law and tends to
zero with its proved volume cost.

For a compact smooth test whose current slot is separated from all other
source centers, move the native centered difference from the current
onto the test by the original seam-compatible summation by parts.
On its compact interior support there is no seam term. The derivative
test has a fixed seminorm, and symmetric-cell quadrature and the centered
difference have errors bounded by a fixed multiple of \(a^2\).
Consequently no factor \(a^{-1}\) is lost by differentiating an error
bound. The continuum current divergence is the limit of this complete
physical source reading.

## 3. Separated identities and transformation normalization

For an ordered Wick word \(O\) at centers distinct from the current,
Clifford multiplication gives

\[
 \partial_\mu S_\mu
 =\tfrac12\sum_i\gamma^{\rho\sigma\mu}
               :(\partial_\mu F^i_{\rho\sigma})\lambda^i:
  -\sum_i\gamma^\nu:(\partial_\mu F^i_{\mu\nu})\lambda^i:
  +\sum_i:\gamma(F^i)\gamma_\mu\partial_\mu\lambda^i:.
 \tag{5}
\]

The first term vanishes by the cyclic curl identity. Pairing the second
with any curvature uses \(-\Delta G=\delta\); its longitudinal
derivatives cancel after taking the other curl. Pairing the last with
a gluino uses (4), giving a delta. All deltas are absent on the separated
test. Every ordered contraction therefore gives

\[
 \partial_\mu\langle S_\mu(x)O\rangle=0.
 \tag{6}
\]

There is no spinor chirality restriction. Finite Wick expansion proves
(6) for arbitrary fixed source degree and derivative order, with a
continuous bound by the compact test seminorm just used. By the exact
native Ward identity, the correspondingly smeared full original breaking
insertion tends to zero on these separated tests. This conclusion uses
the *sum* of all original defect terms; it does not bound their separate
absolute values on an interacting trajectory.

For elementary spectator rows at distinct centers, extend the singularity
in the current variable by derivatives of the locally integrable \(G\).
Near one spectator all other cross kernels are smooth, so this fixes the
simple-current collision unambiguously at the stated scaling degree.
This is an extension of the limiting free kernels; it does not identify
the unrenormalized lattice collision limits. For a smooth compactly
supported commuting spinor \(\xi\), it gives

\[
 -\int(\partial_\mu\xi)^T C\langle S_\mu O\rangle
       =\langle Q_\xi O\rangle,
 \qquad
 Q_\xi\lambda^i=-\gamma(F^i)\xi,
 \tag{7}
\]
\[
 Q_\xi F^i_{rs}
  =\partial_r(\lambda^{iT}C\gamma_s\xi)
     -\partial_s(\lambda^{iT}C\gamma_r\xi).
 \tag{8}
\]

Here \(Q_\xi\) in (7)–(8) denotes the native Ward derivation, as in
the original action. In §§5–7 its positive current integral is denoted
by the same source notation with the operator explicitly stated; its
graded action has the opposite Euclidean ordering sign.
Indeed the spinor contraction is
\(\gamma_\mu\partial_\mu\langle\lambda\lambda^T\rangle
=\delta C^{-1}\). Its contracted factor
\(\xi^T C\gamma(F)C^{-1}\) equals
\(-(\gamma(F)\xi)^T\). The force term gives
\[
 \langle-\partial_\mu F_{\mu\nu}(x)F_{rs}(y)\rangle
  =(\delta_{\nu s}\partial_{y_r}-\delta_{\nu r}\partial_{y_s})
       \delta(x-y).
 \tag{9}
\]
Its derivative acts on the full coefficient containing \(\xi\).
Moving a hit to the \(j\)-th odd row crosses exactly the preceding odd
rows, reproducing the full graded Leibniz signs in (7).

The current coefficient is fixed physically. Allow all constant spin
matrices \(M_{\mu p}\) multiplying the six one-gluino clover channels,
where \(p\) is a curvature plane. The native principal kinetic
coefficient is one, so its one-gluino variation imposes
\[
 \xi^T C J_\mu=\sum_i (Q_\xi\lambda^i)^T C\gamma_\mu\lambda^i
       =\xi^T C S_\mu.                                      \tag{10}
\]
The sign in (10) differs from the positive-exponent overlap formula.
It also follows by probing the actual native gluino equation: with the
equation row on the right,
\(\langle\lambda(x)(D_W\lambda(y))^T\rangle
=\delta_{xy}C^{-1}\), before averaging gauge coefficients.
This is an undivided polynomial identity and remains valid at singular
fields. Additional gluino spectators carry their additional exact
derivative contacts.

To verify uniqueness without assuming a symmetry ansatz for the matrices,
test the divergence difference from (10) against the gauge singlet
\(\sum_i\lambda^i(y)F_q^i(z)\), \(y\ne z\). Its leading
singularity as \(x\to y\) is
\[
 -3\sum_{\mu,p}\langle F_p^1(y)F_q^1(z)\rangle
  (M_{\mu p}-\gamma^p\gamma_\mu)
                  \gamma_\rho\partial_\mu\partial_\rho G(x-y)C^{-1}.
 \tag{11}
\]
The common physical gluino shift removes its entire delta difference.
Freezing the smooth curvature kernel at \(y\) changes a scaled test
of radius \(\epsilon\) by at most a constant times \(\epsilon\):
after moving one derivative to the test, the coefficient difference is
bounded by a constant times \(\epsilon\), while \(\partial G\)
has degree \(-3\). Thus (11) vanishes as a distribution for each
plane combination. On the fourth axis the curvature covariance matrix
on the six planes is diagonal with entries
\(+1/(\pi^2|z-y|^4)\) on spatial planes and
\(-1/(\pi^2|z-y|^4)\) on temporal planes. It is invertible.
The Fourier multiplier of \(\partial_\mu\partial_\rho G\)
away from zero is \(-k_\mu k_\rho/|k|^2\). Taking \(k\) on each
coordinate axis implies
\((M_{\mu p}-\gamma^p\gamma_\mu)\gamma_\mu=0\) without a sum.
Since \(\gamma_\mu^2=1\), all matrices are uniquely fixed.
The same physical current works for every spectator roster.

An identically conserved improvement \(\partial_\nu K_{[\nu\mu]}\)
does not change this conclusion about the divergence and its contacts.
At dimension \(5/2\) there is no independent gauge-singlet polynomial
tensor of the needed kind: a lone differentiated adjoint has zero
color trace. Higher-dimension improvements and interacting mixing still
need their own bounds. No vacuum-energy subtraction fixed (10).

## 4. The positive free representation keeps the native reflection

The original Wilson transfer has positive physical thermal forms in
the interval \(|m|\le1/2592\), which contains (1) eventually.
The limiting positive-time source tests keep a buffer larger than each
fixed stencil. Positivity can be passed to every finite Gram matrix
by the supplied separated limit and, within each local source,
the common Wick prescription. Equivalently its resulting kernels have
the following explicit reflected free construction.

The original Wilson involution is
\(\lambda^*=-C\gamma_4\lambda\), with electric curvature adjoint
minus itself and magnetic curvature adjoint itself. It is read directly
from [the native coherent source and current map, §2](../wilson_1212/README.md).
For spatial momentum \(\mathbf p\ne0\), write \(r=|\mathbf p|\).
The temporal Fourier transform of (4) is
\[
 -\tfrac12\left(\operatorname{sgn}(t)\gamma_4
                    -i\gamma_jp_j/r\right)C e^{-r|t|}.
 \tag{12}
\]
After the negative-time reflection, its one-particle matrix is
\[
 \tfrac12 C(1+i\gamma_4\gamma_jp_j/r)C^\dagger.
 \tag{13}
\]
It is Hermitian, its eigenvalues are zero and one, and its nonzero
rank is two. It defines a nonnegative pairing on all spinor tests.
The Maxwell curl pairing has the two usual positive transverse wave
degrees; its electric longitudinal equal-time term remains a contact
in the Euclidean kernel and has zero separated reflected norm.
Taking the Hilbert completion modulo zero-norm tests constructs the
full free field representation. No original finite source or field
sector has been removed in obtaining this limiting pairing.

Let \(H\) and \(P_j\) be the second-quantized sums of \(r\) and
\(p_j\). Use creation waves with spatial phase \(e^{-i\mathbf p x}\).
Then on time-zero fields
\(\partial_4=-[H,\,\cdot\,]\) and
\(\partial_j=-i[P_j,\,\cdot\,]\).
The common domain consists of finite-particle vectors in every
\((1+H)^k\) domain, including the vacuum, with their color indices
contracted to singlets. It is dense: smooth compact momentum packets
span the one-particle test completion; finite tensor words span the
free space; bounded-energy approximants converge in every fixed
energy norm. At every fixed particle number, the invariant color
tensors are generated by contractions of the Kronecker delta and the
three-color alternating tensor. Their finitely many independent tensor
coefficients can each be approximated in the momentum energy norm;
energy acts on momentum and leaves these invariant tensors unchanged.
Thus the complete singlet words have the corresponding density.

This density is also obtained from the limiting local singlet source
algebra, rather than requiring colored observables in that algebra.
At a fixed particle number the invariant color tensors are generated by
the Kronecker delta and the three-color alternating tensor. Each such
contraction occurs in a local Wick monomial of the admitted jets.
On compact individual momentum annuli, derivatives on its separate legs
supply arbitrary polynomials in the individual momenta. Choose a
Schwartz spacetime test whose Fourier transform is nonzero on the
compact set of total momenta and is supported in a larger bounded
total-energy interval. The field-amplitude matrices span their intrinsic
wave spaces by (13) and the curvature curl. Lift each smooth annular
packet to its smooth ambient tensor coefficients and extend those
coefficients by zero outside slightly larger annuli, still strictly
inside the chosen energy support. Approximate these zero-extended
coefficients by polynomials on the **entire compact individual-energy
ball** permitted by that support. This controls the regions outside
the desired annuli as well. The native spinor waves are bounded, the
curvature waves are bounded by a constant times the square root of
energy, and every energy weight is bounded on this ball; uniform
polynomial approximation therefore controls the weighted square norm.
Symmetrizing and contracting the finite color tensors preserves the
required particle statistics and invariance. The all-creation part has
positive total energy, so the bounded total-energy support controls
every leg and leaves no unbounded polynomial tail. Approximate
the Schwartz test by compact spacetime tests using the Wick energy
bounds in §5. Finally remove the annular restriction in the energy
norm. This proves graph density with the actual local singlet jets.

## 5. Strong current charges and their common domain

Choose smooth compact real-time \(h\) of integral one and smooth compact
spatial \(\chi\) equal to one on the ball of radius
\(\sup\{|t|:t\in\operatorname{supp}h\}\). At \(b\ge1\) use
the **positive** integral of the original limiting current
\[
 Q_{\xi,b}=\int d^3x\,dt\ \chi(x/b)b^{-1}h(t/b)
                   \xi^T C S_4(t,x).                         \tag{14}
\]
Here \(S_4(t,x)=e^{itH}S_4(0,x)e^{-itH}\) uses real time.
The time-zero current retains the analytically continued Euclidean
electric convention, in which \(F_{4j}^*=-F_{4j}\). Thus
\(\partial_4=-[H,\,\cdot\,]\) in §4 is the Euclidean derivative,
whereas differentiating the real-time field in (14) gives
\(\partial_t=i[H,\,\cdot\,]\). No real-time integral is being
identified with backward Euclidean heat evolution on arbitrary vectors.
Every component of the current occurs in (14). The product of its
curvature and gluino has no within-current contraction. All statements
in this section concern the representation just constructed, after (1).
Use the Fourier transforms
\(\widehat\chi(k)=\int e^{-ik\cdot x}\chi(x)\,d^3x\) and
\(\widehat h(\omega)=\int e^{-i\omega t}h(t)\,dt\).
Spatial inverse transforms and each momentum convolution use
\(d^3p/(2\pi)^3\). The two-momentum squared norms in (15) accordingly
carry \((2\pi)^{-6}\), which is included in their bound's constant.

Here are sufficient bounds for the strong limit. A curvature wave has
norm at most \(\sqrt{2r}\); a native gluino wave has norm at most one
by (13). A pair term has kernel
\(b^3\widehat\chi(\pm b(p+q))
\widehat h(\pm b(|p|+|q|))\) times those amplitudes.
Its square, with any fixed energy weight, is bounded by a constant
depending on that weight and the profiles times
\[
 b^6\int d^3p\,d^3q\ |p|
 (1+b|p+q|)^{-6}(1+b|p|)^{-6}\ \le C b^{-1}.      \tag{15}
\]
Use the decay of \(\widehat h\) to absorb the energy weight, then
change variables to \(b(p+q)\) and \(bp\). The two radial integrals
are exactly \(1/30\) and \(1/20\). Tensor insertion and contraction
on sectors with at most \(n\) particles cost at most \(n+2\), so
both pair terms vanish in every fixed energy norm.

The conversion kernel instead has
\[
 M(p,q)b^3\widehat\chi(b(p-q))
                   \widehat h(-b(|p|-|q|)),\qquad
 \|M(p,q)\|\le C(\sqrt{|p|}+\sqrt{|q|}).          \tag{16}
\]
After putting energy order \(s\) on the output and order \(s+1/2\)
on the input, the Schur integrals are bounded uniformly by the
integrable convolution \(C_s b^3(1+b|p-q|)^{-5}\).
For a packet supported on a compact momentum annulus, let
\(z=b(p-q)\). Translation continuity and dominated convergence give
the limiting multiplier
\[
 M(p,p)\int\frac{d^3z}{(2\pi)^3}
     \widehat\chi(z)\widehat h(-\widehat p\cdot z)
 =M(p,p)\int h(u)\chi(u\widehat p)\,du=M(p,p).       \tag{17}
\]
The support condition is what makes the last equality true.
The Schur bound extends the limit to every vector on the common domain.
Spectator energies obey
\((1+w+z)/(1+u+z)\le\max(1,(1+w)/(1+u))\) for \(z\ge0\),
so the same proof extends to finite tensor sectors. The graded sum over
the converted leg has bound \(C\sqrt n\,\|H^{1/2}\psi\|\)
for the limiting operator on its \(n\)-particle sector. Thus the
limits preserve the common domain and annihilate the vacuum.

Every finite product of charges and their reflected partners converges
there as well. For two factors use
\(X_bY_b-XY=X_b(Y_b-Y)+(X_b-X)Y\), the uniform bound with one more
input energy order, and the established strong convergence. Induction
handles any fixed number of factors. A spacetime-smeared Wick monomial
with a fixed number of derivatives preserves this domain: its kernel
has arbitrarily rapid decay in the total energy difference and at most
a fixed polynomial in individual energies, with worst individual
infrared wave \(r^{-1/2}\). Three-dimensional radial measure makes
that wave square integrable. Taking sufficiently many input energy
powers and Fourier integrations by parts makes each finite-sector
kernel square integrable, including all spectator energy weights.
The same proof applies after a charge differentiates any leg.

For adjoints the native reflection gives
\(S_4^*=C\gamma_4 S_4\), and hence
\[
 Q_\xi^*=Q_{-C\gamma_4\overline\xi}.                \tag{18}
\]
The equalities are first forms on the common core. They also identify
the closed adjoint pair: on each finite-particle sector the limiting
operator is a finite matrix multiplier in the momenta, with the
Hermitian combinations pointwise Hermitian. Its maximal multiplication
operator is closed and self-adjoint for those combinations. Smooth
bounded-energy packets are a graph core by dominated convergence.
The direct sum over particle number proves the closed statement.

## 6. Physical generator action and the local stress contact

The left-minus-right jumps of the native covariance (12) and of the
Maxwell kernel give
\[
 \{\lambda^i(x),\lambda^j(y)^T\}
      =-\delta^{ij}C\gamma_4\delta^3(x-y),
 \tag{19}
\]
\[
 [F^i_{4l}(x),F^j_{rs}(y)]
 =\delta^{ij}(\delta_{ls}\partial_{y_r}
                    -\delta_{lr}\partial_{y_s})\delta^3(x-y),
 \quad r,s\text{ spatial}.
 \tag{20}
\]
Magnetic-magnetic and electric-electric equal-time brackets vanish.
Equation (20) is written on curvatures themselves; gradient terms cancel
between its two derivatives. These are operator identities because the
elementary fields are linear creation and annihilation operators.

Substituting (19)–(20) into the current integral, initially on compact
momentum packets, gives
\[
 \{Q_\xi,\lambda^i\}=+\gamma(F^i)\xi,
 \qquad
 [Q_\xi,F^i_{rs}]
   =-\partial_r(\lambda^{iT}C\gamma_s\xi)
        +\partial_s(\lambda^{iT}C\gamma_r\xi).           \tag{21}
\]
The spatial version follows directly from (20). The electric version
uses the magnetic-current terms and the full Dirac equation
\(\gamma_\mu\partial_\mu\lambda=0\) for the creation and
annihilation waves, with no time-ordered equation contact suppressed.
The sign is the negative of (7)–(8): the positive current integral has
earlier operator on the left, whereas the outward Euclidean Ward
surface has later-minus-earlier ordering. All finite generated Wick
products acquire the exact graded Leibniz signs by (19) and the domain
bounds of §5. The color-singlet algebra is preserved.

For commuting spinors \(\xi,\eta\), put
\(v_\rho=\xi^T C\gamma_\rho\eta\), as in the existing current
algebra sources. The local symmetric current contact on the common
operator domain is
\[
\begin{aligned}
 &\tfrac12\bigl(\{Q_\xi,\eta^T C S_\mu\}
                    +\{Q_\eta,\xi^T C S_\mu\}\bigr)\\
 &=2\sum_{\nu,i}v_\nu:
  \left(\sum_\rho F^i_{\mu\rho}F^i_{\nu\rho}
       -\tfrac14\delta_{\mu\nu}
                      \sum_{\alpha,\beta}F^i_{\alpha\beta}F^i_{\alpha\beta}
  \right):
   +\sum_{\rho,i}v_\rho:
                   \lambda^{iT}C\gamma_\mu\partial_\rho\lambda^i:.
 \tag{22}
\end{aligned}
\]

To verify every coefficient, the bosonic term of (21) is now
\(+\eta^T C\gamma(F)\gamma_\mu\gamma(F)\xi\).
The exact Clifford identity
\[
 \gamma(F)\gamma_\mu\gamma(F)
 =2\sum_\nu\gamma_\nu
   \left(\sum_\rho F_{\mu\rho}F_{\nu\rho}
          -\tfrac14\delta_{\mu\nu}\sum_{\alpha,\beta}F_{\alpha\beta}^2
   \right)
 \tag{23}
\]
gives its factor 2. It follows by evaluating on the two oriented real
two-plane blocks of an antisymmetric form and polarizing; it is a
polynomial identity in all six curvature entries. For the fermionic
term use
\[
 \sum_\sigma\gamma_\sigma(\xi\eta^T+\eta\xi^T)C\gamma_\sigma
      =-\gamma(v).                                         \tag{24}
\]
The symmetric dyad times \(C\) has vector part \(\gamma(v)/2\)
and bivector part; conjugation summed over four gamma matrices multiplies
the vector part by \(-2\) and the bivector part by zero. The term from
varying \(F\) in (21) is therefore
\[
 -\tfrac12\sum_{\rho,\sigma}
 :(\partial_\rho\lambda)^T C\gamma_\sigma
   (\xi\eta^T+\eta\xi^T)C\gamma^{\rho\sigma}\gamma_\mu\lambda:
 =\sum_\rho v_\rho:\lambda^T C\gamma_\mu\partial_\rho\lambda:.
 \tag{25}
\]
For the last equality use (24),
\(\gamma(v)\gamma_\rho=2v_\rho-\gamma_\rho\gamma(v)\),
the on-shell Dirac equation, symmetry of \(C\gamma_\mu\), and
one odd interchange. Thus (22) retains the native fermionic stress
coefficient as well as the bosonic coefficient.

## 7. The operator algebra, its coefficient and absence of a scalar

Apply (21) twice and use the graded Jacobi identity. On a curvature it
gives the exterior derivative of
\(+2v_\alpha F_{\alpha r}\); the cyclic curl identity makes this
\(+2v_\alpha\partial_\alpha F_{rs}\). On a gluino the complete
off-shell Clifford calculation is
\[
\begin{aligned}
 &-\sum_{\rho,\sigma}\gamma^{\rho\sigma}
       (\xi\eta^T+\eta\xi^T)C\gamma_\sigma\partial_\rho\lambda\\
 &=2\sum_\rho v_\rho\partial_\rho\lambda
   -[\gamma(v)-(\xi\eta^T+\eta\xi^T)C]
                              \gamma_\rho\partial_\rho\lambda.
 \tag{26}
\end{aligned}
\]
The last term vanishes on the same free operator waves; the contact
formulas (7) and (9) retain it whenever it is needed in Euclidean
time-ordered insertions. Since the same physical translations satisfy
the relations stated in §4, the difference
\[
 \{Q_\xi,Q_\eta\}
      +2\left(v_4H+i\sum_{j=1}^3v_jP_j\right)                \tag{27}
\]
commutes with all the elementary curvature and spinor fields.
Both terms annihilate the vacuum by the conversion form (17).
It follows that (27) is zero on every finite source word on the vacuum.
Those words are graph dense on each finite-particle sector: curvature
tests span its two physical wave degrees, spinor tests span the
nonzero rank-two space of (13), and products span finite tensor packets.
The two-charge bound from §5 costs only one energy order, so the
identity extends to the entire common domain. The complete invariant
color tensors and their independently dense momentum coefficients give
the singlet density established in §4, including both fermion parities.
There is no undetermined scalar on an odd or even component.

Thus the native result, with its full sign, is
\[
 \boxed{\displaystyle
 \{Q_\xi,Q_\eta\}
       =-2\left(v_4H+i\sum_{j=1}^3v_jP_j\right).}
 \tag{28}
\]
For the reflected polarization \(\eta=-C\gamma_4\overline\xi\),
one has \(v_4=-\xi^T\overline\xi\). In the Weyl frame of
the exact checker, \(iC\gamma_jC\gamma_4\) has upper block
\(-\sigma_j^T\) and lower block \(+\sigma_j^T\).
The upper mixed matrix is therefore
\[
 \boxed{\displaystyle
 2\left(\mathbf1 H-\sum_j\sigma_j^T P_j\right),}
 \tag{29}
\]
with the opposite spatial sign in the lower block. At unit spinor
length its Hamiltonian coefficient is exactly 2. This coefficient was
fixed by the native kinetic action, reflection and the local contact
(22), not by a redefinition of the current or the vacuum energy.

For equal chiralities \(v_\rho=0\), so both (22) and (28) vanish.
There is no gauge-gradient term because the derivation was performed on
curvatures, with the cyclic curl identity used explicitly. Global color
generators annihilate the singlet domain. The sector here consists of
normalizable free wave packets on \(\mathbb R^3\), with no imposed
wall, string or flux data at infinity. Any extra surface operator
commuting with the generating fields would annihilate the vacuum and
the graph-dense source words, hence be zero on this common domain.
This argument does not assert its absence in sectors with different
boundary data.

## 8. Acceptance boundary and reproducibility

| Gate | New native supplier | Still required for completion |
|---|---|---|
| E09 | One current with physical coefficient one in the native kinetic convention; unique spectator-independent separated transformation contact on the same signed free source sequence | Common interacting current mixing and convergence with the full physical hierarchy, including compatible collisions |
| E11 | Both chiralities, every fixed finite separated local jet roster, original full signed source integrals and quantitative limit passage | The corresponding bound and limit exchanges on the coupled interacting trajectory |
| F06 | Actual graded charge action on free curvature/gluino generators and their smeared Wick algebra on one Hilbert domain | Its identification on the interacting renormalized observable algebra |
| F08 | Native coefficient 2 from the local current contact; same reconstructed translations; no scalar remainder on the whole free domain | Interacting current-current matching and charge algebra on the target common domain |
| F09 | Same-chirality brackets vanish on the full free vacuum domain, with color and boundary terms treated | The target interacting vacuum sector and every additional surface sector claimed |

The newly derived statements are the native current normalization,
Ward consequences and common-domain charge algebra. PR 303 supplies
the prior original signed source-limit theorem. The overlap packet
[operators.md](../graded_1212/operators.md) and
[algebra/README.md](../graded_1212/algebra/README.md) provide a useful
comparison of the generic wave estimates, but their exponent, reflected
adjoint and coefficient four have not been transferred to the native
Wilson integral. Every native sign was recalculated above.

Run `python3 -I -B n1/research/joint65_20261211/wilson70_1212/check_native_current_and_charge.py`.
The checker evaluates exact finite Clifford, covariance, reflection,
contact, curvature and source-polynomial identities. These checks
support the calculations they execute; the source limit and Hilbert
domain conclusions require the analytic proof and separate review.
No physical Haar quadrature, interacting reconstruction or complete
milestone is claimed by a passing checker.
