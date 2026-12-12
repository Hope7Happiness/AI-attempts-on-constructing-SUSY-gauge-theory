# A uniform even-coupling remainder for the complete first overlap block

Author: ChatGPT GPT-6 Astra Pro, internal AI agent /root/overlap_dec10.
Human operator: Li Botao (李博滔). Date: 10 December 2026, Asia/Shanghai.
Issue: [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Route: adjoint overlap. Existing criteria: C13, C15, C16.
Input research main: bd345f8212dc5bd2f684d497edde3888f98a10cb.
The joint contact packet da528642b862ce2608d36c123a77755203a65404
is preserved. This separate note requests no scoring change.

**Draft for distinct analytic review.** The result below concerns the original
first conditional block on the fixed intrinsic coarse domain. It does not
establish physical next-input membership or a renormalization recursion.
The analytic argument, its source hypotheses, and the finite checker have
different scopes.

## 1. Exact input and statement

Use the full half-normalized adjoint overlap operator, the original
antiperiodic temporal seam, every Majorana coordinate, and every original
left source. All notation in the displayed source polynomial is that of C04:

\[
 L=D+Q^\sharp Q,\qquad G=L^{-1},\qquad H=GC_f^{-1},
 \qquad M=\sqrt3GQ^\sharp,\qquad
 A_c=3C_c(1-QGQ^\sharp),
\]
\[
 3^{-6V_c}\operatorname{Pf}(C_fL)
 \exp\left[
 \frac12\chi^TA_c\chi+\eta^TFM\chi+
                       \frac12\eta^TFHF^T\eta\right].             \tag{1}
\]

The field has not been replaced by a determinant square or by a reduced
spinor family. The lifted inverse in (1), including at mass zero, is the
one in C04. There is no inverse of the unlifted physical operator.

The analytic inputs are the actual intrinsic hard-fiber geometry,
guarded finite-chunk networks, complete compact real gas, and fixed-order
real coarse jets listed in the source table below. Fix one finite
coarse-jet order k and the intrinsic domain theta(B) <= theta_0/2. Fix the
original bare mass at m=0 throughout every coupling derivative; D in (1)
is the original massless half-overlap operator. Its lifted gap is the C04
gap. The raw source definitions and the coarse field are held fixed as g
varies. No arbitrary mass path or explicit odd coupling dependence of a
source is included in the evenness assertion. Choose all guards, the positive finite polynomial
T_J, the good radius r, the spatial reserves, source radii, and a
sufficiently small g_0 once. They are independent of volume and of
g in [-g_0,g_0]. The original first input has no additional interaction.
No assertion about additional g-dependent inputs is made: bounded first
two derivatives alone would not imply their required evenness.

The expression "complete gas" below is the exact gas after factoring the
scalar in (2) and the orbit-independent retained reference quadratic.
Arbitrary original source rows remain inside the orbit integral.
The logarithm means the positive scalar branch and its exact nilpotent
extension. Its norm is the original connected, rooted, all-Grassmann-degree
coefficient norm, with its real coarse jets through order k, retained
radius h_chi=2 as in C13, and fixed positive original-source radii.
The retained radius is not subsequently decreased in selecting the
primitive budgets. Every support is measured in the same coarse-site units
as that gas. Gaussian coordinate supports and mark attachment paths are
counted by the existing fine-to-coarse incidence constants.

There are finite explicitly assembled primitive derivative budgets
N_1,N_2, described in Sections 3--5. With the existing gas constant
0<a<=1, choose the coupling-mark radius

\[
 r_g=\min\left\{1,\frac{a}{128(1+N_1+N_2)}\right\}.
\]

Then the complete gas is twice continuously real differentiable at g=0,
and, uniformly on the declared real coarse domain and in the volume,

\[
 \left\|\partial_g^2\log(\mathrm{complete\ gas})(g)\right\|
       \le\frac{a}{r_g^2},\qquad
 \left\|\log(\mathrm{complete\ gas})(g)
             -\log(\mathrm{complete\ gas})(0)\right\|
       \le\frac{a\,g^2}{2r_g^2}.                               \tag{R}
\]

All source and retained degrees occur in this same inequality.
The proof is a uniform derivative estimate for the exact compact integral.
Evenness alone would not prove (R).

## 2. Every scalar factor and the actual stationary endpoint

Let v* be the true stationary free-log center for the physical Wilson
action S_B. It depends on B, not on g. The exact change of variables is
u=gT_J phi. Use the original 240 independent free links per coarse
cell and all 80 root-fixed orbit variables. There are 720 real free-log
coordinates per coarse cell. The exact scalar outside the gas is

\[
\begin{aligned}
&3^{-6V_c}e^{486\beta V_c}
 g^{720V_c}(2\pi)^{360V_c}\det T_J\,p^{240V_c}
 e^{-S_B(v*)/g^2}\\
&\qquad{}\times
 \prod_{e\ {\rm free}}J(v_e^*)
 \prod_{p\ {\rm fine}}w(P_p(v*))
 \operatorname{Pf}(C_fL_{v*}),\qquad \beta=4/g^2 .              \tag{2}
\end{aligned}
\]

Here J is the density of the same normalized Haar measure and p is the
probability of the fixed good ball in one three-dimensional standard
Gaussian. Both conventions are those of the C13 source. Formula (R) is
not a bounded derivative assertion about log g or S_B(v*)/g^2 in (2).
Those exact physical factors are retained before comparison.

Write B_f=D_v^2 S_B(v*) and K_J=T_J^TB_fT_J-1, as in the real-jet
supplier. At g=0 every scalar Taylor remainder is zero, and all reference
Haar, collar, and lifted Pfaffian ratios are one. The exact sum over all
good/bad choices therefore gives

\[
 p^{240V_c}\int(\mathrm{good/bad\ disintegration})
                 e^{-\phi^TK_J\phi/2}
 =\int d\gamma(\phi)e^{-\phi^TK_J\phi/2}
 =\det(1+K_J)^{-1/2}.                                       \tag{3}
\]

The positivity and exact finite-polynomial choice of T_J imply

\[
 \det T_J\,\det(1+K_J)^{-1/2}
 =\frac{\det T_J}{\sqrt{\det(T_J^TB_fT_J)}}
 =(\det B_f)^{-1/2}.                                        \tag{4}
\]

Thus the full stationary expression, with all scalar factors, is

\[
\begin{aligned}
&3^{-6V_c}e^{486\beta V_c}g^{720V_c}(2\pi)^{360V_c}
 e^{-S_B(v*)/g^2}
 \frac{\displaystyle
 \prod_eJ(v_e^*)\prod_pw(P_p(v*))
 \operatorname{Pf}(C_fL_{v*})}
 {\sqrt{\det D_v^2S_B(v*)}}\\
&\quad{}\times
 \int\prod_{\omega=1}^{80V_c}dH(\omega)\
 \exp\left[
 \frac12\chi^TA_{c,v*}\chi+
 \eta^TF_\omega(v*)M_{v*}\chi+
 \frac12\eta^TF_\omega(v*)H_{v*}F_\omega(v*)^T\eta\right].
                                                               \tag{5}
\end{aligned}
\]

The label omega in (5) runs through the original orbit variables; the
integrand uses their actual transformed source rows. Probability-Haar
integration preserves the coefficient bound. For physical covariant row
words it cancels under the exact original fermion change of variables.
For arbitrary rows its full integral remains, and can already generate
source degrees above two at g=0. It must not be replaced by the exponential
at one chosen orbit.

The exact full density is (5) multiplied by
exp[log(complete gas)(g)-log(complete gas)(0)]. This is an identity in
the complete even algebra, since the scalar body at the endpoint is
nonzero. It does not divide by the subsequently integrated physical
vacuum denominator.

## 3. Local cancellation before differentiating in g

The intrinsic geometry proves the exact identity

\[
 S_B(v*+u)-S_B(v*)=\sum_p[G_p(u)+H_p(u)],
\]

because the sum of every physical local linear term vanishes by the
complete stationary equation. Each H_p has zero value and derivative
at zero. The positive local R_e,R_p of the real-gas proof also vanish to
second order and retain their original nonnegative extensions.

For any one of these actual smooth local atoms, write R for the atom
only within this paragraph, and put v=T_J phi. Taylor's integral identity
on its global smooth real extension gives, including its continuous
definition at g=0,

\[
 \frac{R(gv)}{g^2}
   =\int_0^1(1-t)D^2R(tgv)[v,v]\,dt,                         \tag{6}
\]
\[
 \partial_g\frac{R(gv)}{g^2}
   =\int_0^1t(1-t)D^3R(tgv)[v,v,v]\,dt,
 \quad
 \partial_g^2\frac{R(gv)}{g^2}
   =\int_0^1t^2(1-t)D^4R(tgv)[v,v,v,v]\,dt.                \tag{7}
\]

The g-independent quadratic subtraction in the exact gas has zero
coupling derivative. If M_3,M_4 denote the actual local tensor bounds
of these derivatives, (7) is bounded respectively by

\[
 \frac{M_3}{6}|v|^3,\qquad \frac{M_4}{12}|v|^4.             \tag{8}
\]

For the exponential of the negative Taylor remainder, the second
derivative has the original exponential factor times its squared
first derivative minus its second derivative. Its absolute polynomial
envelope is therefore

\[
 \frac{M_3^2}{36}|v|^6+\frac{M_4}{12}|v|^4.                \tag{9}
\]

The degree-six term is present even for two coincident derivative
occurrences. It is not bounded by two unrelated Gaussian integrals.

These formulas hold on the entire auxiliary extension used in the
exact gas. Its positive atoms remain nonnegative after smooth radial
clipping; all derivatives of the fixed clipped local functions have
finite bounds. Its true Haar/collar factors still set forbidden physical
tuples to zero. The compact-log auxiliary factor is identically one on
a uniform neighborhood of every actually supported tuple and vanishes
before the logarithm slash, exactly as in the real-jet source. Consequently
there is no derivative of a moving hard coordinate boundary.

Every marked Haar, auxiliary chart, and physical w factor is differentiated
directly as a smooth factor. No division by a vanishing w occurs.
Only their fixed reference values at v*, uniformly bounded away from
zero, are divided out. The bad event |phi_e|>r and the restricted Gaussian
are independent of g, so they have no coupling derivatives.

Guarded finite entries are smooth globally. At most two coupling
derivatives replace at most two entry factors in each actual network by
their finite derivatives and the corresponding factors of T_J phi.
All remaining chunks retain their original geometric smallness. The
same statement holds for the full lifted log Pfaffian, the retained
block, and both original source blocks in (1). It never substitutes
an unlifted inverse. A fixed real coarse jet adds the stationary-center
and T_J response trees already proved in the real-jet supplier.

## 4. One shared rough precision estimate

First differentiate individual primitive factors, distribute all finite
marks by the ordinary product rule, and expand the finite T_J contractions
and local tensor arguments. This gives localized monomials with exact
coefficients. In a term carrying at most k coarse marks and two coupling
marks, the total number of Gaussian coordinate factors is at most
3(k+2). The sharper degrees for the two coupling marks alone are the
3,4,6 in (8)--(9). Mark attachment paths do not introduce Gaussian
variables. Word-position choices remain attached to their actual
primitive and are summed only after this localization.

To verify the total-degree bound, an order-ell mixed derivative of a
single centered scalar exponent has Gaussian degree at most ell+2,
by (6)--(7) and the finite coarse chain rule. A product of b nonzero
derivative blocks with total order ell has degree at most ell+2b<=3ell.
Across a complete term ell<=k+2. Direct Haar, collar, and guarded network
derivatives have no larger degree. This argument applies to every
fixed k, including the large fixed order used on small tori.

Take the existing simultaneous positive-cut rough bound before these
polynomial factors, and decrease its stated precision to 0<lambda<=1.
It supplies exp[-lambda sum_{e in X}|phi_e|^2/2] for every actual selected
rough union X. This bound keeps every original positive R factor inside
its exact rough integral. Marking it multiplies that same factor by (8)
or (9); it does not remove its positive-cut charge.

For a localized monomial of total degree q, combine all powers belonging
to each marked site before estimating them. If n_e is that multiplicity,
then, with D its distinct marked-site set,

\[
 \prod_{e\in D}|\phi_e|^{n_e}
 \le q!(1+8/\lambda)^q
       \exp\left[\frac{\lambda}{8}
                      \sum_{e\in D}|\phi_e|^2\right],
 \qquad\sum_e n_e=q.                                      \tag{10}
\]

Indeed |t|^n <= (1+t^2)^n, and the exponential series bounds
t^{2j} by j!(8/lambda)^j exp(lambda t^2/8). Multiply the resulting
bounds after combining repeated sites and use product_e n_e! <= q!.
There is just one exponential in (10), including when two cubic factors
have the identical support.

For the portion of D inside a rough union, the remaining Gaussian obeys

\[
 e^{-\lambda\sum_X|\phi|^2/2}
 e^{\lambda\sum_{D\cap X}|\phi|^2/8}
 \le e^{-\lambda\sum_X|\phi|^2/4}
      e^{-\lambda r^2|C|/8},                              \tag{11}
\]

on the original bad sites C. The first factor is integrable with a
fixed per-site cost; the second retains a bad-tail charge at every
original bad site, including marked bad sites. Absorb only that fixed
integration cost into the original C_* per bad anchor, using
|X_C|<=K_*|C|. No global volume factor appears.

Outside rough unions, integrate the additional marked sites against
their normalized good Gaussian. Since p>=1/2 and lambda<=1, the extra
exponential in (10) has integral at most
2(1-lambda/4)^(-3/2)<4 per distinct site. Thus one complete marked
monomial costs at most

\[
 4^q q!(1+8/\lambda)^q,\qquad q\le3(k+2),                  \tag{12}
\]

besides its own exact coefficient and attachment weights. This is
one common precision allocation for both coupling derivatives and
all prescribed coarse jets. It is independent of volume and g.
The original product-Haar orbit integral is a contraction of this
same coefficient norm and costs no Gaussian precision.

For passage to multiplicative primitive envelopes, use the single
universal constant

\[
 4^{3(k+2)}[3(k+2)]!(1+8/\lambda)^{3(k+2)}.                 \tag{12a}
\]

Multiply every primitive envelope with at least one coarse or coupling
mark by (12a), even if its own monomial has smaller degree or degree
zero. If a global marked term has b>=1 marked primitives, the product
of their assigned constants is the b-th power of (12a), which dominates
the one shared moment bound (12) for that entire term. No exponential
precision factor is separately assigned to those primitives: (10)--(11)
is applied once to the union of the complete term's marked monomials.
This gives a multiplicative positive majorant even when distinct marked
primitives meet the same rough component. Terms with no marks use the
same weakened rough envelope: every rough primitive, marked or unmarked,
is assigned the tail and the enlarged per-anchor integration constant
in (11), because a marked good or long factor can place Gaussian
coordinates in an otherwise unmarked rough primitive. Thus for each
selected labelled family, its full integrated marked monomial is at
most the product of those rough envelopes, its unmarked good/long
suprema, its marked coefficient/attachment envelopes, and one (12a)
for each marked primitive. This is the factorized inequality used in
the joined gas.

## 5. Actual primitive derivative budgets and the connected logarithm

Here are constructive definitions of N_1,N_2. They are made before
a connected gas or logarithm is summed.

For each exact primitive label of the original bad-set decomposition,
differentiate j=1 or j=2 times in g and through the prescribed real
coarse jets. Expand the product-rule locations and the finite tensors
as in Section 4. Retain the actual full support, coarse attachment
paths, original row weights, and every scalar and exterior coefficient.
Replace the complete monomial cost by the multiplicative assignment
(12a), each marked finite
word by its actual compact derivative norm, and each unmarked long
chunk by its original geometric norm. For a rough primitive use (11)
and its original finite-incidence scalar/source bound. Sum these
positive envelopes with the existing exp[(s+2a)|support|] weight,
rooted at any physical or attachment site. Their two suprema are
N_1 and N_2. These suprema and the unmarked budget are assembled directly
at coarse-cell roots: sum every free-link, orbit, source-row, whitening
and attachment incidence belonging to that cell. A site-rooted imported
bound is summed over its 81 fine sites; an oriented-link-rooted bound
is summed over all its 324 oriented link slots, including the actual 240
free links. The 80 orbit variables and every row attachment keep their
actual lists. The connected support used in the exponential weight is
the union of all touched coarse cells. No microscopic root bound is
copied as a coarse-cell root bound. The occurrence factorial is the
ordinary derivative factorial; the second derivative includes both
product orders.

The finiteness of these definitions is a consequence of the following
specific bounds, not an extra hypothesis on the quantum output.

* Finite local labels have bounded incidence, finite smooth derivative
  tensors on their fixed extended charts, and a fixed finite range
  after T_J. Their sums are finite constants of those actual lists.
* A guarded network of length ell acquires at most a polynomial of
  degree k+j in ell+1 from the differentiated positions. For its fixed
  ratio 0<q_N<1, every such sum is exactly bounded by a fixed multiple of
  [(q_N d/dq_N)+1]^(k+j)(1-q_N)^(-1). A small fixed loss of the old
  exponential reserve pays attachment and whitening paths. This is
  independent of ell, g, volume, or Grassmann degree.
* The stationary response trees and differentiated T_J factors have
  the path-site anchored bounds of Sections 2--4 of the real-jet source.
  Apply those bounds to each finite derivative distribution before the
  primitive root sum. They create no new compatibility condition.
* For a rough component of n bad anchors, there are at most a fixed
  constant times n^(k+j) derivative-location choices. If Delta is the
  fixed degree of the bad-anchor adjacency graph, a depth-first
  traversal bounds its rooted animal count by
  [4 max(1,Delta)^2]^n. The original shell-root incidence costs K_*.
  Choose the original fixed r with strict spare tail so that
  4 max(1,Delta)^2 exp[C_*+(s+2a)K_* -lambda r^2/8] <=1/4.
  Its marked rooted sum is then bounded by the actual finite derivative
  and attachment constants times
  K_* sum_{n>=1} n^(k+j+1)4^(-n).
  This last sum is the finite number
  K_*[(x d/dx)^(k+j+1)(x/(1-x))]_{x=1/4}.

The finite constants in these four items are products and sums of the
finite word derivative norms, original row derivative budgets, (12),
the actual bounded incidences, and the previously proved anchored tree
norms. Thus they give a direct recipe for an upper bound on each N_j
without computing or assuming a derivative of the integrated density.
All original source functions must have the finite gauge-derivative
budgets through k+2 used here; the original smooth physical row words
have them. An uncontrolled arbitrary function is not silently assigned
a normalized source radius.

The selection order is that of the existing gas: fix guards and their
tails, increase J, then select the network cutoff and r with the
displayed spare rough precision, and finally decrease g_0 for the
good local factors. All polynomial J and r costs are selected before
g varies; the residual K_J still decreases exponentially in J.
Rechoose the original unmarked reserve using the weakened rough
envelopes (11) for every rough primitive, before marking any factor.
Choose the coarse-jet and original-source radii so the coupling-zero
marked primitive budget, with the amplified envelopes (12a), is at
most 3a/16. Its zero-coarse-mark part uses the original strict unmarked
reserve; all positive coarse-mark degrees can be made small by the
fixed coarse-jet radius. The old marked numeric bound is not imported
unchanged after modifying its envelopes. If necessary select the initial
unmarked reserve more strictly once; it does not vary with g.

Introduce two distinct commuting square-zero bookkeeping occurrences
tau_1,tau_2 and take the actual Taylor jet in g:

\[
 f(g+\tau_1+\tau_2)
 = f(g)+(\tau_1+\tau_2)f'(g)+\tau_1\tau_2 f''(g).          \tag{13}
\]

This is an identity in the finite real jet algebra. It invokes neither
complex g analyticity nor a continuation of the physical bump.
It keeps repeated derivatives of the same primitive. Give each tag
weight r_g. The total primitive budget is at most

\[
 \frac{3a}{16}+2r_gN_1+r_g^2N_2
 \le\frac{3a}{16}+\frac a{64}
 =\frac{13a}{64}<\frac a4.                                \tag{14}
\]

Use exactly the original primitive compatibility and the original
connected-tree majorant. Its scalar/exterior/finite-jet coefficient
norm is submultiplicative. Every tree attachment uses the same support
weight and the same a reserve as the original gas, so the complete
connected logarithm has norm at most a. Extraction of the
tau_1 tau_2 coefficient gives the first inequality of (R).

For finite label truncations, differentiated equality with the exact
compact integral follows from (6)--(12) and ordinary finite product
differentiation. The uniform summable envelopes just proved permit
the label limits and both coupling derivatives, including g=0.
Their continuity follows from pointwise smoothness and the same
dominated envelope. This establishes C^2 for the complete integrated
gas; it is not differentiation of only its good part.

## 6. Evenness and the exact remainder identity

Use raw original sources whose explicit coupling prefactors have not
yet been restored. In the rescaled full representation, changing
g to -g and phi to -phi leaves u=gT_J phi unchanged. The Gaussian,
every good/bad indicator, every orbit variable, every exact physical
factor, and all original source coefficients are preserved. The
Jacobian dimension is 720V_c, an even integer. Therefore the complete
reduced gas and its scalar-fixed logarithm are exactly even.

The C^2 assertion proved above, rather than evenness by itself, gives
partial_g log(complete gas)(0)=0. The Banach-valued integral Taylor
identity is consequently

\[
\begin{aligned}
&\log(\mathrm{complete\ gas})(g)
 -\log(\mathrm{complete\ gas})(0)\\
&\qquad =
 g^2\int_0^1(1-t)
       \partial_g^2\log(\mathrm{complete\ gas})(tg)\,dt .
\end{aligned}                                               \tag{15}
\]

Its norm is (R), with the exact coefficient 1/2. The statement also
holds after the physical lifted conditional scalar normalization:
the positive-field-degree coefficients are the same coefficients
already bounded in (R). The complete unnormalized scalar comparison
remains explicitly (2)--(5).

## 7. Existing extraction and physical scope

The 68 real-jet tests of the existing C13 matching map are linear.
For (16)--(17), take k>=4 on tori with all periods at least nine.
The coefficient symbols in these two formulas mean those existing tests
applied to the reduced logarithm log(complete gas)(g), whose endpoint
at zero is finite. Their differences are exactly the corrections to
the corresponding full physical coefficients relative to (5). In
particular the full gauge coefficient containing its classical g^(-2)
term is not assigned a finite value at g=0. Applying the existing
extraction bounds to (R) gives

\[
 |m_\Gamma(g)-m_\Gamma(0)|\le\frac{a g^2}{4r_g^2},
 \qquad
 |z_{\Gamma,\mu}(g)-z_{\Gamma,\mu}(0)|
          \le\frac{a g^2}{4a_{\rm support}r_g^2},             \tag{16}
\]
\[
 \sum_{p\le q}|c_{pq}(g)-c_{pq}(0)|
 \le\frac{81a g^2}{2r_g^2}
                   (462\rho^{-2}+30\rho^{-4}).             \tag{17}
\]

In (16), a_support is the positive support-exponent parameter called
a in the C13 extraction source, distinguished here only from the gas
tree parameter a. The scalar coefficient per coarse cell is bounded
by a g^2/(2r_g^2). Classical g^(-2) and exact normalization terms are
compared with their same values in (5), not relabeled as finite g=0
coefficients. On smaller tori use the exact dependent-basis bounds of
that source, choosing k>=419904 as required there.

At zero original sources the endpoint retained polynomial in (5) is
the full retained Gaussian, whose complete effective logarithm is
quadratic. Therefore the sum of the absolute values of all source-free
retained coefficients of degree at least four in the complete effective
logarithm,
with the original weights and 0<h_chi<=2, is bounded by

\[
 (h_\chi/2)^4\,\frac{a g^2}{2r_g^2}.                       \tag{18}
\]

This is an inequality for coefficients of the unchanged full effective
logarithm. The density exponential itself already has higher retained
coefficients at g=0; no g^2 claim is made about those coefficients.
No retained term is dropped. For arbitrary source rows the endpoint
orbit average in (5) must still be included, and its higher source
coefficients need not vanish. The complete difference is bounded by
(R) in every case.

For any raw coefficient actually covered by (R), a physical prefactor
g^(-p) is restored only after its coefficient has been extracted: its
resulting remainder bound is a g^(2-p)/(2r_g^2), with every explicit
spacing factor also restored. A canonical current's explicit g^(-1),
or a stress coefficient's g^(-2), must be counted in that price.
This is prefactor bookkeeping, not an assertion that a new stress-
deformed input has been included here. The frozen joint-stress packet
does not itself supply the mixed coupling derivatives needed to extend
(R) to its full scalar, quadratic and collar deformations. Those need
their own primitive interface. No g-independent physical current or
stress source radius is claimed by hiding their explicit factors.

C13 already bounded the complete remainder but supplied no g^2 gain.
The old compact-fiber Laplace result was fixed-volume on the native
four-corner route. The present bound is a volume-uniform overlap
supplier on its one declared intrinsic conditional domain.
It does not prove that the next actual quadratic and nonlinear output
satisfies the next input, control all coarsely integrated massless source
ratios, or solve a recursion with a fixed physical terminal condition.
Thus it supplies no additional C13, C15, or C16 credit.

## Source table

All references are immutable; historical PR268 suppliers retain their
historical availability.

| File | Commit | Git blob |
|---|---|---|
| C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md | 1d383577891aae0fb515c86c5817da9657528b94 | 8497573c13a93bec3cfa5aca769949ec03b0c01f |
| GUARDED_CHUNK_NETWORK_EXPANSION.md | 1d383577891aae0fb515c86c5817da9657528b94 | 076f60f1139c421823687f582f4d9afa046122e6 |
| EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md | 1d383577891aae0fb515c86c5817da9657528b94 | 2ab2e6d9431211000d31f548f6ea59e127593e75 |
| REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md | 1d383577891aae0fb515c86c5817da9657528b94 | bc584e9c0b2b13110dc5350ff4b01bfa2c514103 |
| intrinsic_hard_fiber_geometry.md | bd345f8212dc5bd2f684d497edde3888f98a10cb | a67850ec843abc8e7ffcdafa965e80ceb9f71194 |
| real_compact_input_stability.md | bd345f8212dc5bd2f684d497edde3888f98a10cb | 4f776fdb0ac84fb26cc9fa1ad52fb621f1919874 |
| full_real_output_extraction.md | bd345f8212dc5bd2f684d497edde3888f98a10cb | bc72f6c2bee444a82cdc8f815768874120553b2f |
| compact_fiber_laplace.md | bd345f8212dc5bd2f684d497edde3888f98a10cb | 66ebc32afb5f6137d4a9de65373760f9fa11bdcd |

The first four are under
n1/research/openai_november_reproduction_20261201/overlap/.
The next three are under
n1/research/overlap_adjoint_20261205/continuation40/uv/.
The last is under n1/research/stage30_20261124/perturbative/.
The donor full-operator source is
yang-mills-group/OpenAI-chiral-20261115 at
986dd35e0c0c930b90b0cd5886fb066ff7126be0,
YM/CF/Lattice/Overlap.lean, blob
87963f7dd352d0ef4ef29b075298251b2d95ad86.
