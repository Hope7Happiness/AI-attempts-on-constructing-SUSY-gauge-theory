# The original flat hard fiber does not admit an absolute one-link influence contraction

Li Botao (李博滔), operator. ChatGPT GPT-6 Astra Pro
`/root/overlap_progress`, internal author. Issue #305.
Input main `52a9291dbb3077dcd2d2dfcbed268db7a7305864`.

This is an obstruction to a particular proposed combination of the
continuous one-link and discrete charge-fiber estimates. It concerns
the original measure itself. It does not assert absence of a joint
spectral gap, a block contraction, or a complete gauge-fiber estimate.

At every fixed admissible finite cutoff, take the coarse gauge field
equal to the identity and the flat fine exterior in the exact
increasing-coordinate tree gauge. As `beta` tends to infinity, every
pair of free links belonging to the same plaquette has a one-link
Wasserstein influence with lower limit at least `1/6`. Every finite
nonnegative matrix dominating those influences has spectral-radius
lower limit at least

\[
 \boxed{\frac{71}{30}>1.}                                         \tag{1}
\]

The simpler incidence-only bound is `53/27>1`; (1) uses the exact
original tree. No positive weighting of the individual link distances
can turn this matrix into a contraction. The complete positive lifted
Majorana Pfaffian and the original convolution collar remain in the
calculation, including at original mass zero.

## 1. Conditional law and the influence being tested

Use the original coarse disintegration and normalized block kernel of
`uv20_exact_blocking.md`. The 80 internal tree links in each 81-site
cell are set to the identity by its actual site frames; all frame
integrations remain in the measure. At fixed frames the original
mean `Q_3` is constant. The four solved last links of the straight
three-edge coarse products are also the identity in the chosen coarse
field. This leaves 240 free fine links per cell.

The physical density for those links is

\[
 3^{-6V_c}\prod_p W_\beta(U_p)
          \operatorname{Pf}(CL_m(U)),\qquad
 L_m=D_m+Q_3^TQ_3,\quad D_m=m+(1-m)D,\quad0\le m\le1.               \tag{2}
\]

The oriented Pfaffian is positive on the complete collar and
`Re L_m>=1/156`. The thermal seam and every fine and retained
spinor coordinate are retained. The scalar in (2) cancels only on
normalizing the conditional probability of one free link.

Equip `SU(2)` with its original unit-three-sphere metric. The
Wasserstein distance used here is the supremum of the difference of
expectations over real functions with Lipschitz constant at most one
for that metric. For distinct free links `e,f`, their Wasserstein
influence is the supremum of

\[
 \frac{W_1(\hbox{conditional law at }e\mid U,
             \hbox{conditional law at }e\mid V)}
      {\operatorname{dist}_{S^3}(U_f,V_f)}                         \tag{3}
\]

over positive-weight conditional exteriors that differ only at `f`.
The diagonal is zero. A nonnegative comparison matrix for the usual
one-link coupling must dominate (3) entry by entry. A positive weight
per link changes its induced maximum row norm by diagonal similarity;
its spectral radius is unchanged.

No global finiteness of the supremum (3) is asserted. An infinite
entry already excludes a finite contraction matrix. All spectral-radius
statements below concern finite nonnegative comparison matrices
dominating the influences.

Total-variation influence means instead the supremum of the
total-variation distance between those two conditional laws, with
no division by the exterior distance. Here total-variation distance
is the supremum of the absolute probability difference over measurable
sets, so it lies in `[0,1]`. Section 4 treats that different
quantity separately. Neither definition is an assumption about the
original conditional distribution.

## 2. Exact flat conditional response, with the full amplitude retained

Take all other free links equal to the identity. For any unit tangent
vector in the full three-dimensional color Lie algebra, vary link `f`
by its unit-speed exponential at parameter `t`. The output test is
the imaginary quaternion coordinate of link `e` paired with that
same unit vector. This is a globally one-Lipschitz real function on
the sphere; it is not an altered gauge field or a fermion restriction.

If `e,f` share a plaquette, let their two oriented incidence signs in
that face be `s_e,s_f`, each equal to plus or minus one. Distinct
fine links share at most one elementary plaquette on these tori.
At `t=0`, the six Wilson factors incident to `e` give exactly

\[
 \exp(6\beta\cos\theta_e).
\]

Write the link quaternion as its real part together with its entire
three-vector of imaginary parts. Differentiating the shared Wilson
factor in `t` gives minus `beta s_e s_f` times its imaginary
coordinate along the chosen tangent. All other incident Wilson
factors are independent of `t`. Factors independent of `e` cancel
from the conditional normalization.

Here the collar and Pfaffian are not discarded as constants. At this
fixed cutoff the remaining amplitude is

\[
 w(U_e)^6\operatorname{Pf}(CL_m(U_e)),                             \tag{4}
\]

times normalized Haar measure. It is smooth, nonnegative on the
entire conditional support, and strictly positive near the identity.
The original support is a fixed spherical cap. The amplitude after
varying `f` has the same smooth zero extension; the bump vanishes to
all orders at its boundary, and the Wilson-sign gap holds on a
larger neighborhood. Thus differentiating the full compact-group
integral introduces no boundary distribution.

Use exponential coordinates `x` for `U_e` near identity and change
variables to `v=sqrt(beta) x` solely to evaluate this integral. The
normalized distributions converge, with their second moments, to
the full three-dimensional density proportional to

\[
 e^{-3|v|^2}dv,\qquad
 \mathbb E(vv^T)=\tfrac16 1_3.                                   \tag{5}
\]

For clarity, this fixed-cutoff Laplace limit follows by dominated
convergence, without a formal perturbation series. On the cap of
radius `r<1/100`,
`1-cos theta >= (cos r)theta^2/2`. After subtracting the constant
Wilson exponent, the scaled density is bounded by a constant times
`exp[-3 cos(r)|v|^2]`. The full smooth amplitude divided by its
positive value at identity converges to one. The same Gaussian
majorant applies after multiplication by any fixed polynomial of
degree at most two. The Haar Jacobian tends to one. Integrating
`partial_{v_a}(v_b exp[-3|v|^2])` gives the covariance in (5).

The derivative of the non-Wilson amplitude contributes zero in the
limit of the derivative of the normalized coordinate mean. Indeed
differentiate the product of the six smooth collar factors and the
full Pfaffian before dividing by it. The derivative is bounded on
the compact cap at this fixed cutoff. Its integral against an
imaginary coordinate has magnitude bounded by a constant times
`beta^{-2}`; the undifferentiated normalizer is bounded below by a
positive constant times `beta^{-3/2}`. The analogous normalized
mean term is bounded in the same way. This also handles a logarithmic
collar derivative unbounded at the collar boundary; no boundedness
of that logarithmic derivative is assumed.

Since the imaginary quaternion vector equals
`(sin|x|/|x|)x`, (5) gives the full matrix limit

\[
 \boxed{\quad
 \lim_{\beta\to\infty}
 \left.\frac{\partial}{\partial\hbox{ the three tangent coordinates of }U_f}
     \mathbb E_{e\mid\mathrm{exterior}}
             (\hbox{imaginary quaternion vector of }U_e)
 \right|_{\mathrm{flat}}
 =-\frac{s_es_f}{6}\,1_3 .
 \quad}                                                         \tag{6}
\]

The subtraction of the two conditional means in differentiating a
normalizer is included in this calculation. Equivalently the Wilson
term is minus `beta s_e s_f` times the actual conditional covariance
of the imaginary quaternion coordinates, whose limit after
multiplication by `beta` is `1_3/6`.

Using the one-Lipschitz probes in (3), (6) proves that its lower
limit is at least `1/6` on every shared-plaquette pair. It proves a
lower bound on a supremized influence, not an equality for that
global influence. At any fixed `beta` the response varies continuously
on a sufficiently small positive-weight neighborhood of the flat
exterior, so the conclusion is also valid for an essential supremum;
it does not depend on retaining one null conditioning point.
The argument is for fixed finite cutoff and then
large `beta`; it does not exchange this order with the prescribed
cutoff-dependent physical trajectory.

## 3. The exact tree count makes the absolute comparison fail

There are `81V_c` fine sites, `486V_c` fine plaquettes, and
`240V_c` free links. Each free link belongs to six faces. If a face
has `k` free edges, it contributes `k(k-1)` ordered neighboring
free-link pairs. Each pair belongs to only one face, so there is no
sign cancellation in this count before the absolute influence is
taken.

The sum of the `k` values is `1440V_c`. Cauchy–Schwarz therefore
already gives

\[
 \frac{\sum_p k_p(k_p-1)}{6\cdot240V_c}
 \ge\frac{(1440V_c)^2/(486V_c)-1440V_c}{1440V_c}
 =\frac{53}{27}>1.                                               \tag{7}
\]

The original increasing-coordinate tree gives a stronger exact
count. In a cell with coordinates in `{0,1,2}^4`, the parent of a
nonroot vertex is obtained by decreasing its highest nonzero
coordinate. The four solved links start at `2e_mu` in direction
`mu`. All other positive links are free. For the six orientation
pairs the numbers of faces with one, two, three and four free edges
are as follows:

| Directions | One | Two | Three | Four |
|---|---:|---:|---:|---:|
| 1, 2 | 3 | 5 | 1 | 72 |
| 1, 3 | 3 | 17 | 1 | 60 |
| 1, 4 | 3 | 53 | 1 | 24 |
| 2, 3 | 7 | 13 | 5 | 56 |
| 2, 4 | 7 | 49 | 5 | 20 |
| 3, 4 | 19 | 37 | 17 | 8 |
| Total | 42 | 174 | 30 | 240 |

This is an exact finite enumeration of the original cell words,
including crossing faces; the pattern repeats on every coarse cell.
The adjacent standard-library checker constructs all words directly.
Consequently

\[
 \sum_p k_p(k_p-1)=
       [2\cdot174+6\cdot30+12\cdot240]V_c=3408V_c,
 \qquad \frac{3408V_c}{6\cdot240V_c}=\frac{71}{30}.                 \tag{8}
\]

The symmetric matrix with entry `1/6` on every shared-plaquette
free-link pair has constant-vector Rayleigh quotient `71/30`.
Its largest eigenvalue is at least that value. At fixed cutoff
there are finitely many such pairs, so (6) supplies their common
entrywise lower bound with any prescribed positive relative error
for all sufficiently large `beta`. Monotonicity of the spectral
radius of a nonnegative matrix now proves (1) for every comparison
matrix dominating (3), even if that comparison matrix is not
symmetric.

For every choice of strictly positive per-link weights, its weighted
maximum row sum is at least its spectral radius. Hence changing
those weights cannot fix the obstruction. The full three-color
tangent response in (6) is used; no color or spinor coordinate has
been removed.

## 4. Total variation is a different, stronger obstruction

Keep one shared-plaquette neighbor at a fixed small nonzero angle
`t`, small enough that the extrema below lie in the positive collar.
The part of its exact Wilson exponent that depends on `U_e` is

\[
 \beta[(5+\cos t)q_0-s_es_f\sin t\,q_a].                          \tag{9}
\]

Here `q_0` is the real quaternion coordinate and `q_a` is its pairing
with the chosen unit tangent vector. This linear functional on the
unit sphere has a unique maximum in the direction
`((5+cos t), -s_es_f sin t)`; its angle from identity is strictly
between zero and `|t|`. The full collar and Pfaffian are positive
there. At exterior angle zero the unique maximum is the identity.
The two fixed-cutoff conditional laws concentrate in disjoint
neighborhoods of these two maxima as `beta` grows. Therefore the
total-variation influence on each such pair tends to one.

Its comparison matrix consequently has spectral-radius lower limit
at least `3408/240=71/5`. This is not the value of the Wasserstein
influence and was not used to obtain (1).

## 5. What remains possible, and what these estimates do not pay

A nonnegative enlargement retaining the one-link influence matrix
as a principal submatrix cannot have spectral radius below one.
Merely adjoining the already controlled charge-orbit influence
matrix therefore does not prove the desired contraction. This
statement does not apply to a genuinely different joint update,
which could change its diagonal dissipation and comparison
structure. Signed elliptic cancellations or a new block argument
are also not ruled out.

The [irregular-mask theorem](irregular_charged_masks.md) pays for
its specified original-law charged fillings under its reference
conditions. It does not assert that every remaining orbit
representative has such a reference. The pressure obstruction in
[the pressure proof](../joint65_20261211/physical_1212/pressure.md)
identifies the separate relative-sector
normalization problem. Neither result converts the absolute
one-link matrix above into a contraction, nor supplies the remaining
covariance of conditional source means between charge orbits.

This note requests no acceptance-gate closure, ledger alteration or
score increase. It identifies why the new conditional estimates do
not by themselves close C14–C18. All physical source polynomials and
their original scalar normalization remain those of (2).

Reproduction after placement beside the pinned files:

```bash
python n1/research/overlap_adjoint_20261205/check_flat_fiber_influence_obstruction.py
```

The checker accepts `--input-root` as the repository root and pins
every scientific input before checking the exact finite geometry
and tangent identities. It is not a numerical Laplace-limit proof.
