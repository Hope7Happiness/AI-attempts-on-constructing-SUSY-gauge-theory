# Overlap local physical-mass coefficient positivity and massless source response bounds

Human operator: Li Botao. Author: ChatGPT GPT-6.2, 12 December 2026
(Asia/Shanghai). Issue #305, with the C14/C18 interface of #270 and
the existing joint65_20261211 packet. Latest main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c (merged #434).
Earlier draft #435 head 90889a58bd20176726742100f4d8f3618c6101a2
contains the independent Wilson pair-mark bound.
The canonical assessment source is c94685fdb1c1a903d68e0e84207d3f901c680401.
No ownership, source, regulator, grading or acceptance changes.
Candidate for distinct analytic review; no new canonical credit.

This note supplies a different comparison from the previously reviewed
one-sided local monotonicity. First, every coefficient of the actual
*physical* local mass polynomial is nonnegative, even at exact kernels.
Second, all supported massless raw and doubled physical source
coefficients have a pointwise estimate in terms of a local physical
mass profile of arbitrarily small positive height. For the doubled
field, including its exact subtractive Gaussian contact, the bound
uses the *difference* of the squared massive and massless Pfaffians.
After the full original gauge integration it uses the actual local
mass response divided by the original massless vacuum. The result
does not assume a gap or divide by a vanishing physical Pfaffian.
The uniform upper estimate for that integrated response on the
actual critical trajectory is still missing.

## 1. The physical local polynomial, not the additive polynomial

Keep the complete original half-overlap operator \(D=(1+V)/2\),
unitary V, unitary skew onsite charge C, chirality matrix gamma-five,
all twelve coordinates per site, the original thermal seam and
original nonnegative compact gauge weight. Use the exact physical
local mass and doubled source law from
[local_mass_spurion_full_sources.md](../overlap_adjoint_20261205/local_mass_spurion_full_sources.md),
equation (1):
\[
 D_m=m+(1-m)^{1/2}D(1-m)^{1/2}.
\]
Write \(P_m(U)=\operatorname{Pf}(CD_m)\) with the original
\(\operatorname{Pf}(C)=1\) orientation. The profile acts as the
identity on every spin and color component at a site. The independent
physical masses m(y) are ordinary coefficient variables in the
original doubled integral, including its auxiliary normalization.
The scalar P_m is a finite polynomial of degree at most six at
each site; this follows also from the additive congruence
of the reviewed #434 overlap local scalar note:
\[
 P_m=\prod_y(1-m_y)^6\,
       \operatorname{Pf}[C(D+m(1-m)^{-1})] .
\]
The right expression has a polynomial continuation at the upper
endpoint; the doubled polynomial is defined without any singular
source change of variables there.

The claim is
\[
 \boxed{[\prod_y m_y^{k_y}]P_m(U)\ge0
                    \quad(0\le k_y\le6)} .                 \tag{1}
\]
This is a coefficientwise statement about the physical profile,
not the additive profile of #434. The earlier spectral theorem
already proves (1) when all masses are the same; the proof below
permits noncommuting local profiles and all mixed derivatives.

First introduce a uniform physical mass \(0<e<1\) and let
\(D_e=e+(1-e)D\). The original half-circle identity gives
\[
 \operatorname{Re}D_e-D_e^\dagger D_e
       =e(1-e)(1-D^\dagger D)\ge0 .
\]
The full \(D_e\) is strictly accretive and invertible. Its
Pfaffian is positive with the original sign. Full inverse
congruence gives \(\operatorname{Re}D_e^{-1}\ge1\).
Consequently the full matrix \(D_e^{-1}-1\) is accretive,
gamma-five Hermitian, and obeys the original charge relation.
It need not be normal after any subsequent local operations;
none is needed in the coefficient proof.

Put the physical local mass m on this uniformly massive
operator. It gives precisely the original profile
\(e+(1-e)m(y)\) because
\[
 m+(1-m)^{1/2}D_e(1-m)^{1/2}
 =e+(1-e)m+(1-e)(1-m)^{1/2}D(1-m)^{1/2}.
\]
For strictly positive local m less than one, the full
determinant and original positive Pfaffian identities give
\[
 \frac{P_{e+(1-e)m}}{P_e}
 =\Big(\prod_y m_y^6\Big)
       \operatorname{Pf}\big[C(D_e^{-1}-1+m^{-1})\big].
                                                               \tag{2}
\]
For the determinant identity, multiply
\(1+D_e^{-1}m(1-m)^{-1}\) on the right by \(1-m\).
It gives \(1+(D_e^{-1}-1)m\) without commuting D_e with m.
Both Pfaffian ratios in (2) are positive on these profiles:
the left one by physical accretivity and the original orientation,
the right one by full accretivity of \(D_e^{-1}-1+m^{-1}\)
and positive large-mass orientation. Their squares equal the
same determinant, proving equality, not just its square.

Apply the real right-half-plane polynomial lemma of
[local_mass_history_bound.md](../joint60_followup_20261209/wilson/local_mass_history_bound.md),
Sections 3--4, to the full matrix \(D_e^{-1}-1\) with an
independent additive scalar at every site. Its hypotheses
are precisely accretivity, charge compatibility and
gamma-five Hermiticity. They do not require Wilson hopping.
The full normalized polynomial is real, has positive top
coefficient and is nonvanishing on the product of right
half-planes. The Gauss--Lucas/Hurwitz mixed derivative
argument gives nonnegative coefficients. Substitution of
\(m^{-1}\) and multiplication by \(\prod m_y^6\) in (2)
reverses the coefficient indices and preserves nonnegativity.
It proves (1) for the complete shifted physical polynomial
\(P_{e+(1-e)m}\). Both sides are finite polynomials in m;
hence the coefficient claim does not require positive
arguments after the identity is established. Take \(e\)
down to zero at every finite original lattice. All
coefficients converge because the original polynomial has
finite degree and the change \(e+(1-e)m\) is affine.
This proves (1), including fields with exact zero modes
and without assuming a constant topological sector.

### Consequences at positive marked local masses

For profiles \(m,\widetilde m\in[0,1]\) coinciding outside
a set S, with \(0<m_y\le\widetilde m_y\) on S, (1) gives
the pointwise two-sided result
\[
 \boxed{P_m\le P_{\widetilde m}
      \le P_m\prod_{y\in S}(\widetilde m_y/m_y)^6.}           \tag{3}
\]
Indeed every monomial of the original positive polynomial
increases by a factor between one and the displayed product.
This remains valid if the common outside masses are zero
and either Pfaffian vanishes. In particular the marked
physical logarithmic derivative, where the partition is
nonzero, is between zero and \(6/m_y\), with no volume factor.

After multiplication by the original nonnegative gauge
weight and complete Haar integration the same comparisons
hold for the original Z_m. They also hold on any original
measurable gauge subset, without changing that subset's
measure. In particular the ratio of full onsite mass-one
saturation to any locally regularized profile m is at most
\(\prod_{y\in S}m_y^{-6}\). The physical mass can remain
zero everywhere else. This extends the reviewed
one-sided local physical monotonicity; it is not a
uniform bound as the marked masses themselves decrease to zero.

## 2. A full source response estimate at the physical massless point

Let S be any finite set of original sites. Take 2k specified
original linear rows F supported on those sites, with
\(0\le k\le6|S|\). They can depend on the entire gauge
history. The norm \(\sqrt{\det(FF^\dagger)}\) is the
Euclidean exterior volume of the ordered rows; by
Hadamard it is at most their product of Euclidean norms.
No physical mode is selected by this norm.

Use a positive physical local mass profile r on S,
\(0<r_y\le1\), zero off S. Write F r^{-1/2} for the rows
with each coordinate on its support divided by the positive
square root of that site's mass. This only weights the
coefficient bound; it is not a source change in the
original physical polynomial.

There are two exact claims. The first concerns the doubled
field \(\psi=\lambda+\chi\) of the original source law
(the auxiliary field chi is integrated with its original
normalized ultralocal quadratic). Denote the complete
unnormalized source polynomial at physical mass zero by
\(P^\psi_0(U;\eta)\) for those rows. For \(k\ge1\),
\[
 \boxed{\displaystyle
 |[\eta_I]P^\psi_0(U;\eta)|
 \le \sqrt{\det[(F r^{-1/2})(F r^{-1/2})^\dagger]}\,
                   \sqrt{P_r(U)^2-P_0(U)^2}.}              \tag{4}
\]
This includes its full subtractive contact.
For raw lambda sources \(P^\lambda_0\), take the common
marked mass \(r_y=r\) on S and \(0<r\le1\). Then
\[
 \boxed{\displaystyle
 |[\eta_I]P^\lambda_0(U;\eta)|
       \le r^{-k}\sqrt{\det(FF^\dagger)}\,P_{r1_S}(U).}       \tag{5}
\]
For k=0 the coefficient is the actual P_0. Both (4) and
(5) apply to singular configurations and their fully
saturated source coefficients. In contrast to the earlier
full local saturation comparison, the coefficient need
not be compared to a mass-one mark, and there is no
binomial factor growing with the coordinate subset count.

### 2.1 Full algebraic regularization that retains the circle identity

A positive real mass regularization is useful for (1)
but its inverse difference is not anti-Hermitian.
For the source proof use instead the full algebraic family
\[
 D_\theta=(1+e^{i\theta}V)/2 .
\]
Choose real theta tending to zero with the full \(D_\theta\)
invertible; a finite matrix excludes only finitely many
phase values. All its coordinates and all original
eigenvalues of V remain present. This is an auxiliary
algebraic proof of a finite polynomial inequality, not a
physical deformation, modified gauge law, discarded zero
mode, or selection of a physical sector.
The charge relation is preserved because both D and V
satisfy it. Gamma-five Hermiticity need not hold at
nonzero theta; no positivity of its complex Pfaffian
is used. The half-circle identity is preserved exactly:
\(\operatorname{Re}D_\theta=D_\theta^\dagger D_\theta\).
Consequently
\[
 K=D_\theta^{-1}-1,\qquad K^\dagger=-K,\qquad K^TC=CK.        \tag{6}
\]
In this subsection K denotes this inverse difference
only, not a lifted inverse norm.

The exact doubled source identity at zero physical mass
is
\[
 P^\psi_\theta(U;\eta)=
 \operatorname{Pf}(CD_\theta)
       \exp[\eta^T F K C^{-1}F^T\eta/2].
\]
Indeed the complete raw lambda source polynomial has
source quadratic \(D_\theta^{-1}C^{-1}\); the auxiliary
ultralocal field subtracts exactly \(C^{-1}\).
This follows by the original Berezin completion, without
discarding the auxiliary contact. The analogous raw
polynomial has \(1+K\) instead of K. Although this
formula uses the inverse for the proof, each coefficient
on its left is the actual undivided Berezin polynomial
in \(D_\theta\), and is continuous at theta zero.

Take the matrix of entries \(K_{SS}\) with both endpoints
on S, solely to evaluate the supported row coefficient;
the physical operator and Berezin integration are still
the complete matrices. It is anti-Hermitian and satisfies
the charge relation with the onsite charge on S, since
C has no cross-site entries. Define the weighted
matrix \(r^{1/2}K_{SS}r^{1/2}\). It has these same
properties because the positive profile commutes with C.
Its eigenvalues are purely imaginary. Each distinct
eigenvalue has even algebraic multiplicity: its
characteristic determinant is the square of the
normalized Pfaffian of the corresponding charge-skew
matrix. Anti-Hermiticity gives unitary diagonalizability.
Thus write the eigenvalues as \(i\ell_j\), each listed
once per pair of equal eigenvalues, with
\(|\ell_j|\) sorted nonincreasingly. The singular
values are \(|\ell_j|\) twice each. There are \(6|S|\)
entries in this pair list; this is a determinant
calculation, not a projection or deletion of a field.

The full local determinant identity (as in (2), but
now complex and without a Pfaffian sign assumption)
and block triangularity of \(1+Kr\) give
\[
 |\operatorname{Pf}(CD_{\theta,r})|^2
   =|\operatorname{Pf}(CD_\theta)|^2
          \prod_{j=1}^{6|S|}(1+\ell_j^2).                  \tag{7}
\]
To see the last step explicitly, the columns outside S
of \(Kr\) vanish. The determinant equals the determinant
of \(1+r^{1/2}K_{SS}r^{1/2}\). The paired imaginary
eigenvalues yield factors \((1+i\ell_j)^2\), whose
absolute values are \(1+\ell_j^2\). The determinant
modulus equals the squared Pfaffian modulus. The identity
extends to the local mass-one endpoint by continuity.

### 2.2 Exterior determinant estimate for arbitrary bounded rows

For any full row matrix G with 2k rows and any charge-skew
matrix A on their complete support, the standard singular
value bound is
\[
 |\operatorname{Pf}(GAG^T)|^2
 \le \det(GG^\dagger)\prod_{i=1}^{2k}s_i(A).                \tag{8}
\]
Here \(s_i(A)\) are the singular values in nonincreasing
order. If the rows are dependent both sides vanish;
otherwise normalize the row Gram form by its positive
square root. The normalized row map and its transpose
have operator norms one on every exterior degree.
The absolute determinant of its composition with A
and the transpose is therefore bounded by the product
of the top 2k singular values of A. Undoing the row Gram
normalization yields exactly (8), since the square of a
skew Pfaffian is its determinant. This uses only the
ordinary coefficient exterior norm of the row map,
not a restricted physical field integral.

Apply (8) with G equal to \(F r^{-1/2}\) and A equal to
\(r^{1/2}K_{SS}r^{1/2}C^{-1}\). The charge form is
unitary, so the singular values are those above. The
result for the doubled source coefficient is
\[
 |[\eta_I]P^\psi_\theta|
 \le |\operatorname{Pf}(CD_\theta)|
        \sqrt{\det(GG^\dagger)}
                 \prod_{j=1}^{k}|\ell_j|.
\]
For \(k\ge1\), the squared product is a particular
nonnegative term in the expansion
\(\prod_j(1+\ell_j^2)-1\). Use (7) to bound the
right side by the right side of (4) with squared
moduli at theta. This argument retains the cancellation
of the entire auxiliary pair contact, not a triangle
bound by a raw covariance plus a separate contact.

For the raw field with uniform r on S, diagonalize only
the coefficient matrix \(K_{SS}\) for the same singular
value estimate. Let \(i b_j\) be its paired eigenvalues.
The singular values of \(1+K_{SS}\) are
\(\sqrt{1+b_j^2}\) twice each, and the weighted
eigenvalues in (7) are \(i r b_j\).
For each selected factor,
\[
          r\sqrt{1+b_j^2}\le\sqrt{1+r^2b_j^2}
                         \qquad(0<r\le1).
\]
The omitted factors on the right are at least one.
Equation (8) consequently gives the raw inequality
(5) with absolute Pfaffian at theta. Finally let theta
decrease to zero. All the unnormalized Berezin
coefficients are finite polynomials and the vacuum
Pfaffians are continuous. At the original real operator
\(P_r\ge P_0\ge0\) by (1) or the reviewed #434
monotonicity. This proves (4) and (5) at every original
field, including all singular configurations. No
physical inverse at a zero of the original vacuum has
been invoked.

### 2.3 All original mixed rows and contacts

The two source laws can also be retained simultaneously.
For the row i acting on a linear combination of lambda
and psi, let its original two row matrices be \(F_i^\lambda\)
and \(F_i^\psi\). In the original doubled integral the
coefficient is the expectation of the complete product
of linear forms
\[
   (F_i^\lambda+F_i^\psi)\lambda+F_i^\psi\chi .
\]
Thus the actual mixed source matrix, including the
ultralocal contact, has raw term with row
\(F^\lambda+F^\psi\) and auxiliary term with row
\(F^\psi\); it is not a sum of two independent
physical measures. Expanding the original product
of 2k forms into its choices of lambda and chi retains
every mixed and contact contribution. Only even
numbers of each occur because both Gaussian exponents
are even. The normalized auxiliary moments have
unitary covariance, so their coefficients are at most
the product of their row norms by (8).
For the raw terms use (5) at the same uniform r on S.
The resulting complete upper bound is
\[
 \boxed{\displaystyle
 P_{r1_S}\,r^{-k}
 \prod_{i=1}^{2k}
 \bigl(\|F_i^\lambda+F_i^\psi\|_2+
                              \sqrt r\,\|F_i^\psi\|_2\bigr).} \tag{9}
\]
The pure psi estimate (4) is sharper because it
retains the cancellation rather than bounding the
mixed expansion in absolute value. An external pair
contact polynomial already present in the source
prescription multiplies these full coefficients in the
exterior algebra; its own absolute coefficient norm
may be inserted without dropping it. The scalar physical
profile polynomial and every source coefficient remain
the original undivided integrals.

## 3. Original physical normalization: a local response supplier

The original massless vacuum Z_0 is strictly positive
after complete integration, as in the reviewed measure
proof. Let the unchanged nonnegative gauge weight be
w(U). Multiply (4) by w and integrate. Cauchy--Schwarz
on the *same gauge histories* with the positive factors
\(P_r-P_0\) and \(P_r+P_0\) gives
\[
\boxed{\begin{aligned}
 \frac{\int w(U)|[\eta_I]P^\psi_0(U;\eta)|\,dU}{Z_0}
 &\le
 \sup_U\sqrt{\det[(F r^{-1/2})(F r^{-1/2})^\dagger]}\,
             \sqrt{(Z_r/Z_0)^2-1}, \qquad k\ge1 .
\end{aligned}}                                                   \tag{10}
\]
This is an actual original-vacuum gauge-L1 upper estimate
for arbitrary bounded supported doubled gluino and linear
current rows, with all their specified physical factors.
It is valid for every positive local marked mass height,
not only saturation. For uniform r the row volume factor
is exactly \(r^{-k}\sqrt{\det(FF^\dagger)}\).
Equation (5) similarly yields the raw estimate with
\(r^{-k}(Z_{r1_S}/Z_0)\) and the corresponding row volume.
Both (10) and the raw estimate count precisely the
original physical denominator, without using a lifted
conditional scalar. No absolute-Pfaffian ensemble or
new gauge weight is substituted.

In particular it would suffice for the doubled source
rows at a chosen physical scale to bound the actual
local mass excess \(Z_r/Z_0-1\), with the quantitative
row and mass-height factors in (10). This can be
strictly stronger than bounding the entire mass-one
saturation when a small local mass response is available.
Conversely the mass-one saturated raw source coefficient
is the actual mass-one vacuum on S, as established in
the preceding saturation draft, so this comparison
does not remove the need for its same-law upper ratio.
By (1), at any fixed uniform \(0<r\le1\) on S,
\[
 Z_{r1_S}-Z_0\le Z_{1_S}-Z_0
       \le r^{-6|S|}(Z_{r1_S}-Z_0).
\]
The last factor is volume independent for fixed support
cardinality, but is not uniform for an extended physical
smearing support growing with the ultraviolet cutoff.
No upper bound on \(Z_r/Z_0-1\) itself along the physical
coupled trajectory is deduced. Its integrated coupling
derivative is still the difference of the two original
energy expectations. Neither the positivity of (1)
nor the scalar mass slope bound (3) pays this massless
initial-value problem. The actual physical wavefunction,
supercurrent renormalization and collision rescalings
are separate. This is a new same-law comparison, not
a C14/C18 acceptance or a proof of the full massless
source bound.

## 4. Exact checks and review scope

The adjacent checker check_overlap_local_response_cofactors.js
was executed in the tool-enabled JavaScript runtime before
publication. It passed 81094 exact integer assertions.
It constructs two complete 24-coordinate rational half-circle
fixtures, one with an exact zero mode pair shared across
the sites, and checks the charge and gamma-five relations,
the half-circle disk equality, all independent charge-pair
additive coefficients, and every physical local coefficient
by the full reciprocal polynomial substitution. It compares
the polynomial against exact symmetric mass congruences
for profiles using 0, 3/4, 8/9 and 1, and tests every even
coordinate subset of each site at the three positive heights.
The full doubled coefficients are obtained by multiplying
the exact raw exterior coefficients by the auxiliary pair
contact, not by dividing a singular vacuum. It also tests
800 mixed-profile supported source subsets per fixture
and the two-sided local positive-mass ratio. The first
checker attempt used an integer scale not divisible by
every required square-root denominator on the singular
fixture. It was corrected from 180 to 360 before the
successful run. No analytic hypothesis was changed.

Run:
  node n1/research/joint65_20261211/check_overlap_local_response_cofactors.js
Checker commit a9c0147728d692ccdf8bd6c41962b141edf974c5.
These are exact algebra checks, not evaluation of the
physical Haar integrals. The full repository checks
and a distinct analytic review were not executed here.

Immutable reviewed source inputs on main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c:
- joint65_20261211/overlap/local_scalar_monotonicity.md,
  (1),(5),(10)--(13); its all-degree physical coefficient
  gap is addressed by (2) above.
- overlap_adjoint_20261205/spectral_mass.md (uniform
  physical mass polynomial and orientation).
- overlap_adjoint_20261205/local_mass_spurion_full_sources.md,
  (1)--(6) (full auxiliary contact and local source polynomial).
- overlap_adjoint_20261205/donor334-first-lift-review.md
  (uniform real positive-mass inverse disk).
- joint60_followup_20261209/wilson/local_mass_history_bound.md,
  Sections 3--4 (real right-half-plane coefficient lemma).
- joint65_20261211/second_inherited_lift.md (full source
  inheritance; not used as a physical vacuum denominator).

Distinct analytic review is required of the noncommuting
determinant reciprocity at the physical local profile, the
charge-compatible complex half-circle regularization, paired
singular value estimate and exact auxiliary contact, continuity
at kernels, and the same-history normalization in (10).
No independent reviewer was available in this execution.
The canonical ledger and its C14--C18 acceptance statements
were read. No grade changes, duplicate credit, merge or
canonical increase are requested. The scores remain Wilson
1502/25=60.08 and overlap 287/5=57.40. The actual massless
local response, negative Wilson critical mass, physical current
normalization, integrated gauge functional dependencies and
normalized compact complement remain necessary suppliers.
