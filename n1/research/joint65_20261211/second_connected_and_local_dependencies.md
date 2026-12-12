# Second inherited Majorana connected integration and intrinsic finite-dependency reference

Human operator: Li Botao. Author: ChatGPT GPT-6.2, scheduled continuation,
11 December 2026. Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c
(merged PR #434). Existing workstreams #134, #270 and #305; C14, C15 and
C18 interfaces. Bounded scope: this note and its checker in the existing
joint65_20261211 packet. No ownership, original field, source, criterion,
or grade is changed.

**Draft for distinct analytic review.** There are three separate results:
(1) the actual second lifted Gaussian integral of the full translated
nonquadratic overlap logarithm has a small, all-degree connected
coefficient norm at fixed intrinsic background, for the source families
of the reviewed first-output supplier; the same lemma applies to the
hard Wilson quadratic with the stated extra interaction input;
(2) the actual original overlap first stationary center and its entire
classical action possess finite-functional-dependency coefficient
representations on the intrinsic domain, with an exponentially weighted
rooted norm; (3) the Wilson original signed vacuum admits a uniform
complete exterior-source bound throughout the existing shrinking
negative-mass tube, for the time-local Gram-majorized row class, by
a different local-mass insertion argument. None is a full C15
next-gauge-input theorem or an actual critical-trajectory proof.

## 1. The actual translated integral at fixed background

Keep exactly the signs, matrices, fields and every source block in
[the reviewed second lift](second_inherited_lift.md), equation (14).
In particular the covariance of the next normalized lifted Gaussian is
\[
 {\cal C}=-s L_2^{-1}C_1^{-1},
\quad
 T(\chi_2,\eta)=\sqrt3 L_2^{-1}Q_2^\dagger\chi_2+
                s L_2^{-1}C_1^{-1}M_1^T\eta .
\]
Here the sign s is the sign of that proof, not a support exponent.
The required additional logarithm is exactly
\[
 W(B,\chi_2,\eta)=\log\int d\mu_{\cal C}(\xi)
               \exp I(B,\xi+T(\chi_2,\eta),\eta).
 \tag{1}
\]
The inherited scalar, quadratic, mixed and contact terms of (14) are
outside this factor, and are all retained. Its scalar and every quadratic
coefficient must in turn be added to that exact reference. No Gaussian
approximation to I is made.

The following fixed-background version of the previously reviewed Wilson
connected-tree method is useful because it does not require an already
proved functional-dependency decomposition of the *integrated* inverse.
It gives a spatial support majorant only. In the estimates below a
support is a connected set of first-coarse sites containing all endpoints
of its assigned monomial; these sets need not contain all gauge
dependencies. Anchor the second-coarse and external tags on the first
coarse lattice as in the original forest/source supports. Work in the
complete canonical exterior basis at a fixed real B.

Use a positive support exponent a and fixed positive output radii for
all tags, including a fixed radius for the retained field chi_2. For
the moment let \({\cal C}\) and T be the *actual* matrices at this B.
Write \(K\ge1\) for an upper bound on \(\|{\cal C}\|_{\rm op}\), and
\(R=\sqrt K\). Assign each covariance or translation scalar entry a
deterministic connected path containing its endpoints (an on-site
entry uses the single site). These assignments count all seam signs
in the entry, not in its positive majorant. In the notation below
\(i,j\) denote full spin/color/site coordinates; an external source
coordinate has its assigned anchor. Put
\[
\begin{split}
 A&=\sup_i\sum_j |{\cal C}_{ij}|e^{a|P_{ij}|}/R^2,\\
 D&=\sup_x\sum_{i,j:P_{ij}\ni x}|{\cal C}_{ij}|e^{a|P_{ij}|}/R^2,\\
 L&=2R+\sup_i\sum_j |T_{ij}|r_j e^{a|P_{ij}|},\\
 U&=\sup_x\sum_{i,j:P_{ij}\ni x}|T_{ij}|r_j e^{a|P_{ij}|}.
\end{split}                                                    \tag{2}
\]
Here \(r_j\) is the specified radius of the output coordinate in the
linear map T, not a change of its physical normalization. Let
\(J=\max(1,A,D)\) and choose the input retained radius
\(h\ge\max(1,2L,U)\). Keep the input original-source radii equal to the
output original-source radii. The complete input rooted norm is
\[
 \epsilon=\sup_x\sum_{X\ni x}\sum_{I_X}
 |c_{X,I_X}(B)|e^{a|X|}
          h^{\deg_{\chi}I_X}\prod_{\eta_j\ {\rm in}\ I_X}r_j .
                                                               \tag{3}
\]
The sum is over *all* monomials, including arbitrary even mixed
parities. The same proof allows scalar and source-only atoms; the
actual I in (1) has zero scalar before this integration. The norm
can be taken with an exact supplied representation of I as a sum
of supported monomials. Uniform bounds may be taken over B after the
pointwise estimate; that is not a sum of compact suprema of actual
gauge-dependent coefficients.

**Claim.** If \(16J\epsilon\le1/2\), the complete logarithm (1) has
an absolutely convergent connected spatial representation (including
its scalar part) at weight \(e^{a|X|}\), and its rooted output
coefficient norm is at most \(6\epsilon\).

### 1.1 Exact translation and the root price

Expand the translation in (1) in every monomial, and attach the chosen
path to each translated slot. This is an exact finite multilinear
expansion of each monomial; no coefficient or field is discarded.
Give the remaining integrated coordinates the radius \(2R\), and
the output variables their radii \(r_j\). The sum of the norms of
the translated atoms rooted on an original support is at most
\(\epsilon\), because each translated slot costs at most L, with
\(L\le h\).

For a root on an inserted translation path, distinguish that path
and its integrated endpoint \(i\). The original atom contains the
site of \(i\). If its degree in the integrated field was d, the
remaining slots cost at most \(L^{d-1}\); even allowing d choices of
the distinguished slot,
\[
 d L^{d-1}\le h^{d-1}\qquad(d\ge1,\ h\ge2L).
\]
The sum over both endpoints of the distinguished path costs U.
Thus this root contribution is at most \(U\epsilon/h\).
The translated interaction has a representation with rooted norm
\(E\le2\epsilon\) at integrated radius \(2R\), original output radii,
and the same support exponent. Every inserted path touches the old
support, so the translated supports are connected. This construction
is also valid for the complete mixed/contact-dependent translation T,
not just the retained mean.

### 1.2 Wick connected trees, including the scalar coefficient

For completeness the algebraic tree formula underlying the
[earlier Wilson interface](../stage35_followup_20261124/gauge/non_gaussian_majorana_interface.md)
and [compact version](../stage40_followup_20261124/extraction/global_compact_interaction_algebra.md)
can be obtained directly from full Wick pairings. Label n interaction
occurrences. In the logarithm only pairings whose cross-contraction
multigraph on these n labels is connected survive, with their exact
Grassmann signs. Indeed the ordinary exponential formula applies to
the partition of a pairing into connected components: every vertex
is even in the full exterior algebra, and each component, after
contracting an even number of integrated slots, remains even in the
external algebra. Thus those components commute, without any
unaccounted exterior sign. Disconnected factors with a repeated
external coordinate are zero in the same algebra.

For any connected multigraph of Wick contraction occurrences,
give its cross edges independent uniform labels in [0,1]. Almost
surely there is a unique maximum spanning tree (Kruskal's ordered
algorithm, with parallel occurrences distinguished). For a specified
tree of contraction occurrences, the condition for it to be selected
is that every other cross edge have label below the minimum of the
tree labels along its endpoint path. Conditional on the tree labels,
integrating the non-tree labels gives exactly the product of these
path minima. Summing this integral over all spanning trees gives one.
Inserting this identity into each connected Wick pairing and
rearranging leaves the signed Pfaffian of the remaining integrated
slots with covariance
\[
 {\cal C}_{ij}\,w_{uv},\qquad
 w_{uu}=1,\quad w_{uv}=\min_{e\ {\rm on}\ u\!-\!v\ {\rm tree\ path}} t_e .
                                                               \tag{4}
\]
The tree edges themselves retain their individual signed covariance
entries. The precise signs are the original Wick signs obtained by
moving the distinguished contracted slots together. In absolute
bounds one can ignore these signs, but one must not sum all residual
pairings in absolute value.

The matrix \(w\) is a positive Gram matrix of unit vectors: integrate
over a threshold q in [0,1], and at that threshold assign a common
unit basis vector to each connected component of tree edges with
\(t_e\ge q\). Their inner products integrated in q are (4). A polar
factorization of the complete skew covariance gives Gram vectors
of norms at most \(\sqrt K=R\). Tensor with the preceding replica
vectors. The residual Pfaffian of p integrated slots is therefore
bounded by \(K^{p/2}=R^p\), by squaring it and applying the ordinary
Gram determinant inequality (its determinant is the square of the
Pfaffian). No normality, gauge fixing of physical modes, or
restriction of the full Majorana space is used. Odd residual moments
are zero.

At a vertex of integrated degree d and tree incidence k, the ordered
distinct slot choices cost \((d)_k\le k!2^d\). The two slots of a
tree edge have already been paid by the factor \(R^d\) at its
vertices, so use the weighted covariance divided by \(R^2\) in
(2). The remaining \(2^d R^d\) is exactly the integrated radius
\(2R\) of the translated atoms. Their other coefficients have the
full output radii.

For a fixed labelled tree root it at a vertex. Sum leaf atoms with
a prescribed incoming endpoint first; their support contains that
endpoint. Successive row sums cost A per edge, giving
\(E^n A^{n-1}\prod_v k_v!\) for this rooted tree. For a root on a
tree connecting path, distinguish that edge, split the two
subtrees at its already chosen endpoints, and sum the distinguished
path using D instead of A. The bound is
\(E^n D A^{n-2}\prod_v k_v!\). There is no additional marked-slot
choice: the tree edge already selected those endpoints. The
connected support is the union of all translated vertex supports
and tree paths. Residual pairings do not require additional
spatial support at fixed B, since their endpoints are already
included in that connected union. This last observation does NOT
establish functional dependence on gauge links in that union.

For \(n\ge2\) the exact labelled-tree incidence sum is
\[
 \sum_{\mathcal T}\prod_v k_v!
 =(n-2)!\binom{3n-3}{n-2},
\]
by the Pruefer multiplicities \((n-2)!/\prod_v(k_v-1)!\).
There are n vertex choices or n-1 edge choices for the root.
The logarithm factor is \(1/n!\). Since
\(\binom{3n-3}{n-2}\le8^{n-1}\), the n-th connected norm is
at most \(2E(8JE)^{n-1}\) for \(n\ge2\); the first is at most E.
The sum is
\[
 E+\frac{2E(8JE)}{1-8JE}\le3E\le6\epsilon                 \tag{5}
\]
under the stated hypothesis. This counts the scalar term just like
all other terms, by its interaction support. Introduce a scalar
parameter multiplying I. At fixed finite volume the Gaussian
integral is an entire polynomial in that parameter when I has
positive exterior degree, and is entire also if scalar atoms
are included. The convergent connected Taylor series near zero
exponentiates to that integral. Absolute convergence on a disk
strictly larger than the unit disk under the displayed bound
extends the identity to parameter one. In particular the vacuum
body of this conditional factor does not vanish there. This
conditional lifted scalar is not the original physical vacuum.

### 1.3 Applying (5) to the actual second integrated matrices

On the Wilson hard-product domain of the second-lift theorem one
can use \(K=559872\). On the reduced intrinsic overlap domain at
mass zero one can use \(K=15676416\). Section 4 of that theorem
gives their volume-independent spatial decay at fixed B. For the
overlap, the reviewed [real-response proof](overlap/inherited_lift_real_responses.md),
(6)--(10), gives explicit row and path-rooted sums; its products
(23)--(28) and the same product rule apply to the two terms in T.
They are finite for fixed raw original-row families having the
stated endpoint and spatial budgets. Scalar-entry sums have the
fixed finite spin/color multiplicity. Shortest path incidence
counts by \((2n+1)^8\) and the exponential decay pay (2) for
a sufficiently small positive a. One may lower a subsequently
without increasing (2).

For the actual overlap input, the reviewed first even-coupling
remainder, equation (R) and stationary endpoint (5), supplies
the complete difference of logarithms of order \(g^2\) at every
fixed finite retained radius. The first-output extraction
explicitly allows choosing any fixed finite retained radius before
choosing the small coupling interval. The actual lifted quadratic
and all raw-row matrices used to choose (2) can first be bounded
on the old domain, independently of this new bookkeeping radius.
Take the new radius h as above, choose the first-output supplier
at that fixed radius, and if its support reserve is smaller, reduce
a. This order is noncircular. Its stationary retained-only exponent
is exactly quadratic; for covariant linear row words the stationary
mixed/contact exponent is also exactly quadratic. For arbitrary
orbit-dependent rows the endpoint orbit integral may generate
nonquadratic terms, but every one has positive original-source
degree. Their complete finite rooted norm at the chosen retained
radius is supplied by the first-output bound, and decreases by
at least the ratio of new to old original-source radii when
those radii are reduced together. The actual matrices and the
unweighted majorants in (2) are unchanged.

Consequently for this original overlap source class the exact
nonquadratic remainder in (1) satisfies
\[
 \epsilon\le C_h g^2+\delta C_{h,\rm endpoint},
                                                               \tag{6}
\]
where \(\delta\) is the common original-source-radius ratio and
both constants are the finite first-output supplier bounds at
the chosen radius. In the covariant Gaussian endpoint case the
second term is zero. Choose \(\delta>0\) and then \(g>0\)
so that each summand is at most \(1/(64J)\).
Equations (5)--(6) then give an actual complete second fermionic
connected logarithm before the next gauge integration, with
every Gaussian mixed/contact term and every higher coefficient
retained. This improves the fixed-background gap in PR #434,
not the complete next-scale compact gas.

For Wilson the lemma is a transfer to its *actual hard-product*
integrated covariance, conditional on the corresponding complete
small interaction input (3) and bounded raw source translation
row/root sums. The older reviewed Wilson global compact interaction
proof uses a separately specified averaged gauge kernel; its
first-output smallness is not imported into the hard product law.
No claim that (6) is established for that law is made here.
For either route additional composite polynomial spectators must
satisfy the full first-output norm if they are to be included in
the smallness conclusion. The exact identities still retain them.
Neither fixed raw radii nor a dimensionless coefficient bound can
replace the physical factors involving powers of spacing or
coupling in the original current hierarchy. Fixed finite real
gauge jets of (1), compact suprema of finite-dependency atoms for
the actual quantum interaction, and the next gauge complement
are not established by (5). In particular real-response majorants
do not make the residual Pfaffian a finite-support function.

## 2. Actual finite-functional-dependency atoms for the intrinsic stationary reference

Here use only the actual scalar geometry of
[the intrinsic hard fiber](../overlap_adjoint_20261205/continuation40/uv/intrinsic_hard_fiber_geometry.md),
Sections 1--4, not a globally flat gauge. This is a new supplier
for the inherited reference of PR #433, distinct from the
pointwise spatial majorants of Section 1. Let \(B\) vary throughout
its small intrinsic coarse plaquette cap \(\theta\). Keep every
coarse holonomy, original fine free coordinate, and all actual
coarse link products. The fixed-word action is \(S_B(v)\);
\(f_B=D_vS_B(0)\), \(H_B=D_v^2S_B(0)\).
The input proves a uniform spectral interval \([b_-,b_+]\)
with \(b_->0\), finite range and finite incidence, and
\(f_B=O(\theta)\) in the pointwise sup norm. The force at each
coordinate is an actual function of only finitely many coarse
links. Its Taylor coefficients in the free log coordinates
are analytic with uniform local absolute bounds: the action
is a fixed finite product of matrix exponentials and coarse
unitary links (and inverse words). This is the Wilson action,
not the merely smooth physical collar.

We construct an exact sum of connected, genuine finite-dependency
functions on this intrinsic domain. Every coefficient below can
be evaluated from its displayed finite set of coarse links on
that domain; no global extension of a particular configuration
or integration of other links is used.

Choose a fixed \(M>b_+\). With \(E_B=1-H_B/M\) we have
\(\|E_B^j\|_{\rm op}\le(1-b_-/M)^j\).
If R_0 is the fixed interaction range, the number of scalar
coordinate columns in a row of \(E_B^j\) is bounded by a
fixed coordinate multiplicity times \((2R_0j+1)^4\).
Each entry is an actual function of the finite ball of link
variables required by the j matrix factors. This holds on
short tori too, with repeated occurrences counted. Choose a
single finite integer q so large that the product of this
column-count bound and \((1-b_-/M)^q\) is at most 1/4.
Write the exact inverse as
\[
 H_B^{-1}=\frac1M\left(\sum_{j=0}^{q-1}E_B^j\right)
                  \sum_{\ell=0}^\infty(E_B^q)^\ell .           \tag{7}
\]
For each entry of the finitely many short matrices in (7),
assign the actual ball of dependency, including endpoints and
all links appearing in its multiplication; enlarge by a bounded
ball if needed for connectivity. Let \(N_q\) bound the cardinality
of those balls. Choose \(a>0\) small enough that
\(e^{2aN_q}\le2\). The sum of *individual intrinsic compact
suprema* of the \(E_B^q\) entries in a weighted row is then
at most 1/2. The finite sum of short factors has a finite
weighted row bound C_q. Expand (7) by its scalar matrix products,
each factor keeping its own ball. Concatenated balls touch at
the intermediate index, so their union is connected. Its weight
is at most the product of weights. The inverse therefore has
a genuine finite-dependency series with absolute weighted row
sum at most \(2C_q/M\). This does not treat one arbitrarily
large power as a single large ball; the fixed-length chunk
decomposition is essential for a cardinality exponent.

For an anchored vector of such coefficient series use the
uniform norm \(\sup_x\sum_{Y\ni x}e^{2a|Y|}
\sup_{B\in\mathcal D}|v_{x,Y}(B)|\) (including the finite
coordinate types at each x, or taking their maximum).
Work with the absolutely summable arrays of atoms, with
multiplication by connected union, before evaluating the
series. The exact nonlinear force remainder
\(N_B(v)=D_vS_B(v)-f_B-H_Bv\) has zero constant and linear
coefficient. Each Taylor term depends on a fixed bounded
neighborhood of x and on a product of free coordinates in
that neighborhood. Its local coefficient suprema at a small
fixed analytic radius have a finite absolute sum, uniformly
in B by the finite word system. Inserting the anchored series
for each coordinate gives connected supports (each attaches
to the local force neighborhood). Submultiplicativity and
the convergent local Taylor series yield finite uniform
constants C and r>0 such that, in this norm for v,w of norm
at most r,
\[
 \|N_B(v)\|\le C\|v\|^2,\qquad
 \|N_B(v)-N_B(w)\|\le C(\|v\|+\|w\|)\|v-w\|.                 \tag{8}
\]
The inhomogeneous force \(f_B\) is one local atom per coordinate
and has norm at most \(C_0\theta\); its smallness is uniform on
the whole intrinsic cap. Reduce the cap, if needed, so that
\(r_*=2(2C_q/M)C_0\theta\le r\) and
\(2(2C_q/M) C r_*\le1/2\).
The exact map
\[
 v\longmapsto -H_B^{-1}(f_B+N_B(v))                            \tag{9}
\]
is now a contraction in the coefficient-array ball of radius
\(r_*\), using (7)--(8). The atom arrays are complete for this
absolute-sum norm on the finite torus. Starting at zero and
iterating (9), their limit represents the solution of the
original stationary equation. Its pointwise bound lies in
the original uniqueness ball after a further fixed cap
reduction, or uniqueness follows directly from the original
uniform Hessian on the common small sup ball. Thus it is the
actual \(v^*(B)\), not a truncated approximation. The weighted
anchored row sum is at most \(r_*\), independently of volume.

For a root not equal to the anchor, use the unused exponent a.
The scalar gauge geometry and the domain are invariant under
translations of the coarse torus. The above finite word,
matrix product, and contraction templates can be chosen
translation-covariantly. There are finitely many free coordinate
types. Summing the translates of an atom with a fixed type
which contain a given root costs exactly its support cardinality,
or at most that cardinality if occurrences were counted separately.
Since \(|Y|e^{-a|Y|}\le1/a\), the full rooted sum at exponent a
is at most the finite type multiplicity times \(r_*/a\).
All functions are actual functions of finitely many coarse
links, with absolute suprema on the intrinsic domain, not
derivatives at one background.

Substitute this series into each local plaquette word at the
stationary center. Its analytic dependence on the free logs
and its finite local dependence on B use exactly the same
connected-union multiplication. At \(v=0\) every reference
plaquette is identity or an actual coarse plaquette, so its
difference from identity has weighted local norm at most
a constant times \(\theta\). The additional series from
\(v^*\) has norm bounded by a constant times \(r_*\).
For SU(2) the exact Wilson energy of a plaquette is
\(\operatorname{Tr}[(U_p-1)^\dagger(U_p-1)]\).
The adjoint here is the ordinary matrix adjoint on the real
compact domain. Multiplying the two actual series, then
summing translated plaquette anchors with the unused exponent,
gives a genuine connected finite-dependency representation of
\(S_B(v^*)\), with rooted norm bounded by a constant times
\(\theta^2\) independent of volume and holonomy.
It stays multiplied by \(g^{-2}\) in the inherited scalar
reference. No subtraction of its unbounded physical coefficient
has been presumed.

This proof supplies the finite-dependency issue for the
stationary Wilson-action part of the actual overlap output
on the intrinsic domain. It also provides a way to assemble
other analytic finite-word functions of the stationary center.
It does not supply globally guarded extensions with the needed
jet bounds on arbitrary mixed coarse fields, nor transfer an
analytic Taylor composition argument to the smooth collar.
It does not prove the same dependency norm for the *full
actual integrated* D_1, M_1, H_1 or W. In particular it cannot
replace the next compact-complement comparison. The distinction
between a fixed intrinsic sup norm and the global compact
supremum is essential.

## 3. Original Wilson signed-vacuum source bound by local mass insertion

Use the complete row compatibility and time-local positive
Gram majorant \(R_{\rm loc}\) of
[the physical source probe](../stage35_20261124/sources/full_block_source_probe.md),
equations (3), (6), (14)--(17). Keep its radius convention
\(\|P_m(F)\|_t^2=\sum_I t^{|I|}|P_{m,I}(F)|^2\);
let \(c=18145/162\), and \(B_F\) its summed whole-time trace
budget. The prior bound at mass zero states that the full
gauge-L1 exterior norm is at most \(e^{ctB_F}\) in the
original vacuum units. It applies to compatible finite rows
after enlarging them by the given charge/chirality partners;
all physical rows and all original columns remain. The
time-local majorant is gauge covariant. This includes bounded
arbitrary whole-history changes of the output with the explicit
enlarged trace budget of that proof.

There is an additional way to pass to negative mass without a
cutoff-power cost for the complete exterior norm. At each site
use any real orthogonal canonical basis of the unitary skew
charge matrix (it is a coordinate change of all twelve
variables with the original Berezin orientation). The scalar
mass insertion is the sum of six elementary disjoint pair
monomials, each with coefficient of modulus one. Its finite
exponential is the product of the six corresponding factors,
since each pair squares to zero and is even. Expand the exact
difference from the zero-mass action for a possibly complex
local mass profile \(\delta_y\). A term selecting \(k_y\)
of the six pairs at y has coefficient of modulus
\(\prod_y|\delta_y|^{k_y}\). The selected pair insertions
are *coefficients* of the complete ordinary source polynomial
with extra twelve-coordinate source rows at every marked
site \(k_y>0\). There is no change in the integrated field
space. Sign changes from ordering the extra external variables
do not change the exterior norm.

For every marked site choose a positive radius \(u_y\) for
these additional rows in the squared-norm convention. Rescale
the full row family to norm radius one: the original rows
are multiplied by \(\sqrt t\), the full site rows by
\(\sqrt{u_y}\). All site rows are included, so their Gram
matrix is \(u_y1\) on the site in the actual color frame.
The complete positive time-local majorant is
\(t R_{\rm loc}+\sum_y u_y1_y\); it is gauge covariant even
when the selected pair itself is colored. Its trace budget is
\(tB_F+12\sum_y u_y\). The old mass-zero proof therefore
bounds the gauge-integrated exterior norm for the inserted
pair coefficient by
\[
 e^{ctB_F}\prod_{y:k_y>0} e^{12c u_y}u_y^{-k_y}.
                                                               \tag{10}
\]
The factor \(u_y^{k_y}\) is the Hilbert weight of a degree
\(2k_y\) coefficient. The whole physical row polynomial
remains in that coefficient, rather than only one degree.
This is an inequality in the absolute gauge-L1 norm before
any gauge cancellations. The original bounded spectator can
multiply it by its supremum norm. It is not a signed trace
inequality for a negative-mass probe.

Minimize each factor by \(u_y=k_y/(12c)\). In the case
\(k_y=0\) its factor is one and no extra site radius is
needed for that coefficient estimate. The original scalar
source expansion still includes all degrees including zero
and six. Summing over the elementary pair subsets and using
the triangle inequality for the full exterior norm gives
the new local mixed budget
\[
 \frac1{Z_0}\int dU\,e^{-\beta E(U)}
              \|P_{\delta}(U;F)\|_t
 \le e^{ctB_F}\prod_y\left[
 1+\sum_{k=1}^6 {6\choose k}
              \left(\frac{12ce|\delta_y|}{k}\right)^k\right].
                                                               \tag{11}
\]
The profile and source rows need not be time-factorized:
only the positive majorant on the right uses the old
time-local source theorem. The original mass profile in
(11) is deterministic; its complex values are not used
as a positive gauge density. A bounded gauge-dependent
mass profile may also be estimated termwise by deterministic
absolute radii, without calling its partition the physical one.

For uniform real negative \(m>-1\), use the prior physical
thermal normalization \(Z_m>0\) and
\(0\le\partial_m\log Z_m\le6V/(1+m)\),
as in [the prior negative-mass note](../joint60_followup_20261209/wilson/full_source_negative_mass_bound.md),
(6). Hence
\[
\boxed{\displaystyle
 \frac1{Z_m}\int dU\,e^{-\beta E(U)}
                   \|P_m(U;F)\|_t
 \le
 \frac{e^{ctB_F}}{(1+m)^{6V}}
 \left[1+\sum_{k=1}^6{6\choose k}
         \left(\frac{12ce|m|}{k}\right)^k\right]^V .
 }                                                               \tag{12}
\]
In particular, using \(k^{-k}\le1\), on the original tube
\(-1/(12V)\le m\le0\),
\[
 \frac1{Z_m}\int dU\,e^{-\beta E(U)}\|P_m(U;F)\|_t
 \le \exp\!\left(ctB_F+\frac6{11}+6ce\right).                  \tag{13}
\]
Indeed \(6V[-\log(1-|m|)]\le6V|m|/(1-|m|)\le6/11\),
and \(6V\log(1+12ce|m|)\le6ce\).
The denominator is the original signed physical partition,
not a shifted positive conditional scalar or a modulus
partition. No factor \(V^k\) per external coefficient is
needed. Equation (11) is also a mixed local-mass coefficient
majorant on the full source polynomial, and (12) retains the
better sitewise factor.

The old negative-mass global-radius cofactor theorem and its
rare-event estimate, and the previous physical vanishing
theorem for its specified bounded-row algebra, are credited
unchanged. Equation (13) is an alternative uniform full
exterior-L1 source budget for the time-local Gram-majorized
row class, not a nontrivial limit or a statement that the
shrinking tube contains the interacting critical Wilson
mass. Its constant is deliberately conservative. It does
not control an electric/current row whose restored physical
norm or required majorant diverges. Nor does it remove the
need for an actual critical trajectory: at \(|m|V\) growing
without bound (12) may be extensive. An arbitrary full
nonuniform negative profile does not acquire an automatic
positive denominator from (11).

## 4. Acceptance and immutable input scope

The imported Wilson tree machinery is credited to the previously
reviewed first/auxiliary Gaussian theorems linked in Section 1.
The new use is the explicitly actual inherited overlap second
Gaussian, with the source endpoint and radius selection accounted
for. The new finite-dependency calculation is confined to the
original intrinsic stationary scalar geometry. The local mass
insertion argument uses the previously reviewed positive probe
and the original thermal partition inequality rather than
claiming new positivity at negative mass.

All links in this note are read at input main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c. The other input files are
joint65_20261211/overlap/inherited_lift_real_responses.md,
overlap_even_remainder_20261210/uniform_even_coupling_remainder.md
(equation (R), stationary endpoint and radius selection), and
overlap_adjoint_20261205/continuation40/uv/full_real_output_extraction.md
(Section 2). Their hypotheses are retained. The canonical assessment
is still c94685fdb1c1a903d68e0e84207d3f901c680401, scores 1502/25
and 287/5. All C14--C18 criteria and grades remain unchanged.

The companion exact checker tests the spanning-tree path-minimum
identity by direct rational simplex integration on finite multigraphs,
the incidence constants, and the full finite Majorana scalar
mass expansion with all source subsets on complete 12-coordinate
fixtures. These are finite algebraic tests, not numerical gauge
integrals, a check of actual critical tuning, or an independent
analytic review. The distinct analytic reviewer must check
(5)--(6) including the precise first-output support/radius
contract; (7)--(9) including domain and rooted atom counting;
and (10)--(13) including the exterior insertion ordering and
the positive gauge-invariant trace majorant. No acceptance or
score change is requested before that review.

Remaining: critical physical gluino/current upper ratios with
all restored normalization factors; the actual integrated
quantum finite-dependency gauge representation (not just the
stationary classical reference or spatial majorants); the
fixed-order gauge jets of the translated interaction; full
next compact-complement control, especially on overlap;
and the hard Wilson nonquadratic input smallness on its
actual law. No arbitrary-depth induction is claimed.
