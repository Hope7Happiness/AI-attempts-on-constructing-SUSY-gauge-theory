# Joint current and displacement-stress sources in the complete first overlap block

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_dec10`. Date: 10 December 2026, Asia/Shanghai.
Issue #305. Input main
`bd345f8212dc5bd2f684d497edde3888f98a10cb`, tree
`bc7262c4e7da74c86ad02a0b0ea01176c9ab685b`.

**Research theorem, with no scoring claim.** On the original strict
intrinsic coarse domain, the full first compact overlap block admits one
volume-independent connected coefficient norm for the original linear
physical sources together with every power of the actual even displacement
stress. Equal stress positions and repeated use of one even source are
included. The stress-source radius is explicitly proportional to \(g^2\).
The absolute scalar, the original fine Haar integration, all original
fermions and sources, and every saturated source coefficient remain.

This is additional to the already established linear-source C11 theorem
and the first-mark E08 theorem. The nonlinear contact extension is a
separate supplier: this note does not obtain arbitrary higher-degree
contact insertions merely by calling them linear sources. It makes no
claim about a physical retained-vacuum division, a renormalized stress
tensor, a complete E16 gate, or a continuum current algebra.

## 1. Exact operator and original insertion

Use the donor's full half-overlap, literally
\[
D=\frac{1+\mathrm{chir}\,\operatorname{sign}(H)}2,
\qquad
\mathrm{chir}D+D\mathrm{chir}=2D\mathrm{chir}D.
\tag{1}
\]
The actual donor source is
`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean`, blob
`87963f7dd352d0ef4ef29b075298251b2d95ad86`, definitions and theorem
`WilsonFrame.overlap` and `WilsonFrame.gw`. Only the full operator
identity is used; the donor's reduced chiral field construction is not
an input.

The original mass is zero, the exponent is
\(+\lambda^TC_fD\lambda/2\), and \(g^2=4/\beta\). The physical block
retains \(Q/\sqrt3\), its entire precision-\(3C_c\) Gaussian kernel,
and all 81 paths and all twelve original spin-color coordinates per site.
In the C04 notation
\[
L=D+Q^\sharp Q,\qquad G=L^{-1},\qquad
Q^\sharp=Q^T
\]
on real fields. Algebraic transpose, rather than a Hermitian adjoint, is
used on auxiliary coefficient charts. The physical massless \(D\) is
never inverted.

For every original bond \(e=(x,\mu)\) and every direction \(\nu\), the
matrix in the stress formula is exactly
\[
\delta D\!\left[
 \frac12\{H_e^+-H_e^-,\nabla_\nu^c\}
 -\frac14X_{e,\,F_{\nu\mu}(x)-U_eF_{\nu\mu}(x+\mu)U_e^{-1}}H
\right].
\tag{2}
\]
Here \(\delta D\) is the derivative of the actual operator (1),
\[
\delta D[\delta H]=-\frac{\mathrm{chir}}{2\pi}
 \int_{\mathbb R}(H-it)^{-1}\delta H(H-it)^{-1}\,dt ,
\tag{3}
\]
and \(H_e^\pm\), the endpoint derivative, the four-clover curvature,
and the thermal seam are precisely those of
`covariant_translation_stress_dec09.md`, equations (2), (3), (17).
No stress-shaped term inferred only from a two-current collision is
substituted for (2).

Keep that source's full stress
\(T^{\mathrm f}_{\mu\nu}+T^{\mathrm g}_{\mu\nu}
+T^{\mathrm{Haar}}_{\mu\nu}\).
The fermionic part is minus one half of \(\lambda^TC_f\), (2), and
\(\lambda\), in this order. Its gauge part has the coefficient
\[
\frac1{g^2}+\frac{\int_{SU(2)}(X_1f)^2\,dU}{w(1)}
\tag{4}
\]
multiplying the exact endpoint-averaged curvature expression in (19)
of that source. The Haar part is
\[
-\delta_{\mu\nu}\frac3{16}\sum_{\rho\ne\nu}
 [\operatorname{Tr}U_{\nu\rho}(x)
       +\operatorname{Tr}U_{\nu\rho}(x-\rho)] .
\tag{5}
\]
In particular its identity-link scalar is
\(-9\delta_{\mu\nu}/4\). It is never subtracted.

Couple independent commuting sources \(\tau_{x,\mu\nu}\) to this full
stress in the **same** original exponential as \(\eta^TF\lambda\).
The original rows \(F\) may include every spinor component of all
microscopic currents, all original physical gluino rows, and their
already admitted gauge dependence. There is no restriction on their
Grassmann degree after the full integral. The allowed source family is
localized with the original C11 row and real-derivative budgets. If a
physical insertion is repeated with extra labels, its source weights
must satisfy the same summed local budget; arbitrarily many labels do
not each receive a fresh copy of that budget.

The matrix obtained by subtracting the \(\tau\)-weighted sum of (2)
from \(D\) has the original Majorana transpose identity. For clarity,
write that matrix as \(D_\tau\) only in the displayed identities below.
The verification uses
\[
(H_e^+)^TC_f\mathrm{chir}
   =C_f\mathrm{chir}H_e^-,
\qquad
(\nabla_\nu^c)^TC_f\mathrm{chir}
   =-C_f\mathrm{chir}\nabla_\nu^c .
\tag{6}
\]
The difference \(H_e^+-H_e^-\) has the same minus sign as
\(\nabla_\nu^c\). Transposing their anticommutator gives two minus
signs and reverses its two orders; hence the bracket in (2) obeys the
same transpose identity as \(H\). The link derivative of \(H\) obeys
it as well. Differentiating the resolvent, or its convergent polynomial
series, gives
\[
(C_f\,\delta D[\text{bracket in (2)}])^T
       =-C_f\,\delta D[\text{bracket in (2)}].
\]
Consequently \(C_f(D_\tau+Q^\sharp Q)\) is skew. This is an identity of
the full original matrices, not an operation changing their field
space.

## 2. Complete Schur formula, including every repeated even mark

Set \(L_\tau=D_\tau+Q^\sharp Q\) and \(G_\tau=L_\tau^{-1}\).
The sources are used at sufficiently small coefficient radii below;
equivalently each finite coefficient identity can first be read in
the finite real jet algebra at \(\tau=0\).
The exact pre-Haar polynomial is
\[
\begin{aligned}
&3^{-6V_c}
 \exp\!\left[\sum_{x,\mu,\nu}\tau_{x,\mu\nu}
          (T^{\mathrm g}_{\mu\nu}
                  +T^{\mathrm{Haar}}_{\mu\nu})(x)\right]
 \operatorname{Pf}(C_fL_\tau)\\
&\quad\times
 \exp\!\left[
 \frac32\chi^TC_c(1-QG_\tau Q^\sharp)\chi
 +\sqrt3\,\eta^TFG_\tau Q^\sharp\chi
 +\frac12\eta^TFG_\tau C_f^{-1}F^T\eta\right].
\end{aligned}
\tag{7}
\]
It is multiplied by the unchanged physical gauge weight and then
integrated on the original complete hard fiber. All original orbit
Haar variables are retained for arbitrary gauge-dependent external
rows.

Let the written sum of \(\tau\) times (2) be denoted by the displayed
expression itself, without changing its sign. Then
\[
\begin{aligned}
G_\tau
 &=\sum_{n\ge0}
 \left(G\sum_{x,\mu,\nu}\tau_{x,\mu\nu}
                 \delta D[\text{bracket in (2)}]\right)^nG,\\
\frac{\operatorname{Pf}(C_fL_\tau)}
     {\operatorname{Pf}(C_fL)}
 &=\exp\!\left[
 -\frac12\sum_{n\ge1}\frac1n
 \operatorname{Tr}
 \left(G\sum_{x,\mu,\nu}\tau_{x,\mu\nu}
                  \delta D[\text{bracket in (2)}]\right)^n
 \right].
\end{aligned}
\tag{8}
\]
The ratio in (8) uses only the nonzero **lifted** Pfaffian on the
original admitted C04 domain. Its branch equals one at zero source.
There is no logarithm or quotient of an unlifted zero Pfaffian.
At non-real bookkeeping values it is the ordinary analytic trace
series, with no absolute value or real-part replacement.

For example, if \(i,j\) are two of the original stress labels, with
the expression \(\delta D_i\) meaning exactly (2) at that label,
\[
\begin{aligned}
\partial_{\tau_i}\partial_{\tau_j}G_\tau\big|_0
 &=G\delta D_iG\delta D_jG+
                  G\delta D_jG\delta D_iG,\\
\partial_{\tau_i}\partial_{\tau_j}
  \log\frac{\operatorname{Pf}(C_fL_\tau)}
                {\operatorname{Pf}(C_fL)}\bigg|_0
 &=-\frac14\operatorname{Tr}
     (G\delta D_iG\delta D_j+
                   G\delta D_jG\delta D_i).
\end{aligned}
\tag{9}
\]
The two labels may be identical. In that case the first line has its
factor two. At one label and any positive integer \(r\), the second
formula is exactly
\[
-\frac{(r-1)!}{2}\operatorname{Tr}(G\delta D_i)^r .
\tag{10}
\]
For distinct ordered labels the corresponding expression is
\(-1/(2r)\) times the sum of the traces over every permutation of
the \(r\) labels. The coefficient of any further original source
word follows from the *complete* last exponential in (7).
No product of first-mark insertions yields (9) or (10).

Equations (7)--(8) follow by completing the same fine Grassmann square
as C04 with \(L\) replaced by \(L_\tau\). Alternatively, both sides
are finite-polynomial Berezin identities coefficient by coefficient;
multiply by \(\operatorname{Pf}(C_fL)\) to remove the auxiliary
lifted quotient. Integrating every retained variable then gives
exactly the original stress-marked fine polynomial, because the
precision-\(3C_c\) block kernel is normalized. This argument includes
source-saturated sectors with zero massless vacuum coefficient.

## 3. A genuine connected-support supplier for (2)

A pointwise matrix norm for (2) alone is insufficient here. Use the
smooth finite-chunk construction in the pinned C11 input, with
connected supports including both matrix endpoints, the stress bond,
its clover leaves, and every fine/coarse response attachment.
Use the sum of its maximum row/column network norm and its
both-endpoint path-site-rooted network norm. This sum is
submultiplicative: anchoring a product root in either factor gives
the two terms in the anchored product rule.

Convert every twelve-by-twelve block to the sum of its absolute
entries if necessary. The conversion costs at most
\(12\sqrt{12}<48\). Charge conjugation acts by signed coordinate
permutations in the inherited spinor convention. Let
\(\mathfrak g\) and \(q\) denote the inherited constants enlarged
once to dominate these combined norms of \(G\) and \(Q,Q^\sharp\).
The weighted norm of \(F\) includes its original source radii and
both its endpoints and all original gauge dependencies. Fixed
fine-to-coarse rooting costs at most 81, as in E08, and is included
in these constants. This convention never identifies two external
coordinates at the same physical site.

Here is a constructive pre-integration value of the additional
constant \(K_T\). In the actual sign expansion put
\(B=1-H^2/M^2\), using the existing \(M\) larger than the uniform
norm of \(H\). At an admitted tuple \(0\le B\le q_*<1\).
Enlarge the *fixed* chunk length \(N\), before choosing the final
support exponent, so the smooth guarded \(B^N\) has combined norm
\(q_N<1/8\). This is possible: the complete anchored count costs
only a fixed polynomial in \(N\), whereas its admitted operator
bound is \(q_*^N\); the smooth block cap costs a fixed dimension
factor. Choose the positive support exponent small enough after
this choice. All exact original operator sums are unchanged.

Differentiate each finite guarded chunk once with respect to
\[
H\longmapsto H+
       \sum_{x,\mu,\nu}\tau_{x,\mu\nu}
                      [\text{bracket in (2)}].
\]
The derivative is taken before setting \(\tau=0\). The guard equals
one on a neighborhood of every actual admitted block, so the
derivative agrees there with the derivative of the original finite
polynomial. Its value and all required finite real derivatives are
globally bounded on every artificial compact tuple used in the gas.
The added support is precisely the finite marked bracket and its
connections through that finite polynomial. The bracket has at most
six matrix support sites and norm \(121/120\) on the actual admitted
field. On arbitrary compact clipped link tuples the safe norm two
follows from the same literal hop and clover formula. Thus its
global finite-word bounds are inputs, not a presumed stress estimate.

For \(0\le r<N\), let the norms of
\((B^r)_{\rm guard}\), its displayed derivative,
\((H/M)_{\rm guard}\), and its displayed derivative be evaluated by
their actual finite words, smooth caps, and the stated local source
density. Then one valid bound is
\[
\begin{aligned}
K_T\le\frac12\sum_{r=0}^{N-1}\bigg[
&\frac{\|\partial_\tau(H/M)_{\rm guard}\|
                     \|(B^r)_{\rm guard}\|
       +\|(H/M)_{\rm guard}\|
                     \|\partial_\tau(B^r)_{\rm guard}\|}
                         {1-q_N}\\
&+\frac{\|(H/M)_{\rm guard}\|
           \|\partial_\tau(B^N)_{\rm guard}\|
           \|(B^r)_{\rm guard}\|}
                         {(1-q_N)^2}\bigg].
\end{aligned}
\tag{11}
\]
The derivative norm sums all stress labels with their declared
local weights. It is an anchored coefficient norm, not a single
matrix-element supremum.

To prove (11), use
\(\operatorname{sign}H=(H/M)\sum_{\ell\ge0}c_\ell B^\ell\),
\(c_\ell=4^{-\ell}\binom{2\ell}{\ell}\le1\), and
\(\ell=Nm+r\). Differentiating the prefix, the residue, or one of
the \(m\) chunks gives respectively the geometric sums
\[
\sum_{m\ge0}q_N^m=\frac1{1-q_N},
\qquad
\sum_{m\ge1}m q_N^{m-1}=\frac1{(1-q_N)^2}.
\]
The half in (11) is the donor half in (1). Each differentiated
network still contains the actual marked bond and both endpoints.
On forbidden artificial tuples the sum need not be the derivative
of any matrix sign; the original Haar/collar factors stay exact and
zero on their original forbidden fields.

The same construction supplies \(K_T\) at every prescribed finite
real coarse-jet order. Differentiate a finite number of finite-word
factors and use the already proved stationary/whitener response
trees. Marking \(j\) factors inserts only finite powers of \(m\);
their sums are the exact rational functions obtained from
\((q_N\partial_{q_N})^j(1-q_N)^{-1}\). No geometric tail is cut
from the operator.

## 4. Explicit source radius and full fine-output budget

Give each local stress source radius \(h_{\tau}=g^2\epsilon\);
for additional nonuniform local weights multiply this by their
specified weights. At this radius
\[
\left\|G\sum\tau\,\delta D[\text{bracket in (2)}]\right\|
 \le \epsilon g_0^2\mathfrak g K_T=:y .
\]
Choose \(y\le1/4\). Then every same-support power in (8) converges
absolutely, and
\[
\begin{aligned}
\|G_\tau\|&\le\frac{4\mathfrak g}{3},&
\|G_\tau-G\|&\le\mathfrak g\frac{y}{1-y},\\
\left\|\log\frac{\operatorname{Pf}(C_fL_\tau)}
                       {\operatorname{Pf}(C_fL)}\right\|_{\rm rooted}
 &\le6\,\frac{y}{1-y}.
\end{aligned}
\tag{12}
\]
The factor six safely includes half the twelve-coordinate trace.
With the absolute-entry convention it can be reduced, but no
reduction is used. Closing the endpoints of a network in a trace
costs the anchored norm, so (12) contains no volume factor.

At retained radius two the change of the full three-block exponent
in (7) has norm at most
\[
\mathfrak g\left(
 6q^2+2\sqrt3\,q\|F\|+\frac12\|F\|^2\right)
                       \frac{y}{1-y}.
\tag{13}
\]
This follows separately from \(\chi\chi\), \(\eta\chi\), and
\(\eta\eta\), with their coefficients \(3/2,\sqrt3,1/2\).
Both source endpoints are present in the last term. Its higher
original-source coefficients arise from its full exponential.

Let \(K_{\rm g}\) be the raw rooted finite-word bound for the
endpoint-averaged curvature bracket multiplying (4), and let
\(K_{\rm Haar}\) be that of (5). Both are evaluated before any
fine integration, with all stress labels and their local source
weights included. Their finite-word enumerations use at most two
clovers or one plaquette, all sixteen \(\mu,\nu\) values, the two
bond endpoints, and the at-most-81 coarse-root choices. For unit
local stress weights the safe common bound
\[
K_{\rm g}+K_{\rm Haar}
 \le 2^{64}e^{625s+180\rho}
\tag{14}
\]
uses the same five-by-five-by-five-by-five patch, smooth compact
word convention, and coarse-root conversion as E08 (7a).
The largest gauge-stress word has eight fundamental link factors
before the hard last-link substitution and at most twenty-four
after it; its real word coefficient factor is at most
\(e^{72\rho}\), below the factor in (14). The finite term and
root counts are smaller than those in that E08 enumeration.
At higher real jet orders use the literal differentiated word
sums; no bound on an unknown quantum stress is being assumed.

The entire scalar source budget is at most
\[
\epsilon\left[
 \left(1+g_0^2\frac{\int(X_1f)^2\,dU}{w(1)}\right)K_{\rm g}
                +g_0^2K_{\rm Haar}\right].
\tag{15}
\]
The original \(g^{-2}\) in (4) is paid exactly by \(h_\tau=g^2\epsilon\).
There is no claim that unscaled stress insertions have a
coupling-independent radius.

Combine the square bracket in (15) with
\[
\frac43\,g_0^2\mathfrak g K_T
 \left[6+\mathfrak g
       \left(6q^2+2\sqrt3\,q\|F\|+\frac12\|F\|^2\right)\right]
\tag{16}
\]
and call the resulting finite input constant \(K_*\).
Equations (12)--(15) bound the complete extra pre-Haar logarithm
by \(\epsilon K_*\). These constants are uniform in volume and
\(0<g\le g_0\) on the stated original intrinsic domain.

## 5. The exact compact gauge integral and reference scalar

Fix the unmarked C11/C13 scalar factor and the original unmarked
reference quadratic in their correct positions. In particular keep
the factor
\[
\begin{aligned}
3^{-6V_c}e^{486\beta V_c}g^{720V_c}
 (2\pi)^{360V_c}\det T_J\,p^{240V_c}
 e^{-S_B(v^*)/g^2}
 \prod_e J(v_e^*)\prod_p w(P_p(v^*))
                   \operatorname{Pf}(C_fL_{v^*})
\end{aligned}
\tag{17}
\]
from the complete real-output source. It has no stress dependence.
Every term of (12), (13), and (15), including its reference value,
stays **inside** the full gas as an additional even source atom.
For arbitrary external rows, all original orbit-dependent mixed
and source-contact blocks also stay in their actual normalized
product-Haar integral; none is replaced by its identity-orbit value.

Choose the inherited unmarked, original-source, and real-jet
primitive budget at most \(3a_{\rm gas}/16\), exactly as in E08.
The support exponent in (11)--(16) is taken with the C11 tree
reserve already paid. Take
\[
\epsilon\le
\min\left\{
 1,\ \frac1{4\mathfrak g g_0^2\max(K_T,1)},\
 \frac1{2\max(K_*,1)},\
 \frac{a_{\rm gas}}{64\max(K_*,1)}
\right\}.
\tag{18}
\]
For each additional even logarithmic atom the exact factor is
its full exponential. Since its coefficient norm is at most
\(\epsilon K_*\le1/2\), the norm of that factor minus one is at
most twice the atom norm. Thus the entire new primitive budget
is at most \(a_{\rm gas}/32\), and the total is
\[
3a_{\rm gas}/16+a_{\rm gas}/32
       =7a_{\rm gas}/32<a_{\rm gas}/4.
\tag{19}
\]
This uses the full exponential of each atom, including all its
same-support powers. There is no replacement by \(1+\tau T\).

Keep the complete original good/bad disintegration, its full
compatibility relation, and every original fine rough factor.
The new guarded source atoms are bounded on all artificial
tuples and can be estimated outside the unchanged simultaneous
rough integral. The existing connected-tree argument therefore
bounds the complete logarithm of the stress-marked gas by
\(a_{\rm gas}\) in the same full Grassmann coefficient norm and
a positive rooted support exponent. Only that logarithm is bounded
by \(a_{\rm gas}\); the extensive absolute reference logarithm
(17) is still retained separately with its original rooted costs.

The quotient of the marked block density by its original
source-free conditional scalar is consequently one well-defined
full exterior series. The generating **absolute** logarithm is the
sum of (17), its legitimate unmarked reference polynomial, and
the complete marked gas logarithm. It is not normalized separately
for different stresses, currents, or spectators.

For a prescribed finite coarse-link derivative order, the preceding
argument extends by the exact real-jet construction. A derivative
of a finite marked word or chunk inserts a bounded response tree.
At most \(j\) affine Gaussian factors occur at total real order
\(j\), independent of the number of undifferentiated stress sources.
Their coefficients are summed by the convergent geometric series
in (8), with the corresponding finite word-length powers.
With the existing strict remaining precision \(\lambda\) and
whitener dependence size \(\kappa_J\), the explicit extra moment
factor is the E08 factor
\[
2^{2j}
 \left[1+(j\kappa_J)^j j!(4/\lambda)^j\right]
                     e^{\lambda r^2j\kappa_J/4}.
\tag{20}
\]
Define the primitive response constant by differentiating the
actual words and the convergent series (8), dividing order \(j\)
by \(j!\), and stripping only these affine Gaussian factors.
Multiply that finite pre-integration constant by (20), and sum
with \((2\rho)^j\) for \(j\le k\). This gives the literal
finite-order replacement for \(K_*\) in (18). It involves only
the pinned stationary/whitener trees, finite guard derivatives,
and rational geometric sums, not a target stress norm. Reducing
\(\rho,\epsilon\) satisfies (19). The inherited fixed-order C11
threshold choices are made after these finite budgets are fixed.
No holomorphic continuation of the physical collar is used.

## 6. Joint coefficients, coincidence, and the interface to nonlinear contacts

For a mixed coefficient with at least one stress source, the
unmarked reference factor has zero stress derivative. The coefficient
is therefore bounded by the marked gas norm. If a multiindex
\(\alpha\) counts the commuting stress differentiations, exact
coefficient extraction gives
\[
\left\|\partial_\tau^\alpha
          \log\rho_b[e^{\eta^TF\lambda+\sum\tau T}]
                    \big|_{\tau=0}\right\|
 \le a_{\rm gas}\,\alpha!\!
                  \prod_i(g^2\epsilon\,w_i)^{-\alpha_i}.
\tag{21}
\]
Here \(w_i\) are the declared positive local source weights; omit
them for unit weights. If further original Grassmann coefficients
are extracted, multiply by their actual inverse source radii;
there is no Grassmann factorial and their original ordering remains.
The full current-only coefficients additionally include their
already bounded original reference polynomial. Physical powers of
spacing, and any field rescaling, multiply (21) exactly as in the
source definitions and are not absorbed into a uniform continuum
claim.

Coincident supports, \(\alpha_i\ge2\), and noncommuting matrix
orders are explicitly covered by (8)--(10). Restricting to a
subfamily by setting other sources to zero commutes with (7),
(8), and the absolutely convergent gauge integration. Complex
conjugation and the original real Majorana source signs follow
from the same original Berezin polynomial. No separate
normalization is chosen for a source subfamily.

For a further finite polynomial contact insertion, the unchanged
fine Gaussian data available to the separate contact supplier are
\[
\begin{aligned}
&\text{current-first centered covariance}=-G_\tau C_f^{-1},\\
&\text{complete mean}
  =\sqrt3\,G_\tau Q^\sharp\chi+G_\tau C_f^{-1}F^T\eta,\\
&\|G_\tau C_f^{-1}\|\le4\mathfrak g/3 .
\end{aligned}
\tag{22}
\]
In the E08 twelve-coordinate row convention, a safe complete mean
bound at retained radius two is
\[
\frac43\,4(2\sqrt3\,\mathfrak g q+\mathfrak g\|F\|).
\tag{23}
\]
The same full scalar, original Haar fibers and strict simultaneous
rough precision remain available. Equation (22) alone is not a
bound on arbitrary nonlinear contact products; the separate
fermionic forest/finite contact argument must keep all their
same-support products and its degree-dependent constants.

## 7. Verification and exact scope

The companion checker compares every coefficient of literal finite
Berezin integrals to (7), including two independent even stress
sources, repeated powers of one stress source, the mixed/contact
Schur terms, noncommuting marked matrices, and a source-saturated
unlifted kernel. It also checks the half-overlap algebra in the
declared exact finite fixtures and the arithmetic of (11)--(21).
The fixtures test algebra, source signs and normalization. They
do not substitute for the volume-independent guarded-network and
compact-gauge arguments above.

The complete coefficient checker passes 6,929 exact rational
assertions. A separate checker imports the immutable original
stress fixture and verifies (6) and the whole bracket in (2) on
all 192 site/spin/color coordinates, all 64 links, and all four
directions of its thermal two-by-two-by-two-by-two lattice:
583 exact transpose assertions. The source audit verifies all
18 immutable input blobs, including the actual November donor.
Reproduction commands and source-cache requirements are recorded
in the accompanying README.

An initial draft of the second line of (9) had twice its correct
coefficient. Distinct readers found the inconsistency with (10).
It is corrected to minus one quarter times the two ordered traces;
the literal finite-Pfaffian logarithm test now explicitly rejects
the erroneous minus-one-half coefficient. This correction changes
no inherited source or normalization.

The complete physical source normalization after the remaining
retained Berezin integral is still missing. The theorem does not
extend a conditional logarithm across a coarse-support boundary
where its scalar can vanish. It does not control that complementary
coarse contribution, establish irrelevant scaling, calibrate a
physical stress normalization, supply the nonlinear source
Legendre inverse in a uniform norm, or remove the original Ward
and translation residuals. Those separate obligations remain in
the original E08, E13, E14 and E16 criteria.

The precise novelty is the all-order **quadratic stress**
deformation and its common actual compact-block bound with the
full original sources. The original C11 source class already
included all linear currents, E08 bounded one distinguished
insertion, and E13 already supplied formal ordered further marks.
Those results are not re-awarded here.

