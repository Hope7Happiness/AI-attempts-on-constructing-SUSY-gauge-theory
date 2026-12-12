# Local Wick polynomials and all their collision diagonals from the two thermal laws

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Input main b269cb361075db617fe1ebf15dbb9d66de2fc45b. Issues #270, #305 and #16.
The missing step after [§4 of the joint estimate](../seventy_1212/joint.md)
is restriction to composite diagonals. Even the square of the separated
curvature kernel has degree eight in four relative dimensions. The
independent-slot test bound in that proof does not control this restriction.

## 1. Statement

Use the entire [joint choice §§1–4](../seventy_1212/joint.md), with its two
distinct signs, thermal seam, unfluxed compact measures and mass prescriptions.
In particular $a=1/n$, $N=nL$, $1\le L\le J(n)\le n$, $0<g_n<e^{-n}$,
Wilson $m=m_{*,n}(g_n)$ at the side-one Ward root and overlap $m=0$.
The zero-temperature assertion is for any $L\to\infty$ in that window.
The fixed physical side assertion is separate.

Use every finite polynomial in $n^2 F/g_n$ and $n^{3/2}\lambda$ and
their fixed-order covariant differences in physical units, with the
ordinary ordered signs. A difference in one direction transports the
shifted slot to the initial site in the adjoint, subtracts the original
value and divides by $a$. Products at a vertex include repetitions.
Use invariant color tensors locally, or first transport slots to a
common color frame as in the joint theorem. Fixed physical paths made
of finitely many axis segments suffice. For a list with odd insertions
the order of slots is part of the test. Include every fixed finite list
of these vertices and any compact smooth joint test of their positions.
The normalization per summed vertex is $a^4$.

There are local lattice subtractions, **independent of the box, the test
and the other insertions**, giving convergence for this whole dictionary
on the original common sequence. They consist of normal ordering and
a finite sum over disjoint sets of vertices, each collapsed to a stencil
within $C a$ of its root. They preserve the uncontracted fields and
are applied before the gauge integral. The limit in four-space is the
vacuum Wick hierarchy with the extension specified below. At fixed
side keep the thermal corrections and the non-Gaussian constant
curvature. In particular after the cutoff limit the large-side limit
agrees on this dictionary with the simultaneous one. No interchange
with the infinite spatial volume limit at fixed cutoff is used.

For $v$ vertices let $P$ be the sum over all slots of their dimensions,
counting two per curvature, $3/2$ per spinor and one per difference.
For tests in a fixed compact box $K$ a sufficient seminorm is
\[
 \max_{|\alpha|\le (2v+2)(\lceil P\rceil+10)}
       \|\partial^\alpha f\|_\infty .                                      \tag{1}
\]
The bound is uniform in $n,L$ for large $n$ on charts containing the
support. The constant may depend on $K$, the ordered slot list, fixed
stencils, color tensors and extension moments. At mutually distinct
vertices the convergence is pointwise, locally uniform with the
corresponding position differences of the comparison kernels. On
distances at least $\rho\le1$ the bound for the separated readings is
$C(1+\rho^{-P})$. No derivative of an arbitrarily discontinuous choice
of transport path is taken.

This solves a local source problem in a **free scaling limit**, with
nonzero coupling at each cutoff. In particular it supplies no interacting
renormalization scale, arbitrary disorder insertions, center-flux
functional, or summable induction at logarithmic coupling. It does not
give an estimate on a pointwise inverse at singular gauge fields.

## 2. The singular part can be chosen independently of the torus

For each pair of slots take the infinite-lattice covariance with the
same mass, spacing, two clover averages, difference multipliers and
ordered spin matrix as in [§4](../seventy_1212/joint.md). Replace the
frequency sum by the integral on its zone. Denote this pair kernel by
$K_a$ in this proof. Write $d$ for its engineering degree, 4 or 3
plus the number of differences on its ends. Mixed curvature-spin
pairs vanish. For any fixed number $j$ of additional scaled differences,
\[
 |\nabla^j K_a(x)|\le C_j (a+|x|)^{-d-j}.                                 \tag{2}
\]
Here and below fix the actual mass even in the subtraction. To check
the infrared end of the integral, on a smooth shell $|p|$ between
$R/2$ and $2R$ the symbol derivatives of order $h$ are bounded by
$C_h R^{d-4-h}$. The only extension needed to the joint proof is the
Wilson shell $R<n|m|$. In the rescaled variable $p/R$ the imaginary
part of $n D_W$ has length bounded below by $cR$. When $n|m|\ge 4R$
and $R/n$ is sufficiently small the real part has magnitude at least
$n|m|/2$. Derivatives of positive order of this matrix in the rescaled
variable cost at most $C_h R$. Differentiating its inverse by
$-\!D^{-1}(\partial D)D^{-1}$ repeatedly gives the asserted spin bound
also on these shells. The compact rest of the zone has scale $n$.
Multiply by the additional difference symbols, integrate by parts $h$
times on each shell, and use periodicity of the last zone for lattice $x$.
The bounds sum as
\[
 \sum_{R\le n} C_h R^{d+j}(1+R|x|)^{-h}
 \le C'_h(a+|x|)^{-d-j},\qquad h>d+j ,
\]
where the sum is dyadic with the last shell included. On annuli
the joint symbols converge and the same tail bound gives smooth
off-origin convergence in the sense of all scaled differences.

The difference between the free box pair and $K_a$ is smooth in
the following uniform lattice sense on $|x|_\infty\le L/3$,
\[
 |\nabla^j(K_{a,L}-K_a)(x)|\le C_j L^{-d-j}.                              \tag{3}
\]
Indeed frequencies $R\le c/L$ cost at most $C L^{-d-j}$ by the
integral shell sum and the finitely many nonzero box modes, omitting
the zero curl mode. Use one smooth low cutoff. On higher smooth shells,
Fourier series on the frequency torus give the sum-minus-integral
as images $x+L k$ with $k\in\mathbb Z^4\setminus\{0\}$, multiplied by
$(-1)^{k_{\rm time}}$ for spin. This follows by summing each exponential
over the shifted grid. The bound per shell is
\[
 C_h R^{d+j}(RL)^{-h}\sum_{k\ne0}|k|^{-h}.
\]
Choose $h>\max(4,d+j)$ and sum from $R=c/L$. Compact-annulus
convergence plus this summable tail gives convergence of every
difference of the correction at fixed $L$, including at zero.
Any other local chart uses the seam transition sign. Away from
coincidences the original box kernels converge directly by the joint
estimate. Keep the independent constant curvature separately, with
moments bounded by
$L^{-4k}\prod_{i=0}^{k-1}(6+2i)$ at order $2k$, by that same proof.
Its positive-order differences vanish in the comparison.

At each vertex subtract internal contractions using $-K_a(0)$, with
the slot derivatives included in the kernel and one term per disjoint
internal matching. Permute the selected ends next to one another in
their original order with the Grassmann sign. In the comparison,
a given set of $q$ internal singular pairs then has coefficient
$\sum_{i=0}^q(-1)^i\binom qi=(1-1)^q$. Internal smooth corrections
and constant slots remain. This subtraction is a tensor operation at
one base site and is gauge covariant.

## 3. Realizing an arbitrary fixed compatible continuum extension

A graph has labelled vertices and a collection of paired slots at
different vertices. Parallel edges are allowed. Each edge has its own
two endpoint derivatives and degree $d_e$. Work componentwise before
color summation. The target for every such graph is a translation
invariant extension of the ordinary product on distinct points.
Require the following properties.

* On a region separated into two nonempty groups it is the product
  of the two internal extensions and the smooth cross edges.
* For one edge use the continuum distributional derivative kernel
  of the joint theorem. For a disconnected graph take the tensor
  product, including a constant for each isolated vertex.
* The target is covariant, graded and reflection compatible. Use
  [the independent edge extension](currents/extension.md) for definiteness.
  The proof only needs each connected target on a fixed finite list of
  compact moment tests, as well as its factorization off total coincidence.

Fix the first vertex as origin for the relative positions of a connected
graph $G$. Write $D=4(v-1)$, $s=\sum_e d_e$ and $w=s-D$. A lattice
density in relative positions acts with $a^D\sum$. In increasing order
of number of edges form
\[
 B_{G,a}=\sum_{\mathcal H}
       \prod_{H\in\mathcal H}c_{H,a}
       \prod_{e\in G\setminus\bigcup_{H\in\mathcal H}H} K_{e,a}.
                                                                            \tag{4}
\]
Here $\mathcal H$ runs over collections of **vertex-disjoint** connected,
nonempty, proper edge subgraphs, with endpoints as their vertices.
Include the empty collection. A counterterm is a density in the
relative positions of its own vertices with no integration of the
remaining factors in (4). In particular proper subsets of parallel
edges on the full vertex set are included. Set $R_{G,a}=B_{G,a}+c_{G,a}$.
For a disconnected graph use the product of the component $R$'s.
Nested subtractions are already included in the determination of each
$c$ from its $B$. Equation (4) includes disjoint subdivergences once.
Overlapping subgraphs never appear simultaneously and each contributes
to the next containing graph. This is a definition with a factorization
proof below, so no forest multiplicity convention is implicit.

For a single edge keep $c=0$. For $w<0$ take $c=0$ provided the target
has degree below $D$ at total coincidence, as holds for the stated
power-counting extension. For the other connected graphs choose
$\eta$ smooth, compact in a ball of radius $1/16$ and one in a
neighborhood of zero. For $|\alpha|\le w$ put
$\psi_\alpha(y)=\eta(y)y^\alpha$. Require, with $R_G$ the continuum target,
\[
 \langle c_{G,a},\psi_\alpha\rangle_a
   =\langle R_G,\psi_\alpha\rangle-\langle B_{G,a},\psi_\alpha\rangle_a .
                                                                            \tag{5}
\]
Use nodes $a b$, $b\in\mathbb N^D$, $|b|\le w$. For small $a$ all are
inside the plateau. The matrix $(b^\alpha)_{\alpha,b}$ is invertible,
since the falling-factorial polynomials
$\prod_i\binom{x_i}{\beta_i}$ have triangular evaluation with unit
diagonal in increasing total degree. Multiply the right side of (5)
by $a^{-|\alpha|}$, invert this fixed matrix and divide by $a^D$
for the densities. Average the construction at each step over vertex
relabellings and the lattice symmetries of the slots, transforming
difference stencils as well. Equivalently average the resulting local
$c$'s at this step **before** the next step, with that common lower
order prescription. Changing root or applying a symmetry may change
the cutoff $\eta$. One can use an invariant cutoff depending on
$\sum_{i<j}|x_i-x_j|^2$ throughout. Polynomial jets of degree at most
$w$ are invariant as a space under the relative linear changes of
root. Thus all the transformed terms solve (5). Adjoints include
complex conjugation and reversal in the comparison basis. At any
fixed order the nodes lie at diameter at most $C_G a$.

## 4. Power counting and convergence, including nested and overlapping sets

Here are the details giving uniformity in (4)–(5). A test at scale
$r\in[a,1]$ is supported in a relative ball of radius $C r$, with
its scaled differences of order $j$ bounded by $r^{-j}$ through the
specified test order. Constants can depend on $C$. Use all coordinate
directions in relative lattice variables, including backward differences.
We prove simultaneously, for a connected graph,
\[
 \begin{split}
 \sup |c_{G,a}|&\le C_G a^{-s}(1+|\log a|)^{b_G},\\
 |\langle R_{G,a},f_r\rangle_a|
   &\le C_G r^{D-s}(1+|\log r|)^{b_G}.                         \tag{6}
 \end{split}
\]
Increasing the logarithmic exponent at each step is harmless. For
example $b_G=4^{\,1+\#\text{edges}}$ dominates the sums of exponents
of disjoint proper nonempty subgraphs plus two. Test order
$(2v-1)(\lceil P\rceil+10)$ suffices in relative variables, using
the original $P$ throughout. Convergence on a fixed compact holds for
sampled smooth tests and also for tests converging with their required
scaled differences to the corresponding derivatives of a smooth test.
The latter assertion follows from (6) at fixed scale and the triangle
inequality, once convergence on smooth tests is proved.

**Start.** A single edge on a test of scale $r$ has a sampled
transform bounded by $C_j r^4(1+r|p|)^{-j}$ by the summation by
parts in the joint estimate. Multiply by the symbol bound
$C |p|^{d-4}$ and integrate. For $j>d$, the bound is
\[
 C r^{4-d}\left(\int_0^1 u^{d-1}\,du+
                        \int_1^\infty u^{d-1-j}\,du\right)
 = C r^{4-d}(1/d+1/(j-d)).
\]
For a fixed test this gives convergence with the elementary contact
unchanged. Isolated vertices carry the constant one. For disjoint
components integrate the independent relative variables in turn,
keeping the free root separations. Each such root summed within
$C r$ costs $C' r^4$. The test orders add by commuting differences
in the other variables through each pairing. Convergence of tensor
products follows first on products of tests and then by approximation
with all the indicated derivatives, for example by a Fourier series
on a larger box after multiplication by individual compact cutoffs.
Changes between relative roots use finite sums of coordinate shifts
and differences since the changes are integral and unimodular.

**Annuli.** On a relative annulus of radius $u$ and fixed width ratio,
split by a smooth partition into two nonempty groups with all cross
distances at least $c_v u$. To see the cover, connect pairs at distance
less than the diameter divided by $2v$. A chain has at most $v-1$
links and cannot span the diameter. Enlarge the resulting open
separation charts slightly and use a fixed partition rescaled from
the unit annulus. If $u>A_G a$ for a sufficiently large fixed $A_G$,
no counterterm touching both groups contributes. Thus (4) on the chart
is **exactly** the product of the two internal $R$'s and all the
untouched cross edges. No connected subset meeting both groups can
have its stencil entirely inside the chart at such separations.
The product rule in differences,
\[
 \nabla_i(fg)(x)=(\nabla_i f)(x)g(x+a e_i)+f(x)(\nabla_i g)(x),
\]
and (2) cost $C u^{-\sum_{\rm cross}d_e}$ on the scaled test.
Increase $A_G$ to cover all the shifts. Applying the two internal
estimates and using $u^4$ for the remaining root separation gives
\[
 C u^{D-s}(1+|\log u|)^b                                             \tag{7}
\]
for this annular pairing, with $b$ the sum of the smaller graph
exponents. The test order through the two internal groups costs
at most $(2v-2)(\lceil P\rceil+10)$. Fixed annuli converge by
the same argument and the target factorization. In the inner ball
of radius $A_G a$ the number of relative sites is bounded independently
of $a$. Use the first line of (6) on proper subgraphs and (2)
on the remaining edges. This gives (7) at $u=a$ for $B_{G,a}$
by absolute values. For $w<0$ the geometric sum over annuli inside
$r$ converges with bound (6) and its small-radius tail tends to zero.
A point-supported distribution has degree at least $D$ if nonzero,
so the subcritical extension is unique.

**Moment subtraction.** For $w\ge0$, pair $B$ against each $\psi_\alpha$.
The costs in (7) acquire $u^{|\alpha|}$ on the unit ball. Summation
and (5) give
\[
 |\langle c_{G,a},\psi_\alpha\rangle_a|
       \le C a^{|\alpha|-w}(1+|\log a|)^{b+1},
 \qquad
 |c_{G,a}(a b')|\le C a^{-D-w}(1+|\log a|)^{b+1}.
\]
For the scale-$r$ test use a polynomial $p$ of total degree $w$.
Interpolate at the forward nodes, explicitly
\[
 p(y)=\sum_{|\beta|\le w}
    a^{|\beta|}(\nabla^\beta f_r)(0)
             \prod_i\binom{y_i/a}{\beta_i}.
\]
The monomial coefficients obey $|p_\alpha|\le C r^{-|\alpha|}$
since $a\le r$. For $a\le u\le r$ on $|y|\le C u$ the difference
$f_r-p$ has scaled differences $u^j|\nabla^j(f_r-p)|$ bounded
by $C'(u/r)^{w+1}$ through the internal test order. Indeed all
forward differences through order $w$ vanish at zero and order
$w+1$ costs $C r^{-w-1}$. Sum along coordinate paths of length at
most $C'u/a$ at each lower order. Backward differences are translated
forward differences. For orders greater than $w+1$ use $(u/r)^j$
directly. This argument also applies on the symmetrized stencils
where interpolation itself need not be exact.

Write $f_r=(f_r-\eta p)+\eta p$. On the second term the target
moments in (5) give $C r^{-w}$. On sufficiently small radii up to
$r$, including the inner stencil with its new $c$, the first term
costs at most
\[
 C r^{-w-1}\sum_{a\le u\le r}u(1+|\log u|)^{b+1}
       \le C' r^{-w}(1+|\log r|)^{b+1}.
\]
For $r\le u\le1$ the scaled norm costs $C(u/r)^w$ and (7) sums
to $C r^{-w}(1+|\log r|)^{b+1}$. Fixed transition annuli of
$\eta$ obey the same bound. If $r$ is comparable to $a$ the
inner stencil estimate alone suffices there. This proves (6).
For fixed smooth $f$ the interpolants converge coefficientwise to
the Taylor polynomial by the integral formula for differences.
The bound just proved on the Taylor remainder gives an inner tail
$C_f\epsilon(1+|\log\epsilon|)^{b+1}$ down to the last stencil.
On the rest use annular convergence. The limit agrees with the
target on moments and on the remainder, since for degree at most $s$
with powers of logs the continuum remainder also has vanishing inner
tail. Equivalently the difference is point supported of derivative
order at most $w$, with every such moment zero. This finishes the
induction. The power-counting condition on the target is used here
also in the supercritical case. The single-edge proof covers $d\ge4$
without imposing any new moments.

## 5. A local observable on the original fields

For clarity, implement (4) as follows. After subtracting the selected
internal pairs of §2, choose disjoint sets of vertices. In each set
choose a connected partial pairing $H$ spanning the set. Insert its
$c_{H,a}$ on the original relative positions, **removing only those
paired slots**. Carry their color indices to the root of this set by
fixed coordinate paths inside its $O(a)$ neighborhood before contracting
with the invariant tensor of $c$. Leave the other slots at their
original sites. For an index already carried in the test use the same
external transport as for that index before the deletion, composing
with the short transport to the cluster frame. Thus for local singlets
one has only local paths. Rooting and transport prescriptions can
be symmetrized as in §3. Every scalar coefficient is computed on the
infinite lattice by (5) with the same fixed extension. It sees no
external source. Include the empty choice and order the removed
spinor ends with the alternating sign of the corresponding matching.
Moving an entire contracted pair through another pair is even. In
particular a product of two odd fields is never commuted as an
ordinary scalar before selecting the contractions.

In the central law all these adjoint transports reduce to common
frames. Expand the remaining comparison expectation by the ordinary
ordered Wick rule and the independent constant-field moments.
For a fixed final assignment of singular pairs, smooth pairs and
constant slots, the choices of deleted pairs are precisely the
vertex-disjoint collections in (4), **including** the whole connected
component as a choice. For each connected component this gives $R_{G,a}$.
One way to verify the counting is to mark each removed pair red and
each surviving singular pair blue. The connected components of the
red edge set recover the chosen collection uniquely. Summing the
colors of the edges of a fixed matching therefore has no factorial
multiplicity. The internal-pair cancellation in §2 commutes with this
expansion. A residual smooth pair costs its bounded derivatives (3).
A constant slot costs only the indicated moments. This also explains
why replacing a box pair by a vacuum pair in *every* term without
the smooth residual terms would give incorrect finite-volume limits.

At fixed side choose a finite smooth partition into charts around
each collision pattern. At any configuration group precisely equal
points, shrink neighborhoods so different groups stay separated,
and choose one signed coordinate lift per group. Compactness gives
the partition. Cross kernels are smooth on each piece. Inside each
group apply (3)–(7), using the signed lifts also for short counterterm
stencils. At large side a single compact chart contains the support
and (3) tends to zero in every needed difference norm. The global
root sums are bounded by the support volume enlarged by fixed
stencils. The orders used on the relative tests, root sums and
partitions are covered by (1). The number of ordinary matchings for
$2k$ paired slots is $(2k)!/(2^k k!)$. One can sum over all subsets
of the ordered slots for constant terms and over at most $2^k$
assignments to smooth or singular pairs. All graph constants are
fixed at that list. At separated points intervertex stencils eventually
vanish and (2)–(3) give the stated separation bound.

Finally lift the whole finite linear combination back to the original
two measures by [§2 of the joint theorem](../seventy_1212/joint.md).
For fixed list all path lengths are below $N^3$ eventually. The
engineering factors, the differences written as sums of shifts, and
the suprema of all local subtraction densities cost at most
$C n^P(1+\log n)^b$ altogether, because a deleted pair uses exactly
its two slot dimensions. A physical site sum over a compact chart
has total absolute quadrature weight bounded independently of $n$.
Even using the full box costs at most $L^{4v}$. The total comparison
error is bounded by
\[
 C\|f\|_\infty L^{4v} n^P(1+\log n)^b e^{-N^2}.                             \tag{8}
\]
The input is per coordinate word in $F/g_n,\lambda$, including
repeated sites. There is no extra factor $g_n^{-1}$ for a deleted
curvature. A bare gauge-dependent denominator never occurs in this
argument. In particular a saturated numerator is included even when
its background vacuum polynomial vanishes. The coefficients with
no surviving slots use the original normalized unit. No separate
error estimate per topological sector is inferred.

The same subtraction for a sublist is used wherever that sublist
occurs. The identity has no legs, so adjoining it only adds its test
integration. Graded permutation and adjoint relations follow by
the tensor prescription and the common limiting pair laws. All
fixed orders are obtained on the one sequence, without a further
diagonal extraction. This proves the claim.

## 6. Quantifiers, independence and collision consistency

Here are additional details about which choices can be varied.

1. For each $n$ fix the window and mass interval of joint §1 before
   choosing $g$. For each integer $L$ in it, enumerate the finite
   list in joint §2. This means all components of every word of length
   at most $N$, with repetitions, reflections, contractions and each
   path of length at most $N^3$. For a fixed member the fixed-box
   convergence yields a positive upper threshold for accuracy $e^{-N^2}$,
   on Wilson uniformly in $[-M/n^4,0]$ by convergence of all coefficients
   of the finite mass polynomials and the strictly positive minimum of
   the comparison denominator there. Equivalently apply
   [November relative_ratio, lines 61–66](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/MassiveCompletion/PCACReadout.lean#L61-L66)
   after extracting the common fixed-box scalar. If the numerator and
   denominator errors are at most $\delta$, the comparison denominator
   has minimum $z>0$ and the comparison reading is bounded by $B$, then
   the ratio error is at most $\delta(1+B)/(z-\delta)$. Use
   $\delta\le z e^{-N^2}/(2+2B)$. None of $z,B$ needs uniform control
   across different boxes. Take the minimum of all these positive
   thresholds, the finitely many additional marked thresholds of
   [the defect proof](currents/lattice.md) when used, the threshold for
   existence of the simple Wilson root in that interval, those for the
   joint calibration and reflection estimates, and $e^{-n}$. The open
   interval from zero to the minimum survives deletion of the countable
   exceptional set of the overlap determinants. Select $g_n$ there and
   only then evaluate the root at that $g_n$. This proves the joint
   quantifier. Nothing bounds the minimum from below as $n$ increases.
2. Fix the physical length unit of the joint choice and fix $\mu$ of
   [the edge prescription](currents/extension.md) once in that unit.
   We invoke the Ward formulas only with **that** prescription.
   The greater flexibility of the approximation in §3 is an existence
   statement about lattice realization. It implies no Ward identity for
   a different choice of finite moments. Likewise if a short transport
   tree is changed, both resulting observables have exactly the same
   central expression, since all adjoint paths there are trivial in the
   common frames. By (8) the difference in normalized readings is at
   most twice its bound with the larger fixed stencil constant. No
   path independence at finite coupling is needed or claimed.
3. The induction invariant is the following for **every** labelled
   edge subset, retaining isolated vertices. The prescription is the
   sum over marked subsets in (4) including the total term if connected.
   Its restriction whenever groups have distances greater than the
   largest possible counterterm diameter is the product of the lower
   prescriptions and untouched cross edges. Its total-diagonal moments
   are (5) if applicable, it obeys (6) componentwise, and its limit
   is the target on that subset. To check the restriction for any
   partition, a marked connected component must lie wholly in one part.
   Conversely the union of a choice in each part has exactly those
   components. This is a bijection, including empty choices. Restrict
   again inside any part and the same bijection gives the result for
   the refined partition, independently of the sequence of cuts.
   If two marked candidates share a vertex they cannot be distinct
   connected components. Their simultaneous union occurs exactly once
   as a connected marked set with its own counterterm, whose defining
   $B$ already includes each candidate separately. This applies also
   to distinct parallel edges or a strict edge subset with unchanged
   vertex set. For the limiting claim on an overlap of two separation
   charts both chart formulas are restrictions of the same expression
   at all sufficiently small $a$. Possible differences at total
   coincidence are exhausted by (5), or excluded by subcritical degree
   or by the fixed elementary kernel. This proves compatibility without
   assuming a relation to any other forest scheme. Removing a source
   variable from a generating polynomial means setting its coefficient
   to zero. The retained monomials have exactly the old edge sets and
   moments. This does not mean deleting a vertex of a moment already
   evaluated with that insertion.

4. When deleting slots that already carry a transport, include all
   remaining matrix entries of adjoint paths in the finite comparison
   of item 1, even pure closed holonomies with no elementary slots.
   Take up to $N$ additional paths, each of length at most $N^3$.
   Subdivide a longer fixed concatenation into its factors if needed.
   Use adjoint frames at both ends and average any open root indices.
   Every such entry has absolute value at most one, so the off-chart
   bounds in the central proof are unchanged. At each fixed box the
   path is finite, and on the central charts the links converge,
   up to the chosen frames, to center elements. Their adjoint product
   converges to the identity. Dominated convergence therefore gives
   exactly the additional coordinate thresholds used here, including
   Wilson mass coefficients. These words with no surviving elementary
   slots give the unit **in the comparison**, with (8) controlling
   the error for the actual gauge integral.
