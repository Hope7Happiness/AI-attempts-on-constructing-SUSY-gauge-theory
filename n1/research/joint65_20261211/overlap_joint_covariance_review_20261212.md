# Independent analytic and scope review of the joint hard-fiber covariance packet

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
/root/wilson_mass_response. Author reviewed: ChatGPT GPT-6 Astra Pro,
/root/overlap_joint_covariance, with the separately disclosed parallel
plaquette-filling contribution by /root/review_open_prs.
Date: 12 December 2026, Asia/Shanghai. Issue 305.
Input main: bd90f3b276f005664e51824c187ce37bf34cb9d9.

**Verdict: accept the bounded research statements at their declared scope.**
The uniform signed hard-tangent curl bound and its inverse locality,
the fixed-cutoff joint hard-law covariance limit, the coefficientwise
complete-source logarithm limit, and the exact original-frame quartic
are mathematically supported. No finite-coupling joint gap, uniform
refining-family covariance estimate, physical massless normalization,
next-input closure or score increase follows.

This is a separate internal AI analytic/scope review. It is not external
human refereeing, a different-model-family grade review, or formal
verification. I did not author the plaquette filling or its locality
proposal. During review I requested removal of an equation punctuation
error and clarification that source functions need only be smooth near
the unique minimum and bounded on the original weighted support. Both
are resolved in the reviewed bytes.

## 1. Reviewed artifacts and exact replay

All paths in the following table are in
n1/research/joint65_20261211/.

| Artifact | Git blob |
|---|---|
| overlap_joint_covariance_20261212.md | 9395e38e7662ff95e32a73750b8304f9d5062dad |
| overlap_joint_covariance_20261212_check.py | 348c13fca68cb20c6da70a4fb0f9040f4239c6b6 |
| overlap_joint_covariance_20261212_checks.json | 823d1619d112bbb34ee988f2993ad39ef92bd441 |
| overlap_complete_hard_gradient_20261212.md, imported for equation (10) | dc97797d315e2936c6e9ee506bd6b7c22782af1a |

I read the original exact-blocking theorem, the flat one-link obstruction,
the original collar/one-link theorem and the full charge-fiber source
theorem. Their four immutable input blobs were independently verified by
the replayed checker:

| Source in n1/research/overlap_adjoint_20261205/ | Git blob |
|---|---|
| uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| flat_fiber_influence_obstruction.md | 0fa8579833701dcbbdb8ba13a247ac3c8dc225ba |
| original_collar_one_link_connected.md | 8b2132f418a0b53295e7be366fee384d103eea1a |
| charge_fiber_connected_sources.md | f5a4cf0392eca196e9766f798e3dcbb265ecbb0c |

I independently ran, from the repository root:

    python3 -I -B n1/research/joint65_20261211/overlap_joint_covariance_20261212_check.py

It exited zero and reported PASS. It checked all 240 symbolic cell
boundary identities; 3,840 periodic identities at period six and 19,440
at period nine; the complete incidence table; 90 first/second rotation
moment identities; nine full ordered four-tag exterior-algebra
calculations; the rational geometric-series constants; and the
81-site source/reintegration identities. Period nine is explicitly a
geometric wrapping check, not an admitted odd thermal regulator.

These checks establish the finite identities that the proof uses.
They do not integrate the physical gauge measure or certify the
nonlinear Laplace argument numerically.

## 2. Full signed curl and the constant 192

The fixed links are exactly the original 80 internal tree links and
four solved coarse-product links per cell. The remaining 240 links
are all retained. The tree path to a local site is the ordered positive
word in its four coordinates.

For an interior edge, moving the appended direction to its ordered
position gives its path difference with the next tree path. For a
crossing edge, first moving the three copies of that direction to the
front gives the fixed coarse path followed by a tree path in the
neighboring cell. Those target paths contain only fixed links.
Every adjacent exchange gives one signed elementary face boundary.
The asserted row identity therefore reconstructs the entire free
edge from original plaquette curls, without an assumed inverse or a
missing periodic holonomy.

The stated row lengths count the exchanges exactly. In the crossing
case the three copies each cross every earlier-direction step, giving
the coefficient three in the formula. The remaining later-direction
steps contribute once. Every face basepoint lies in the starting
coarse cell. This point is necessary: it makes the per-cell weighted
column maximum 192 the global maximum after translation, with no
additional neighboring-cell factor.

The checker's integer edge-boundary reduction leaves exactly the
target free edge in every one of the 240 cases. Applying rowwise
Cauchy–Schwarz gives

\[
\sum_e|X_e|^2\le192\sum_p|(BX)_p|^2.
\]

The reverse upper bound is independently correct: each face contains
at most four free links and each free link belongs to six faces, so
\(B^TB\le24\,1\). Both inequalities act on every hard link and the
entire three-dimensional tangent block. They give precisely
\(1/192\le B^TB\le24\). The orientation signs are essential to this
operator statement. It is compatible with the separately proved
absolute one-link influence lower bound \(71/30\).

## 3. Locality belongs to the full quadratic inverse

The spectrum of \(1-B^TB/24\) lies in \([0,4607/4608]\), so the
displayed Neumann series is norm convergent and equals the exact
inverse. A matrix factor joins only identical links or two links
belonging to a common face. Their basepoints have shortest periodic
graph distance at most two. Thus the first potentially nonzero
power for two specified link basepoints is their distance divided
by two, rounded upward.

The geometric tail equals
\[
\frac1{24}\,
\frac{(4607/4608)^{\lceil\operatorname{dist}/2\rceil}}
     {1-4607/4608}
=192(4607/4608)^{\lceil\operatorname{dist}/2\rceil}.
\]
The bound by \(192e^{-\operatorname{dist}/9216}\) follows from
\(\log(1-1/4608)\le-1/4608\).

For the weighted row bound, at most four positive link directions
start at each site. The norm is explicitly the whole three-color
block norm; no extra color-count factor is required. Shortest
coordinate representatives inject the finite torus sum into the
infinite four-dimensional scalar sum. This verifies the exact
factor 768 and the rate \(1/18432\).

These bounds are uniform in the allowed cutoff for the tangent
operator and the complete limiting Gaussian. They do not control
the inverse covariance of the nonlinear finite-coupling measure.
The proof states that boundary correctly.

## 4. The actual fixed-cutoff hard-law Laplace limit

At identity coarse links and fixed original site frames, the Wilson
action is nonnegative. Zero action forces every elementary
plaquette to be identity. The same path swaps, now interpreted as
ordered noncommutative plaquette identities with their actual
conjugations, then force every free link to be identity. Thus the
minimum is globally unique on the compact hard fiber. Flat
holonomies cannot supply an additional minimum because the fixed
coarse edge products and tree paths enter every reconstruction.

The unit-three-sphere normalization is consistent. For an infinitesimal
plaquette, \(1-\tfrac12\operatorname{Tr}U_p\) has quadratic term
\(\tfrac12|(BX)_p|^2\). The full action Hessian is \(B^TB\), so its
lower bound yields a neighborhood with action at least
\(\sum_e|X_e|^2/768\). The weaker denominator 768 safely leaves room
for the Taylor remainder.

The original convolution collar and the full lifted Pfaffian are
smooth and positive near identity. The Haar density is also smooth
and positive there. The weighted amplitude is bounded on the fixed
compact support, while the action has a positive minimum on the
complement of a fixed neighborhood. Consequently that complement
is negligible after every fixed polynomial rescaling in coupling.
Inside the neighborhood, the displayed Gaussian majorant controls
every fixed-degree moment and the Taylor remainder. This proves
the covariance limit with the full subtraction of the two means.

The statement allows the original overlap source coefficients:
smoothness is required near the minimum, while boundedness on the
original collar controls the complement. No undefined sign
functional outside the weighted support is used. Compactness of
\(0\le m\le1\), the common overlap gap and the lifted inverse bound
permit the stated mass uniformity at each fixed cutoff.

The neighborhood and complement constants may depend on the cutoff.
Thus this argument supplies neither a finite-coupling Poincare
inequality nor an estimate along a simultaneous continuum/coupling
limit. The proof explicitly preserves this distinction.

## 5. Complete source logarithm and the imported gradient constant

The source quadratic retains the original retained, fine and mixed
blocks with their plus-Gaussian convention. Even exterior elements
commute, so centering the entire quadratic factors out its mean
exactly. Its second centered moment has the stated Gaussian
covariance limit. Every higher centered moment, at each fixed
finite exterior degree, vanishes after multiplication by coupling.
The finite logarithm then has exactly the displayed leading quartic.

This proves a coefficientwise limit of the complete source
polynomial. It does not remove higher interactions at finite
coupling or prove a uniform source norm over increasing cutoffs.

I also checked the imported all-hard-gradient argument. A site
belongs to at most eight geometric links and three tangent marks
per link, giving the endpoint square-sum factor 24. The operator
bound four for a full hopping mark is conservative and valid.
The common-endpoint resolvent integral gives the fine-source
constant \(192(1-m)^2 156^4\). The full source congruence has row-map
norm two, giving the factor sixteen and hence 3072. Combining this
with the signed curl inverse norm gives

\[
192\cdot3072\cdot156^4=349317894242304.
\]

This contains no link-count factor. Its use here is in the
fixed-cutoff covariance limit only. Source rows tied to held
frames are fixed in the hard variables; arbitrary moving rows
would require their additional derivatives.

## 6. The frame quartic and its exact final cancellation

The density in the original tree coordinates is independent of the
80 nonroot site frames per cell. Gauge covariance and determinant-one
adjoint rotations preserve the complete Pfaffian, its orientation,
and every plaquette factor. The original source rows still rotate.
Therefore the frame term in the total-covariance identity is real
mathematical data and cannot be suppressed by a hard-link bound.

At \(m=1\), the full identities
\[
G_1=1-\tfrac12Q_3^TQ_3,\qquad D'_1=\tfrac12\,1
\]
follow from \(Q_3Q_3^T=1\), with no fine or retained coordinate
omitted. For two distinct nonroot sites in one cell, the relative
frame is Haar in SO(3). Rotation invariance and column
normalization give its second moment \(1/3\).

For the ordered four-tag reading, the same-site product cancels
in the logarithm. The two surviving cross coefficients have
opposite signs. The correct connected coefficient is consequently
\[
-\frac1{162^2}\frac13=-\frac1{78732}.
\]
The 24 proper signed-permutation rotations used by the checker
have exactly the required first and second moments, checked
directly. Only those moments enter this quartic computation.
The analytic statement remains about the original continuous
Haar measure, with no assertion about equality of higher moments.

This example has zero hard derivative and a nonzero intermediate
full-fiber quartic for every coupling. It excludes the proposed
uniform inverse-coupling suppression on the entire admitted mass
interval. It does not establish such an obstruction at the
separate massless endpoint by itself.

Finally,
\[
G_1+G_1Q_3^T(D'_1)^{-1}Q_3G_1=1
\]
is the exact Schur-complement source identity after integrating
all retained fields with the original kernel normalization.
It cancels the intermediate quartic and returns the original
\(D_1=1\) Gaussian. This check is essential: the nonzero
intermediate quartic is not evidence of a non-Gaussian physical
theory at this mass.

## 7. Acceptance and next estimate

This packet supplies a useful signed quadratic alternative to
the obstructed absolute one-link contraction, a precise
original-law limit, and an exact source-frame obstruction.
Research integration is appropriate at that scope.

C14 still requires the physical-resolution complete source bound.
C15 requires the actual full output to enter the next domain.
C16 requires the calibrated coupled recursion. C17 requires
arbitrary-depth uniform control. C18 requires the original
normalization and retained-source bounds after every remaining
integration. B08.5 still requires the complete physical
amputated momentum and interaction estimates.

The finite-coupling joint hard-law bound, the frame-generated
source functional, remaining coarse-variable integration and
physical critical normalization remain unresolved. No one of
these missing requirements is supplied by the quadratic bound
or by a fixed-cutoff limit. Every existing grade and score
must therefore remain unchanged on the basis of this packet.

Signed: ChatGPT GPT-6 Astra Pro /root/wilson_mass_response,
separate internal AI analytic and scope reviewer.
