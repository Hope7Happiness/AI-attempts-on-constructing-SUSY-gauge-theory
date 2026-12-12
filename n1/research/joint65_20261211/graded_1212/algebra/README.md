# The charge action, stress contact and both anticommutators in the ultraviolet limit

Li Botao (李博滔), human operator. ChatGPT GPT-6, internal author
`/root/algebra`. 12 December 2026 UTC. Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
task `overlap-adjoint-20261205`, adjoint overlap F06, F08 and F09.
Input main `273f9dd0e56da557f47bb04152d118b982e38027`.
The missing step addressed here is an operator calculation of the local
action and the scalar, gauge and surface remainders on a common dense domain.

## 1. Which operators and which limit

Use the [joint scaling law](../tangent.md) and the
[operator construction](../operators.md) of this packet. The calculation
is on the reconstructed **free ultraviolet** Hilbert space of that limit.
The order of limits and the specified fermion tests matter. It does not
establish the corresponding result in the sought interacting theory at
fixed nonzero physical distances or identify unfiltered massless
correlations with the filtered ones. It does give an operator test of
the coefficient, stronger than a comparison of vacuum expectations of
one Wilson loop. The [separate unfiltered limit](../ward/central_holonomies.md)
takes the coupling to zero at fixed thermal torus first, then removes
the torus. It gives the same free lattice input before the observation
scale is sent to infinity. Hence the calculation also applies in that
order to the unfiltered current. It does not exchange these limits.
No ground energy or current is adjusted in the calculation.

The literal half overlap comes from the November chiral source,
[WilsonFrame.overlap and gw, lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63).
Its definition has a factor \(1/2\), including at a zero of the
physical operator. We use the full operator, with no chiral-column
restriction. The sign and coefficients below use the positive Majorana
exponent and [the original current and variations (1), (7), (11), (12), (19)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md).
The gauge covariance here is the curl of the unit edge covariance
in [the normalized Wilson loop law (1)](../../../overlap_adjoint_20261205/running_local_wilson_law.md).
Indeed the basis there is \(-i\sigma_a=2T_a\) and \(g=2/\sqrt{\beta}\),
so the linear curvature in that law is exactly the limit of the
clover component \(F^a/g\) in the current. Below \(F^a\) denotes this
limiting curvature with its engineering power of length restored.
The gauge, gluino and current dimensions are \(1,3/2,7/2\) for the
potential, spinor and current, respectively. The color sum is over
the three components even when the index is suppressed.

Write \(Q_\xi\) for the limit of the **positive** spatial integral of
\(\xi^T C S_4\) with the time averaging and spatial profiles of
[the construction](../operators.md), restricted to universal profiles.
Use \(1/2<\alpha<1\) or \(\alpha=1\) with \(\chi\) equal to one
on the ball of radius \(\sup_{u\in\operatorname{supp}h}|u|\). Use all four complex spin components
and commuting polarizations \(\xi,\eta\). The components are paired by
the [original reflected adjoint (10)–(11)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md).
Positive Euclidean time translates a ket by \(e^{-tH}\), and the
negative-time operator stands on the left. Use creation waves with
spatial factor \(e^{-i\mathbf p\cdot\mathbf x}\). Thus on fields
\(\partial_4=-[H,\,\cdot\,]\) and \(\partial_j=-i[P_j,\,\cdot\,]\),
where \(H\) and \(P_j\) are the reconstructed sums of \(|\mathbf p|\)
and \(p_j\). These relations are statements at the time-zero boundary
or their real-time continuations. No unbounded backwards heat
evolution on arbitrary smooth-energy vectors is used.

Calculations may first be made on the auxiliary colored free space.
Use finite particle vectors with every power of \(1+H\) square
integrable, including the vacuum. In the physical space take its
color singlets. The color-invariant contraction of fields and the
charges preserve this subspace. Gauge potentials in the proof are
transverse coordinatizations of the two Maxwell polarizations. They
are used to calculate on curvature observables. There is no gauge
choice or mode removal in the original lattice integral.

## 2. From the actual current to graded commutators

In spatial Fourier variables let \(r=|\mathbf p|>0\). The transverse
projector is \(P^\perp_{ij}=\delta_{ij}-p_i p_j/r^2\). The separated
covariance of the transverse potential is
\(P^\perp_{ij}e^{-r|t|}/(2r)\) at Euclidean difference \(t=x_4-y_4\).
This follows by taking a transverse potential for the spatial curl.
For the time-space curvature it gives \(F_{4i}=\partial_4 A_i\) on
the reconstructed space. To check the longitudinal remainder directly,
the four-dimensional Fourier multiplier of the electric covariance is
\[
 \frac{p_4^2\delta_{ij}+p_i p_j}{p_4^2+r^2}
   =\frac{p_4^2 P^\perp_{ij}}{p_4^2+r^2}+\frac{p_i p_j}{r^2}.
\]
The last term is an equal-time contact. The corresponding electric
longitudinal part has zero separated magnetic pairing and zero
reflected one-particle norm for strictly positive times. This is why
it supplies no independent canonical variable. The contact remains in
the Euclidean distribution.

For the gluino the Fourier multiplier is
\(-2i\gamma_\rho p_\rho C/(p_4^2+r^2)\). Inverting in the time
variable gives
\[
 \left(\operatorname{sgn}(t)\gamma_4
      -i\sum_{j=1}^3\gamma_j p_j/r\right)C e^{-r|t|}.
\]
The left-minus-right jumps, with the odd exchange sign for the
gluino, therefore give the following equal-time brackets at each
color. The displayed right sides are spatial multipliers, with
\(\delta^{ab}\) between colors.
\[
\begin{aligned}
 [F_{4i},A_j]&=(1/2-(-1/2))P^\perp_{ij}=P^\perp_{ij},\\
 [A_i,A_j]&=[F_{4i},F_{4j}]=0,\\
 \{\lambda,\lambda^T\}&=(-\gamma_4 C)-(\gamma_4 C)
      =-2\gamma_4 C=2C\gamma_4 .
\end{aligned}                                                     \tag{1}
\]
These are operator identities. The fields are linear creation and
annihilation operators, so each graded bracket is scalar and its vacuum
reading determines it. The one-sided limits here are taken on the
separated covariances before collision. A time-ordered delta term is
not a second canonical commutator.

We give the justification for using the integrated current at time
zero in (1). First take finite sums of smooth colored wave packets with
individual momenta compactly supported away from zero. In matrix
elements the normal ordered current is a sum of products of such
wave packets, so the equal-time spatial integral exists. Its pair
terms vanish. In fact the source-free Maxwell and Dirac equations give
\[
 \partial_\mu S_\mu
 =\tfrac12\gamma^{\rho\sigma\mu}:(\partial_\mu F_{\rho\sigma})\lambda:
   -\gamma^\nu:(\partial_\mu F_{\mu\nu})\lambda:
   +:\gamma(F)\gamma_\mu\partial_\mu\lambda:=0 .
\]
The first term uses the cyclic Bianchi identity. In the spatial integral
a pair has opposite spatial momenta and time frequency of magnitude
\(2r\), so its coefficient times \(2r\) vanishes. Equivalently integrate
the divergence between packets and use the rapid spatial decay at
each fixed time. The coefficient is smooth off zero on polarization
charts, and the limiting kernels in the operator construction carry
no measure at zero. The surviving conversion term has equal momenta
and zero frequency. It is the same multiplication kernel as in the
limit of the smeared charges because the multiplier in
[the construction, §2](../operators.md) equals one. For \(\alpha<1\)
this is \(\chi(0)\widehat h(0)=1\), and for \(\alpha=1\) this uses
\(\int h(u)\chi(u\widehat p)\,du=1\) in every direction. A unit
time integral and the value at the spatial origin alone would not
suffice in the latter case. This identifies the equal-time integral
as a form on these packets. It does not require the vector norm of a
sharp-time localized quadratic product.

For this calculation one can initially smear the elementary external
fields with the same momentum restrictions. Commuting one field through
the spatial integral is then a finite sum of packet pairings by (1).
The surviving conversion multiplier is bounded by a fixed spin constant
times \(\sqrt r\), from the bosonic curvature amplitude \(\sqrt r\)
and the bounded gluino amplitude. On the \(n\)-particle sector the
sum is bounded in norm by that constant times
\(\sqrt n\,\|H^{1/2}\psi\|\), using
\((\sum_\ell\sqrt{r_\ell})^2\le n\sum_\ell r_\ell\).
It commutes with \(H\) and \(P_j\). The one-particle wave functions for
Schwartz spatial smears of \(A,\lambda,F\) have every energy moment,
with worst small-\(r\) behavior \(r^{-1/2}\), square integrable in
three dimensions. On sectors up to \(n\), an elementary creation or
annihilation with packet \(f\) is bounded in the energy norm of order
\(k\) by
\(\sqrt{n+1}\|(1+r)^k f\|_2\|(1+H)^k\psi\|\) for each part. This follows
from \(1+x+y\le(1+x)(1+y)\) and symmetrization or contraction.
Approximating in these norms extends the calculation to the whole
stated core and all Schwartz smears.

In \(\gamma(F)\gamma_4\) the electric term is
\(\sum_i\gamma_4\gamma_i\gamma_4 F_{4i}=-\sum_i\gamma_i F_{4i}\).
The two actions from (1) are
\[
\begin{aligned}
 [Q_\xi,A_i]&=-\sum_j P^\perp_{ij}\xi^T C\gamma_j\lambda,\\
 \{Q_\xi,\lambda\}^T
 &=\xi^T C\gamma(F)\gamma_4(-2\gamma_4 C)
   =-2\xi^T C\gamma(F) C,\\
 \{Q_\xi,\lambda\}&=-2 C\gamma(F)^T C\xi=-2\gamma(F)\xi .
\end{aligned}                                                     \tag{2}
\]
Here \(C^T=-C,\ C^2=-1,\ \gamma(F)^T C=-C\gamma(F)\).
A spatial curl eliminates the gradient. For the electric equation
put \(L_\mu=\xi^T C\gamma_\mu\lambda\). The Dirac equation gives
\(\sum_j\partial_j L_j=-\partial_4 L_4\), hence
\(\sum_j\partial_j\partial_4 L_j=-\partial_4^2 L_4=\Delta_{\rm space}L_4\).
It follows that \((P^\perp\partial_4 L)_i=\partial_4 L_i-\partial_i L_4\).
Time independence of \(Q_\xi\) then gives the single formula
\[
 [Q_\xi,F_{\rho\sigma}]
 =-\xi^T C(\gamma_\sigma\partial_\rho-\gamma_\rho\partial_\sigma)\lambda .
                                                                    \tag{3}
\]
Thus the graded action is minus the linearization of the Ward
variation (11) on the original fields. Indeed the two link endpoints
supply \(g/2+g/2=g\), and the clover shift supplies \(2F/g\). In the
Euclidean Ward identity a box containing the varied field gives
the later current minus the earlier one. With the earlier operator
on the left that is **minus** the graded commutator. This explains
the sign without adjusting the current. In particular the jump
computation agrees independently with the [distributional contact
calculation, §4, (7)](../ward/README.md) when the parameter is
constant near the insertion. A parameter derivative contributes to a
local curl contact there. It is absent for the global charge here.

## 3. Generated operators and the two-current contact

The graded product rule on the invariant core supplies the sign
\((-1)^{\sum_{j<i}|O_j|}\) at the \(i\)-th factor of a field word.
It also holds for spacetime-smeared Wick polynomials with any fixed
number of derivatives. Here is a direct domain argument. Use real
time for the test functions, with Euclidean derivatives continued as
above. In a term with \(k\) incoming and \(l\) outgoing variables,
write \(u,w\) for their respective total energies. The kernel of the
smeared Wick monomial, for each choice of external species, is bounded
for every integer \(M>0\) by
\[
 C_M(1+|w-u|)^{-M}
 \prod_{\text{all legs }j}(1+r_j)^d(1+r_j^{-1/2}) .
\]
The exponent \(d\) can be taken as two plus the total derivative order.
This follows by Fourier transformation of the test in time and the
individual wave amplitudes above. The same estimate holds with \(d\)
increased by one after a charge acts on a leg. Multiply by
\((1+w)^s/(1+u)^b\), \(s\ge0\), and use
\(1+w\le(1+u)(1+|w-u|)\). For
\(L=(k+l)(d+3)+s+2\), choose \(M,b\ge L+s\).
The resulting kernel is square integrable. Indeed it is bounded by
\(C(1+w+u)^{-L}\prod_j(1+r_j)^d(1+r_j^{-1/2})\), since
\(1+w+u\le 2(1+u)(1+|w-u|)\).
For \(k+l>0\), split that power equally over the legs and use
\(r_j^2\,dr_j\) for the radial integral. The zero-leg case is scalar.
Extra untouched spectator energies cancel against input weights by
\((1+w+z)/(1+u+z)\le\max(1,(1+w)/(1+u))\) for \(z\ge0\).
Equivalently one may bound the weight with spectators directly by
\((1+|w-u|)^s/(1+u)^{b-s}\).
Symmetrization and the finite sector combinatorial factors are bounded.
This proves preservation of the core and passage from cutoffs on the
individual wave packets by weighted square-integrability. The charge
converts creators to creators and annihilators to annihilators. Hence
the graded operation differentiates the Wick product with no extra
vacuum contraction. This argument treats products on the Hilbert
domain. It does not eliminate contact distributions in time-ordered
Euclidean source formulas.

Use \(v_\rho=\xi^T C\gamma_\rho\eta\) as in
[the mixed ghost calculation](../../../overlap_adjoint_20261205/mixed_ghost_spatial_plaquette_translation.md),
and write \(\gamma(v)=\sum_\rho v_\rho\gamma_\rho\).
The symmetric local anticommutator computed on that domain is
\[
\begin{aligned}
 &\tfrac12\left(\{Q_\xi,\eta^T C S_\mu\}
                  +\{Q_\eta,\xi^T C S_\mu\}\right)\\
 &= -4\sum_{\nu,a}v_\nu:
 \left(\sum_\rho F^a_{\mu\rho}F^a_{\nu\rho}
 -\tfrac14\delta_{\mu\nu}\sum_{\alpha,\beta}F^a_{\alpha\beta}F^a_{\alpha\beta}\right):
  +\sum_{\rho,a}v_\rho:\lambda^{aT}C\gamma_\mu\partial_\rho\lambda^a: .
\end{aligned}                                                       \tag{4}
\]
This is an operator-valued distribution identity. The stress term uses
the actual canonical fermionic derivative in the Ward current. No
symmetric-improvement choice for it is needed to determine the integrated
answer.

For the bosonic term, (2) gives
\(-2\eta^T C\gamma(F)\gamma_\mu\gamma(F)\xi\).
To evaluate it choose an oriented orthogonal basis in which
\(F_{12}=f,\ F_{34}=h\) are the only independent nonzero entries.
For \(\mu=1,2\), the \(12\) blade anticommutes with \(\gamma_\mu\),
the \(34\) blade commutes and both blades square to \(-1\).
The cross terms cancel because the blades commute. This gives
\((f^2-h^2)\gamma_\mu\), and for \(\mu=3,4\) it gives
\((h^2-f^2)\gamma_\mu\). Rotating back yields
\[
 \gamma(F)\gamma_\mu\gamma(F)
 =2\sum_\nu\gamma_\nu\left(
 \sum_\rho F_{\mu\rho}F_{\nu\rho}
 -\tfrac14\delta_{\mu\nu}\sum_{\alpha,\beta}F_{\alpha\beta}^2\right).
\]
This polynomial identity transfers by polarization to Wick products.

For the two spinors use the matrix \((\xi\eta^T+\eta\xi^T)C\).
Its Clifford contraction is
\[
 \sum_\sigma\gamma_\sigma(\xi\eta^T+\eta\xi^T)C\gamma_\sigma
 =-\gamma(v).                                                      \tag{5}
\]
Indeed a symmetric dyad times \(C\) belongs to the ten-dimensional
space \(X^TC=-CX\), with trace-orthogonal basis of four vectors and
six bivectors. Its trace against \(\gamma_\rho\) is \(2v_\rho\), so
its vector part is \(\gamma(v)/2\). Conjugation summed over the four
gamma matrices gives \(-2\) on vectors and zero on bivectors (two
commuting and two anticommuting axes). Equation (3) therefore supplies
the following part of the left side of (4), per color:
\[
\begin{aligned}
 &-\tfrac12\sum_{\rho,\sigma}
  :(\partial_\rho\lambda)^T C\gamma_\sigma
  (\xi\eta^T+\eta\xi^T)C\gamma^{\rho\sigma}\gamma_\mu\lambda:\\
 &=-\tfrac12\sum_\rho
  :(\partial_\rho\lambda)^T C
  [\gamma_\rho(\xi\eta^T+\eta\xi^T)C+\gamma(v)\gamma_\rho]
       \gamma_\mu\lambda:\\
 &=-\sum_\rho v_\rho:(\partial_\rho\lambda)^T C\gamma_\mu\lambda:
   =\sum_\rho v_\rho:\lambda^T C\gamma_\mu\partial_\rho\lambda: .
\end{aligned}
\]
The first equality uses
\(\gamma^{\rho\sigma}=\delta_{\rho\sigma}-\gamma_\sigma\gamma_\rho\).
The second uses \(\gamma(v)\gamma_\rho=2v_\rho-\gamma_\rho\gamma(v)\)
and \(\sum_\rho(\partial_\rho\lambda)^T C\gamma_\rho=0\). The last uses
the symmetry of \(C\gamma_\mu\) and odd exchange. The Dirac equation
here holds on the free *on-shell* creation and annihilation amplitudes.
It would be incorrect to apply it without the gluino-equation contacts
to time-ordered insertions on the original lattice.

In particular the local symmetric same-chirality expression vanishes
already in (4). For mixed chirality the temporal integral has a
bosonic contribution \(4v_4\) times half the magnetic square minus
half the Euclidean electric square, in agreement with the reflected
electric adjoint. The full normalization, including the fermionic part,
can be tested without any energy-density convention as follows.

## 4. From the contact algebra to all vectors on the domain

The graded Jacobi identity with two odd operators gives an ordinary
commutator of their anticommutator. Applying (2) twice to the potential,
before taking a spatial curl, gives the transverse projection of
\[
 2(\gamma(F)\xi)^T C\gamma_i\eta+
 2(\gamma(F)\eta)^T C\gamma_i\xi
 =-2\xi^T C[\gamma(F),\gamma_i]\eta
 =-4\sum_\rho v_\rho F_{\rho i}.
\]
For transverse \(A\), \(P^\perp_{ij}F_{\rho j}=\partial_\rho A_i\).
Equivalently, on all curvature components including the electric ones,
the derivative of the last expression gives
\[
 -4\sum_\alpha v_\alpha
  (\partial_\rho F_{\alpha\sigma}-\partial_\sigma F_{\alpha\rho})
 =-4\sum_\alpha v_\alpha\partial_\alpha F_{\rho\sigma}.
\]
This explicitly removes the potential gradient from the physical
action. For the gluino the two compositions of (2)–(3) instead give
\[
\begin{aligned}
 &2\sum_{\rho,\sigma}\gamma^{\rho\sigma}
       (\xi\eta^T+\eta\xi^T)C\gamma_\sigma\partial_\rho\lambda\\
 &=2\sum_\rho[-\gamma_\rho\gamma(v)
            -(\xi\eta^T+\eta\xi^T)C\gamma_\rho]\partial_\rho\lambda\\
 &=-4\sum_\rho v_\rho\partial_\rho\lambda
   +2[\gamma(v)-(\xi\eta^T+\eta\xi^T)C]
                          \sum_\rho\gamma_\rho\partial_\rho\lambda .
\end{aligned}
\]
This time (5) is used with
\(\gamma^{\rho\sigma}=\gamma_\rho\gamma_\sigma-\delta_{\rho\sigma}\).
The last term vanishes in the same operator sense as in (4).

Consequently the difference
\[
 \{Q_\xi,Q_\eta\}
       -4\left(v_4 H+i\sum_{j=1}^3 v_jP_j\right)                   \tag{6}
\]
commutes with all elementary curvature and spinor fields. Each term
annihilates the vacuum by the conversion-kernel formula and the
reconstructed translation representation. Thus (6) vanishes on all
words on that vector. These vectors are graph dense at each finite
particle number. To see this first localize individual momenta to
compact annuli. Positive-frequency curvature modes span the transverse
space because a spatial curl on transverse amplitudes has square
\(r^2\). The spinor generator rows span the one-particle spin space by
the reflected two-point construction. Smooth packets on charts in
these ranges are obtained by the corresponding smooth rank-two
projections away from zero. Products and Wick subtraction give dense
tensor packets on every compact annulus with bounded total energy.
Truncation of the low and high tails converges in every fixed energy
norm. The estimate following (1) bounds the two-charge product there
by a constant depending on particle number times the energy norm of
order one. This proves the identity on the entire common domain.

Averaging these approximants over the compact color group commutes
with all energy weights and charges. Hence the same proof works on
the singlet domain, including words containing gluinos. In particular
the result does not derive a scalar in one parity sector and leave it
arbitrary in another. The spatial gradient above is a free gauge
transformation. Constant color rotations annihilate the averaged
states as well. The vacuum sector used here is generated by ordinary
Fock wave packets on \(\mathbb R^3\), with no non-normalizable boundary
data, interface or fixed flux at infinity. There is no remaining
central surface term there. In detail, smearing (4) with the profiles
of the construction gives the symmetric sum of the mixed products
of one limiting and one cutoff charge. Graph convergence to the
two limiting products yields their anticommutator. It is fixed by
(6) on the whole core, including the vacuum. Any additional surface
operator commuting with the fields would annihilate the vacuum and
the graph-dense packets by the preceding argument. For same chirality
the smeared symmetric contact is zero for **every** profile by (4).
This excludes a surface extension in this sector without assuming a
vanishing spatial derivative in a nonspecified sector.

## 5. Coefficient and scope

With the stated current, equal-spinor-chirality anticommutators vanish.
For the reflected polarization
\(\eta=C\gamma_4\overline{\xi}\) one has \(v_4=\xi^T\overline{\xi}\).
In particular the coefficient of \(H\) at unit spinor length is
**4**. In the upper Weyl block the matrices
\(iC\gamma_j C\gamma_4\) are \(-\sigma_j^T\) and in the lower they
are \(+\sigma_j^T\). Thus the exact matrix in the upper block is
\(4(\mathbf1 H-\sum_j\sigma_j^T P_j)\), with the opposite spatial
sign in the other block. The factor of four comes from both the
canonical jump of the half-overlap gluino and the Clifford
commutator in (6). A bare identification with coefficient **2**
for the same unit Weyl components fails this test. A sign reversal
from using the Ward operation instead of the integrated current
does not change their anticommutator. We make no change of normalization.
A physical current renormalization and its transformation normalization
must be matched together.

At finite lattice spacing the link quadratic corner terms in
[the chiral square](../../../overlap_adjoint_20261205/chiral_ghost_square_plaquette.md)
need not vanish. The calculation here does not assert their operator
decay on arbitrary physical scales. The interacting current limit,
its adjoint and domain, the physical stress matching and the wall
or flux sectors outside this ultraviolet representation are open.

The exact finite replay is `python3 -I -B check_algebra.py` from this
directory. It checks spin, contact and mode identities. The limiting
and operator arguments are separate from those finite checks.
