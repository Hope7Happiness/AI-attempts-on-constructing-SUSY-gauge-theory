# Product-ball cluster application: one Wilson step and the remaining step interface

**24 November 2026. Candidate for independent analytic review.**

This note concerns the exact GOOD integral (11) of
[`good_fiber_reduction.md`](good_fiber_reduction.md). Its scope is one
actual Wilson block, uniformly in volume, spacing and flat chart center.
An additional paragraph below identifies what must still be proved
before this is a uniform-step C11 theorem for the actual blocked family.

## 1. The external theorem and the precise hypotheses used

Martin Lohmann,
[*Single Scale Cluster Expansions with Applications to Many Boson and
Unbounded Spin Systems*, arXiv:1411.1107](https://arxiv.org/abs/1411.1107),
Theorem 1, treats a positive massive covariance, a product of Euclidean
ball characteristic functions, and an analytic interaction with a
rooted tree coefficient majorant on a larger complex field domain.
Theorem 4 and Propositions 3–6 supply the connected polymer estimates
behind that statement. The characteristic-function derivatives are
retained and estimated by integration by parts, including their sphere
boundary terms; they are not discarded as a zero-measure set.

The application here uses no polynomial repulsive interaction
`V_2`: it is zero. All compact Wilson nonlinearities, the Haar
factor, the full fine logarithmic Pfaffian, and the full source-kernel
difference are in the analytic part `V_1`. The Gaussian covariance
is exactly `H_ff^(-1)`, not the scalar or fermionic physical inverse.

At nonzero external coarse/source arguments, `V_1(0;bar A,chi,eta)`
can be nonzero. Before applying the theorem, factor
`exp[V_1(0;bar A,chi,eta)]` exactly and retain it as an analytic
connected external-source contribution. Apply the fluctuation
theorem to the complete difference
`V_1(phi;bar A,chi,eta)-V_1(0;bar A,chi,eta)`, which vanishes at
`phi=0`. A conservative bound on this difference is twice (17)
of the reduction. No scalar, quadratic or higher source term in
the factored expression is discarded.

The hypotheses are checked as follows.

| Hypothesis | Actual input |
|---|---|
| Real symmetric positive covariance | `H_ff` is the complete constrained real gauge Hessian. Its spectrum lies in `[1/648,24]`. |
| Uniform positive real inverse gap | `lambda_min(H_ff)>=1/648`. The lower covariance eigenvalue is at least `1/24`. |
| Exponentially summable covariance | Equation (4) and the row/column sum (3) of the reduction. The free-edge graph has at most four edge midpoints per fine lattice site. |
| An ultralocal product cutoff | Exactly `product_e 1_(|phi_e|<=R)` in the actual Haar partial integral. |
| Analytic potential on an enlarged field domain | Equations (8), (12)–(17), within the common full determinant/source radius. |
| A small derivative parameter and two growing radii | Take the theorem's `v_1=g^(1/8)`, `R=g^(-1/8)` and `r=g^(-1/16)`. Then its enlarged radius `r'+v_1^(-1)` is at most `2R` for every `r' in [r,R]`. |
| Stability of the analytic potential | Twice the entire majorant (17) is at most one for sufficiently small `g`. Thus the theorem's nondecreasing majorant can be chosen identically one. Its stability inequality becomes `g^(-1/8)/648 >=16`, together with the fixed covariance-dependent threshold inequalities in the theorem. |
| The source-free constant term | At `phi=bar A=0`, the relative scalar potential is zero. The non-small complete quadratic and scalar prefactors were kept outside the integral exactly. |

All covariance data and geometry constants in this table are fixed
before choosing `g`. Apply the theorem to the dimensionless external
analytic coordinate `4 B_g bar A/(gR)`, of radius one. Thus its
source parameter `lambda_J` can be fixed at one; no hidden
coupling-dependent theorem constant is inferred from the shrinking
physical coarse-log radius. Original odd tags keep their declared
fixed exterior radii. To make the coupling domain completely
unambiguous, take those fixed data in Lohmann's Section 6.1 and
require each of its explicit inequalities (23), (26), (31) and its
displayed `v_1` smallness inequality, in addition to twice the
majorant (17) being at most one and
`3g^(7/8)<=min(1,4rho)`. These are numerical inequalities involving
only the displayed data and `g`; none contains the lattice volume
or a physical inverse. Since `v_1` tends to zero, `r` and `R/r`
tend to infinity, and (17) tends to zero, their simultaneous domain
contains an interval `0<g<=g_0` with `g_0>0` independent of volume.
This is an explicit criterion for that interval, not a claim that
the practical lower bound on the cutoff is modest.

## 2. Why the even exterior algebra is allowed

It is insufficient to cite only the sentence allowing a commutative
Banach algebra in the Mayer identity. The estimates preceding that
identity must also survive the replacement of scalar coefficients.
Here this can be checked at every operation because `V_2=0`.

The coefficient algebra is the even part of the C10 exterior algebra,
with the same retained radius `h=2`, together with its original odd
source tags and their positive radii. Even elements commute, and the
proved C10 norm obeys

\[
 \|AB\|\le\|A\|\|B\|,
 \qquad
 \|e^A\|\le e^{\|A\|}.                          \tag{1}
\]

Replace the absolute value of each analytic coefficient in the
scalar proof by this norm. Multiplication, the multivariate product
rule, and the tree interpolation then have exactly the scalar
coefficient majorant, by (1) and the triangle inequality. A Cauchy
contour integral for a bosonic coordinate is a finite-dimensional
coefficientwise integral, so its norm is bounded by the integral
of its norm. The derivative bounds used in the proof are therefore
unchanged.

The Gaussian integrals in the cluster expansion have scalar
covariances. The norm of their coefficientwise integral is bounded
by integration against the same scalar absolute Gaussian measure.
Integration by parts on a ball is coefficientwise; the sphere
terms have the same absolute scalar bounds. No order property of
a Grassmann element is used. The positivity needed to absorb large
field weights concerns the scalar Gaussian and is already supplied
by `H_ff>=1/648`; there is no Banach-valued `V_2` positivity hypothesis.

For a one-site activity, the scalar proof first bounds its difference
from the Gaussian one-site integral by less than that nonzero
constant. The same bound in the algebra gives its inverse by the
convergent geometric series and its logarithm by the convergent
logarithm series. Finally the Mayer proof uses products and sums,
so (1) applies to every connected graph. For example its explicit
Proposition 6 bound remains

\[
 |W|_{J,\lambda}
 \le\frac18\,
 \frac{|\dot A|_{J,\dot\lambda}}
 {c_J(\lambda)^{-1}-|\dot A|_{J,\dot\lambda}},
 \qquad
 |\dot A|_{J,\dot\lambda}<c_J(\lambda)^{-1}.      \tag{2}
\]

The notation in (2) is the external theorem's parameterized norms
and its normalized activity; no new Wilson covariance is denoted
by those letters. The constants depend on its fixed covariance,
geometry, and norm parameters, not on the dimension of the finite
exterior algebra. Thus every even fermion degree is controlled
simultaneously. No finite-order truncation has been used.

## 3. Connected support and the original source coefficients

Use a positive final network exponent smaller than
`min(a/8,sigma/8)`. A vertex coefficient records every link
coordinate and every fermion or source endpoint which occurs in
it. A substituted reconstruction coefficient joins its coarse
link to the original vertex by the path used in (4)–(5). A
Gaussian forest edge joins its two fluctuation vertices by a fixed
shortest lattice path. Products are grouped by the connected union
of these sets, as in C10.

The length cost of these paths is paid by the input network
weights and the covariance decay. To pass from network length to
cardinality of a connected fine site set, subdivide half edges,
join their endpoints, and use the spare factor in the exponent
and the support-cardinality parameter of Theorem 4. Anchoring at
an interior connecting-path site also has an explicit cost. Assign
one argument anchor to each coefficient. If a declared support
contains a site `x`, the connecting length from its assigned anchor
`y` to `x` is at most its full network length. After reserving a
positive exponent `delta`, sum the unused factor
`exp(-delta dist(x,y))` over the possible anchors. A sufficient
uniform bound on that sum is

\[
 16e^\delta
 \left(\frac{1+e^{-\delta}}{1-e^{-\delta}}\right)^4. \tag{3}
\]

The factor 16 covers the four link types, site endpoints, and
coarse endpoints; the unit displacement between midpoint and
integer-site representatives costs `exp(delta)`. Coarse sources
are a sublattice, so their counting sum is no larger. This is a
fixed norm-conversion constant, not a volume factor. This yields
a positive final C10 support exponent. No radius-`r` ball with
cardinality of order `r^4` is used to declare a kernel's support.
For each fixed flat chart the coefficient depends only on the
perturbation variables and source tags in its declared support.
The constants are uniform in the flat chart parameter.

Ordinary coarse-source derivatives are coefficient derivatives:
a multi-index derivative of total order `n` costs its exact
multi-index factorial times the inverse `n`-th power of the
coarse radius `gR/(4B_g)`. For original odd source tags, extraction
of any specified ordered source subset costs the inverse product
of its declared radii. This follows by expanding each wedge
decomposition in the definition of the C10 norm before taking its
infimum. It does not introduce a Wick-pairing factorial.

For a finite family of full fine rows, choose the positive original
source radii so that their weighted Hilbert row sum lies in the
fixed fine source-row radius used in (14) of the reduction. This
does not remove a coefficient: all of them are recovered by the
displayed inverse radii. Alternatively keep their actual induced
linear substitution norm explicitly. The unchanged fine-source
Gram estimate bounds the exact Gaussian reference source factor.

This proves the complete linear-gluino source polynomial and the
marked version for local gauge/source functions with the declared
analytic coefficient norm. An arbitrary bounded, nonanalytic
gauge function is still allowed in the exact full C10 integration
identity, but it need not satisfy the analytic derivative
hypotheses used here. The same connected analytic marked estimate
for that larger class is not inferred by taking its supremum norm.

Forest gauge-orbit variables are still compact parameters in all
these estimates. The outer normalized Haar integral of each full
coefficient is a contraction. All transformed source rows retain
their complete original cell-path support and Hilbert row norm.
The retained `chi` quadratic is orbit invariant and can be kept
outside that contraction. The remaining reference source terms
are marks; their exact polynomial and all mixed contractions
remain inside it.

There is a genuine scope boundary here. These are uniform
fixed-chart connected activities. A choice of flat chart center
depending on the entire coarse configuration is not automatically
a local function of the declared support. No such global chart
selection or gluing is claimed in this result. Its contribution,
overlap bookkeeping, and compact complement must be dealt with
in the complete gauge construction.

## 4. The actual one-step conclusion

Under the explicit small-coupling criterion in section 1, the
integral in (11) of the reduction has an absolutely convergent
connected expansion in the full even exterior/source coefficient
norm, with a positive support weight and bounds independent of
fine volume and spacing. Add the factored
`V_1(0;bar A,chi,eta)` exactly to the fluctuation logarithm.
The resulting logarithm is the complete connected
output in that chart, not just a fourth-order calculation. The
logarithm's scalar body is the actual positive GOOD normalization.
All factors outside the integral in (11) remain exact, including
the fine Pfaffian at the chart center and the complete non-small
retained Gaussian.

At any fixed exterior degree this statement bounds the complete
spin/color/position kernel and all its marked source coefficients.
Gauge-dependent marks have the analytic scope just specified.
Taking the fourth degree yields a GOOD-region quartic estimate,
but it does not bound the full compact quartic of C07. The omitted
region has not been replaced by an error which is independent
of the separation of the two response pairs.

## 5. The uniform-step interface is a separate remaining hypothesis

The actual next reference fermion kernel is the blocked free
kernel, not the Wilson nearest-neighbor matrix inserted again.
Its exact inverse at block size `b=3^j` contains the already
proved contact coefficient `(1-b^(-1))/2` and the transported
full original inverse. The separate
[`free_blocked_fermion_family.md`](../../sources/free_blocked_fermion_family.md)
now proves a uniform free next-step gap `4374 pi^2` and an explicit
uniform exponential-locality bound for the actual zero-mass
blocked family, including every alias. This is more than exact
composition alone. Uniform analytic link-derivative radii for the
interacting/background-dependent family are still a different
requirement.

Consequently the one-step proof above does **not**, by merely
changing the lattice-unit label, prove all of C11's uniform-step
criterion. The gauge part now has an explicit obstruction:
[`thin_path_scale_obstruction.md`](../thin_path_scale_obstruction.md)
proves that the exact thin-path free gauge covariance on a unit
coarse plaquette is at least `b/4` at unit original coupling.
Thus its effective transverse kinetic form cannot have a fixed
positive lower bound at every depth in the unchanged counting
norm. The independent
[`thin_path_scale_review.md`](thin_path_scale_review.md) verifies
the observable, normalization, all-mode regulator and scope of
that statement.

A complete extension therefore requires a proved gauge block or
running normal form which handles that actual loss, together with
uniform background-dependent determinant/source analytic radii
and nonlinear reconstruction bounds. The separately proved free
fermion result does not supply those gauge estimates. Assuming
membership of a desired class is not a proof of its actual
membership.

Until that interface and the fixed-chart scope pass separate
review, this packet is partial C11 evidence. No completion point
is assigned by this note.
