# Complete supported signed cofactors and a defect-rooted second-integral bound

Human operator: Li Botao. Author: ChatGPT GPT-6.2, 12 December 2026
(Asia/Shanghai). Existing joint65 packet, Issues #270, #134, #305;
unchanged C14, C15 and C18 interfaces. Latest main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c (merged #434); earlier
draft #435 head 5b3e7af652e8f8f598081b35d32620b650c58213.
The canonical ledger is c94685fdb1c1a903d68e0e84207d3f901c680401.
This is a research candidate, not an acceptance or scoring submission.
All original fields, charge conventions, sources, gauge weights and
physical denominators remain unchanged.

Two different suppliers are proved below. The Wilson signed-cofactor
bound removes the time-local Gram hypothesis and keeps exactly the
positive-mass local support price at the opposite negative mass, times
the actual opposite-mass partition ratio. The second result controls
arbitrarily large local compensators relative to a small interacting
lifted reference, with a price exponential only in their total local
coefficient cost, not a compulsory whole-volume factor. It uses the
preceding connected-tree candidate, whose separate review is still
needed. Both results retain the original full source polynomial.

## 1. Wilson: all bounded supported rows at signed mass

Use the actual normalized Pfaffian P and physical partition Z_m of the
reviewed scalar comparison on main, and its full Dirac matrix D_W(0).
Let q>=0, let S be an arbitrary finite set of original lattice sites,
and take any 2k specified original linear source rows F_I supported on S.
The rows may depend measurably on the entire original gauge history;
no thermal routing or time-local Gram majorization is required. Write
p_S(U;q) for the original fully saturated scalar coefficient
\[
 p_S(U;q)=[\prod_{y\in S}r_y^6]P_{q+r}(U).
\]
The scalar variables r act on S only. The coefficient is nonnegative.
For 0<=k<=6|S| the claim is
\[
 \boxed{|[\eta_I]P_{-q}(U;\eta)|
 \le (8+q)^{6|S|-k}\,p_S(U;q)
           \sum_{\substack{J\subset S\ {\rm coordinates}\\ |J|=2k}}
                      |\det F_{I,J}(U)|.}                 \tag{1}
\]
Here the determinants are expressed in a fixed full unitary onsite
charge basis described below; their sum is no more than
\(\binom{12|S|}{2k}^{1/2}\prod_{i\in I}\|F_i(U)\|_2\).
For coordinate rows in that basis the determinant price is one.
The bound is on the complete original coefficient, even when its
vacuum coefficient vanishes or changes sign. Odd coefficients vanish.

### 1.1 Independent charge-pair marks are legitimate positive coefficients

The Wilson charge identities in the reviewed Gaussian-mixture source
are \(C^T=-C,\ C^\dagger C=1,\ \gamma_5^TC=C\gamma_5\),
\(D^TC=CD,\ D^\dagger=\gamma_5D\gamma_5\).
The onsite spin-color dimension is twelve. Take a full orthonormal
basis of gamma-five eigenvectors at each site. In this basis the
charge form is block diagonal between its two chirality eigenspaces:
the congruence-transformed charge form satisfies
\(\operatorname{diag}(\gamma_5)C=C\operatorname{diag}(\gamma_5)\).
On each of these even-dimensional blocks a unitary skew-form
congruence puts the unitary skew form into consecutive two-coordinate
blocks \(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\).
For example this follows by choosing a unit vector and its orthogonal
unit skew-form partner and repeating in their orthogonal complement.
Combining both bases gives one full onsite unitary change of
coordinates; both chirality eigenspaces and all six charge pairs are
retained. The normalized Berezin measure and the source row norms
transform exactly. We do not restrict the physical operator or
integral to either chirality.

In this fixed basis mark each of the six onsite charge pairs
independently by a scalar mass variable \(z_p\). Multiplication by
\(z_p\) is the same on both members of that pair. The full auxiliary
mass profile commutes with the charge and the diagonal gamma-five
matrix. The original uniform scalar mass is recovered by giving
every pair the same value. These variables are coefficient probes
only, not new physical masses, operators or deleted sectors.

For every gauge history the resulting normalized Pfaffian polynomial
is real and nonvanishing when all \(\operatorname{Re} z_p>0\):
accretivity gives full invertibility, and gamma-five Hermiticity
at real profiles gives a real determinant. Its square is that
determinant. The complete highest monomial \(\prod_p z_p\) has
coefficient one, fixing the real polynomial and its positive
orientation. In particular the polynomial is of degree one in each
pair variable.

The real right-half-plane stable polynomial argument of
[local_mass_history_bound.md](../joint60_followup_20261209/wilson/local_mass_history_bound.md),
Section 4, applies to these independent pair variables verbatim.
For clarity, a derivative in one variable is either zero or
right-half-plane nonvanishing: fix the others and apply Gauss--Lucas
to the univariate polynomial, whose degree does not drop in the
domain by the zero-free leading-coefficient limit (Hurwitz).
At positive real arguments a real univariate polynomial with such
roots and positive sign has nonnegative coefficients, by multiplying
its real linear factors and conjugate quadratic factors. Repeat
for mixed derivatives and take the positive arguments to zero.
Every pair-pattern coefficient is therefore nonnegative. In
particular this also holds at singular massless fields; no division
by their Pfaffian is used.

For a set P of complete pairs denote the actual coefficient
\([\prod_{p\in P}z_p]P_z(U)\) by \(p_P(U)\). Full scalar saturation
on S means inserting all six pairs at each site of S. The notation
\(p_{S\cup P}(U)\) in the following formula means exactly these
complete S insertions together with all pairs in P outside S.
The original scalar coefficient p_S(U;q) is consequently
\[
 p_S(U;q)=\sum_{P\ {\rm outside}\ S}q^{|P|}p_{S\cup P}(U).
                                                               \tag{2}
\]
All terms on the right are nonnegative, including at a singular
unlifted operator. Equation (2) is an exact identity of the original
scalar polynomial with a uniform mass q.

### 1.2 Coefficient estimate with arbitrary additional pair insertions

Keep one coordinate minor J of the 2k specified source rows on S.
Let P be any pattern of mass pair insertions disjoint from J; other
patterns give zero by Grassmann multiplication. Each full original
Berezin coefficient has all its variables integrated. Inserting a
charge pair saturates its two coordinates, so the coefficient of
the remaining variables is the corresponding Pfaffian cofactor
with the induced charge orientation. This is an exact exterior
coefficient identity, not a change of the physical field space.

To bound it, initially add a positive uniform mass epsilon to the
uninserted variables by taking the corresponding coefficient in
the full polynomial at baseline epsilon. The disk estimate
\(\operatorname{Re}D\ge D^\dagger D/(8+\epsilon)\) from the reviewed
Wilson scalar note holds on the entire field space. The matrix in
the cofactor has the same disk estimate: use a full trial vector
whose already saturated coordinates are zero, and in the full
squared norm keep the terms on the unsaturated coordinates.
This is only an inequality for a coefficient in the full integral.

Integrate all remaining coordinates outside S first, by the exact
Berezin completion used in Section 1 of
[local_saturation_and_compact_defect.md](local_saturation_and_compact_defect.md).
Positive epsilon makes the outside quadratic invertible. The
remaining Dirac Schur matrix on the unsaturated S coordinates has
norm at most \(8+\epsilon\): apply the disk inequality to the
full vector whose outside part solves the exact Gaussian mean
equation and whose saturated coordinates are zero. The squared
norm of the output on S is bounded by \(8+\epsilon\) times its
real quadratic form. Cauchy--Schwarz gives the stated norm.
This is an iterated integral of an exact coefficient; all original
fields and all other coefficients of the physical polynomial
remain unchanged. The full scalar factor in this completion is
the coefficient \(p_{S\cup P}(U;\epsilon)\), with its nonnegative
orientation. The outside inverse is never asserted at epsilon zero.

There are \(12|S|-2|P\cap S|\) remaining coordinates on S.
The source minor J saturates 2k of them. The square of the
remaining skew cofactor is a determinant of dimension
\(12|S|-2|P\cap S|-2k\) whose singular values are at most
\(8+\epsilon\), since the charge form is unitary. Its absolute
value is bounded by \((8+\epsilon)^{6|S|-|P\cap S|-k}\).
Thus, in the limit epsilon down to zero, the absolute coefficient
with J and all P pair insertions is at most
\[
             8^{6|S|-|P\cap S|-k}p_{S\cup P}(U).          \tag{3}
\]
The limit is of finite original coefficient polynomials, so it
does not use a singular inverse. This also proves (3) if the
outside coefficient has zero Pfaffian.

The sign of each uniform negative-mass insertion is immaterial
after taking the absolute value. Expand the exact full scalar
polynomial at mass -q in all pair patterns. For a fixed J, at least
k of the six charge pairs per site aggregated over S have a member
in J, since each pair has two coordinates. Thus at most
\(6|S|-k\) complete pairs inside S are available to P.
Sum the bound (3) over P, with its exact weight \(q^{|P|}\).
The inside sum is bounded by \((1+q/8)^{6|S|-k}\). The outside
sum is exactly (2); no per-mark inverse or additional volume
factor occurs. The result for this J is
\[
 \sum_{P:P\cap J=\varnothing}q^{|P|}
       |{\rm coefficient}(J,P)|
 \le (8+q)^{6|S|-k} p_S(U;q).                              \tag{4}
\]
Finally use the exact exterior expansion of the 2k source rows
into their coordinate minors and sum (4) with those determinant
coefficients. This proves (1). The triangle inequality is before
gauge integration; it includes arbitrary bounded whole-history
gauge spectators and the actual gauge-dependent linear current
rows when their support and row sizes are supplied.

### 1.3 Actual original signed denominator

Integrate (1) with the unchanged original Wilson gauge weight.
Use the **reviewed every-degree scalar comparison** of #434,
equation (3), at the positive uniform mass q, and the already
reviewed original signed mass comparison of the local mass-history
theorem, equation (11). At \(0\le q<1\) this gives
\[
\boxed{\begin{aligned}
 \frac{\int e^{-\beta E(U)}|[\eta_I]P_{-q}(U;\eta)|\,dU}{Z_{-q}}
 &\le
 \frac{(8+q)^{6|S|-k}}{(1+q)^{6|S|}}\frac{Z_q}{Z_{-q}}
 \sup_U\sum_J|\det F_{I,J}(U)|\\
 &\le
 \frac{(8+q)^{6|S|-k}}{(1+q)^{6|S|}}
 \left(\frac{1+q}{1-q}\right)^{6V}
 \sup_U\sum_J|\det F_{I,J}(U)|.
\end{aligned}}                                                   \tag{5}
\]
Here V is the complete spacetime site count and \(Z_{-q}>0\) is the
actual original signed thermal partition. On the original shrinking
tube \(q\le1/(12V)\), the last volume factor is strictly less than
three by that theorem's equation (13). Thus the supported-row upper
bound of the preceding draft at positive mass extends to the
whole signed tube with its identical support price at q and the
old sign-budget factor three, without the time-local Gram
hypothesis. Unlike a crude expansion into full site saturations,
(5) introduces no factor \(8^{5\ell}\) for \(\ell\) additional
negative mass insertions.

Equation (5) applies termwise to the complete finite polynomial
of physical source rows, including mixed or composite insertions
by exterior multiplication of their original coefficients.
Any pre-existing external pair-contact polynomial multiplies the
full polynomial exactly; take its ordinary absolute coefficient
norm if a bound is needed. No physical scale factor, current
renormalization, source smearing or contact subtraction has been
estimated by this algebraic argument. At a negative Ward root
outside the shrinking tube the opposite-mass partition ratio in
(5) has not been bounded uniformly. Thus this is not the full
physical critical-trajectory source estimate or an additional
C14/C18 grade.

## 2. Both routes: a large local defect can be kept outside the small-log hypothesis

Use the actual next Gaussian completion of the reviewed second-lift
note, Section 5, with every inherited quadratic, mixed row M_1,
source contact H_1 and next retained field \(\chi_2\). At a
fixed original coarse gauge argument B, write \(\chi\) for the
integrated first retained field and \(\eta\) for the original
sources. Let the Gaussian reference use the stabilized actual
quadratic \(L_2+\sigma\), as in equation (22) of
local_saturation_and_compact_defect.md, with the full mean
\(\chi=\xi+T(\chi_2,\eta)\) and covariance of that stabilized
matrix. The Gaussian reference prefactor, including every source
contact, is denoted below by its entire original external polynomial
\(\mathcal G\). It is kept in the output. All expectation signs
use the same original Gaussian convention.

Split the exact inherited interaction \(I=I_{\rm small}+I_{\rm bad}\)
in any specified coefficient representation, not by dropping any
term. The exact remaining even perturbation is
\[
 V(\chi,\eta,\chi_2)
   = I_{\rm bad}(\chi,\eta)
             -\frac{s}{2}\chi^T C_1\sigma\chi.
                                                               \tag{6}
\]
Here s and C_1 are the original sign and complete charge form.
The two interactions, with V, reconstruct the exact input
integrand. For the hard Wilson domain sigma can be zero.
For overlap on the collar and the averaged Wilson kernel use
the actual conditional invoices of (19) and (21) of the preceding
draft. We do not assume sigma small.

The following is a **conditional** theorem. Assume the covariance,
mean and row/path constants A,D,L,U,J,h of equations (2)--(3) in
[second_connected_and_local_dependencies.md](second_connected_and_local_dependencies.md)
for this stabilized reference, at its fixed B and fixed positive
external radii. Assume the complete rooted input norm of
\(I_{\rm small}\) is \(\epsilon\), and \(16J\epsilon<1/2\).
These are hypotheses on the actual reference, not a claim
that the full compact conditional interaction has been proved
small. The connected-tree estimate of that draft is used below;
its separate review is pending. All norms in this section are
at fixed B; they are not asserted to be genuine finite gauge
dependency norms.

### 2.1 Normalized interacting moments with no extensive denominator price

Introduce an independent odd probe \(\rho_i\) for each complete
integrated coordinate \(\chi_i\), anchored at its site, and the
entire even polynomial \(\sum_i \rho_i\chi_i\). This is just
the moment-generating polynomial for the original retained
field, and it leaves the original sources untouched.
Give every probe the same positive radius t. With twelve
integrated coordinates per site its additional rooted input
norm is at most \(12e^a h t\) (the singleton site support has
weight \(e^a\)). Choose t sufficiently small that
\[
          16J(\epsilon+12e^a h t)\le1/2.
\]
Let \(c=6(\epsilon+12e^a h t)\). The preceding connected
lemma, including its full translation and all mixed/contact
rows, gives rooted norm at most c for the logarithm
\[
 W(\rho)=
 \log E_{\mathcal C}\exp\left[
 I_{\rm small}(\xi+T,\eta)+\sum_i\rho_i(\xi_i+T_i)\right].
\]
It establishes a nonzero scalar body at zero probes and external
sources. In the complete external exterior algebra the exact
normalized probe generating polynomial is
\[
 \frac{E_{\mathcal C}e^{I_{\rm small}(\xi+T,\eta)+
                      \sum_i\rho_i(\xi_i+T_i)}}
      {E_{\mathcal C}e^{I_{\rm small}(\xi+T,\eta)}}
          =\exp[W(\rho)-W(0)].                              \tag{7}
\]
The relative logarithm consists precisely of terms of positive
probe degree; in the connected representation these retain
their actual supports, each containing the anchors of their
probes. Its rooted norm is at most c, since removing the
zero-probe coefficients cannot increase the absolute norm.
This comparison is only within the lifted Gaussian conditional
integral, not a substitution of the original physical vacuum.

For a specified subset of d different probe coordinates with
site set S, compute its coefficient in the right side of (7).
Only factors with probe sets contained in that subset can
contribute. Each such factor of the relative logarithm has at
least one probe in S, so the global absolute coefficient norm
of the sum of these factors, at the probe radius t and all
original external radii, is at most \(c|S|\), by summing the
rooted norm over S. We may estimate that coefficient using the
ordinary submultiplicative absolute exterior coefficient norm
of its exponential. Consequently its entire external
coefficient norm is at most \(t^{-d}\exp(c|S|)\).
The coefficient in (7) is the original normalized interacting
moment of those d integrated coordinates, with its exterior
orientation sign. Thus
\[
 \boxed{\displaystyle
 \left\|\frac{E_{\mathcal C}
     [e^{I_{\rm small}(\xi+T,\eta)}
                      \prod_{i\in I}(\xi_i+T_i)]}
                 {E_{\mathcal C}e^{I_{\rm small}(\xi+T,\eta)}}\right\|_{\rm ext}
       \le (e^c/t)^{|I|}.}                                    \tag{8}
\]
For the empty product the exact answer is one. The external norm
here is the global absolute sum over all original external
monomials at their assigned radii; the estimate is independent
of the total volume for each specified I. The coefficient
argument does not remove any of the probes or original sources
from the generating polynomial. Grassmann signs for odd
moments may change with the chosen ordering but not their
absolute coefficient norm. Both the complete interacting
normalization and the nonzero Gaussian scalar are used.

### 2.2 Exact resummation of arbitrarily large defect vertices

Set \(H=e^c/t\). For any even polynomial V as in (6), let
\(\|V\|_{H,{\rm ext},1}\) be its *global* absolute exterior
coefficient sum with weight \(H\) per original integrated
coordinate and the prescribed weights on the original external
coordinates. Products obey the usual submultiplicative bound,
by exterior multiplication. Applying (8) term by term to the
full exponential of V proves the exact relative estimate
\[
\boxed{\begin{aligned}
 &\left\|\frac{E_{\mathcal C}
     e^{I_{\rm small}(\xi+T,\eta)+V(\xi+T,\eta,\chi_2)}}
              {E_{\mathcal C}e^{I_{\rm small}(\xi+T,\eta)}}\right\|_{\rm ext}
       \le e^{\|V\|_{H,{\rm ext},1}},\\
 &\left\|\frac{E_{\mathcal C}
     e^{I_{\rm small}(\xi+T,\eta)+V(\xi+T,\eta,\chi_2)}}
              {E_{\mathcal C}e^{I_{\rm small}(\xi+T,\eta)}}-1
       \right\|_{\rm ext}
       \le e^{\|V\|_{H,{\rm ext},1}}-1.
\end{aligned}}                                                   \tag{9}
\]
For the second inequality expand the exponential of V minus one;
the even exponents commute in the complete exterior algebra.
This is a bound on the entire relative external polynomial,
not a bound on its logarithm, which may not even exist if the
compensated scalar vanishes. The proof does not require small
defect amplitudes or an extensive absolute majorant for the
small interaction. Scalar defect terms are allowed. The entire
actual second output is
\(\mathcal G E_{\mathcal C}e^{I_{\rm small}}\) times the first
ratio in (9), multiplied by the original first scalar.
In particular none of the Gaussian contact, mixed, or
higher-degree source terms cancels from the physical output.

For the original onsite charge form,
\(\sum_{i<j}|(C_1)_{ij}|^2=6\), since it is unitary skew of
size twelve. Hence
\(\sum_{i<j}|(C_1)_{ij}|\le\sqrt{66\cdot6}<20\).
For nonnegative scalar sigma, (6) therefore has the exact
coefficient price
\[
       \|V\|_{H,{\rm ext},1}
       \le\|I_{\rm bad}\|_{H,{\rm ext},1}
                       +20H^2\sum_X\sigma_X(B).             \tag{10}
\]
All original quadratic terms are exactly restored by this
compensator. It is not required to lie in the small connected
norm. If the remaining bad interaction has a localized global
cost, (9)--(10) give a corresponding localized multiplicative
price, including arbitrary amplitude. If it is extensive
without a matching scalar extraction, the price is extensive:
that case is not paid by this estimate.

### 2.3 Actual rough-neighborhood and averaged mismatch invoices

For overlap use the original hard-product first conditional law
\(\mu_B\), the rough indicator and constants of (15)--(19) of
local_saturation_and_compact_defect.md. In particular its
actual sigma satisfies
\[
 \sum_X\sigma_X(B)\le6R_1^2L^2
             \int N_{\rm rough}(U)\,d\mu_B(U),
 \qquad N_{\rm rough}(U)=\sum_x b_x^{\rm rough}.
\]
If H and the small-reference constants are uniform over the
domain under discussion, (9)--(10) and Jensen give the
following precise conditional multiplier for the full compensated
second polynomial:
\[
 e^{\|I_{\rm bad}\|_{H,{\rm ext},1}}
 \int \exp[120H^2R_1^2L^2N_{\rm rough}(U)]\,d\mu_B(U).
                                                               \tag{11}
\]
It uses the actual complete conditional law, including its
lifted Pfaffian; no independent plaquette or dilute-defect law
is asserted. The same inequality minus one bounds the
difference from the small interacting reference. The compact
amplitude need not be assumed small at every B. The first
conditional rough count, not a uniform volume bound, is what
must be controlled. Equation (11) is strictly a price for
the next integration; it supplies neither a normalized
Peierls estimate nor a lower bound on the compensated scalar.

For the auxiliary averaged Wilson gauge kernel retain its
own actual conditional law and transports. Equation (21) of
that draft gives
\[
 \sum_X\tau_X(B)=\frac{12}{419904}
 \int\sum_X\|P_{YX}^{h}-P_{YX}^{B}\|^2\,d\mu_B(U).
\]
The same method yields the multiplier
\[
 e^{\|I_{\rm bad}\|_{H,{\rm ext},1}}
 \int \exp\left[\frac{240H^2}{419904}
            \sum_X\|P_{YX}^{h}-P_{YX}^{B}\|^2\right]d\mu_B(U).
                                                               \tag{12}
\]
The corresponding hard-product Wilson mismatch is identically
zero. Equations (11) and (12) must not be identified: each
uses its own original disintegration and gauge action. This
transfers the reweighting method, not the overlap gap or
normalization to Wilson.

The price in (11) is large but finite at a fixed regulator;
the purpose is to isolate a joint conditional exponential
moment sufficient for the *full* compensated polynomial,
rather than merely a first moment of the energy invoice.
An actual next compact integration theorem still requires
uniform small-reference and localized bad-interaction inputs,
a bound of these exponential moments relative to the actual
constrained scalar normalization, and the resulting connected
gauge representation and real marks. This is not a proof of
normalized compact suppression. In particular the earlier
small intrinsic domain result cannot simply be applied to the
whole collar, and the fixed-B rooted log cannot be identified
with functional dependence on gauge links. The original
physical vacuum is distinct from all lifted conditional scalars.

## 3. Exact checks, remaining review and source pins

The adjacent checker check_pair_cofactor_and_compact_reweighting.js
was actually executed in the JavaScript runtime. It passed
43791 exact assertions. The first attempt exposed a deliberately
unconstrained fixture with a zero small-reference scalar; the
fixture's quartic coefficient was then changed to give a
nonzero scalar, as required by (7). This is a test-fixture
repair, not a change to the analytic hypothesis.

The checker includes two complete 24-coordinate charge-compatible
nonnormal rational fixtures, one singular at zero mass. The
matrices are scaled by twelve; each has the disk certificate
\(\|48-D_{\rm scaled}\|\le48\) from absolute row and column
sums. It checks every 4096 independent-pair coefficient on
each fixture, all even coordinate source subsets of each
individual twelve-coordinate site, and exact expansion at
both signs of mass with the complete absolute majorant (4).
It also checks exact exterior orientation for all probe
subsets and full compensated polynomial reconstruction with
four integrated, four external and four independent probe
coordinates, with mixed rows, pair contacts and quartic terms.
It does not prove the uniform connected estimates by finite
examples or perform any physical Haar integration.
Reproduce:
  node n1/research/joint65_20261211/check_pair_cofactor_and_compact_reweighting.js
Checker commit 2efef0f99100cdc917cfd36b7c437f868c74bd6d.

Reviewed inputs from main e0db2ff6877dbcad0645d7fe72ad54e410580f7c:
- joint65_20261211/wilson/local_scalar_lower_comparison.md, (3),(9).
- joint60_followup_20261209/wilson/local_mass_history_bound.md,
  Sections 3--6 (right-half-plane coefficient positivity,
  signed physical denominator).
- november_majorana_transfer_20261201/wilson_gaussian_mixture_step_dec09.md,
  Section 1 (charge and gamma-five identities).
- joint65_20261211/second_inherited_lift.md, Section 5.
Earlier draft inputs from 5b3e7af652e8f8f598081b35d32620b650c58213:
- local_saturation_and_compact_defect.md, Sections 1--4.
- second_connected_and_local_dependencies.md, Section 1.

Distinct analytic review is required of the independent-pair
real stability, induced charge orientation and saturated
coefficient Schur bound in (1)--(5); of the full connected
probe support accounting, nonzero relative denominator and
exterior coefficient norm in (7)--(10); and of the actual
conditional invoice transfer (11)--(12). No other-model
review was available in this run. The full repository
checks and the physical Haar integrals were not executed.
The canonical ledger was read, C14--C18 remain partial.
The scores remain exactly 1502/25=60.08 and 287/5=57.40.
No grade change, duplicate component credit or merged
acceptance is requested. The unknown Wilson critical mass,
overlap massless physical saturation ratio, physical
current rescaling, actual integrated quantum dependency
atoms and full compact suppression remain open.
