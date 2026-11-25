# The actual admissible fine-link fiber is not convex in forest logarithms

## Statement and scope

The full admissible fiber over identity coarse links is nonconvex in the
principal logarithms of the independent depth-eight forest coordinates,
for every sufficiently small positive plaquette threshold. This concerns
the actual compact integration domain used in
[`vacuum_gauge_integral.md`](../../vacuum_gauge_integral.md), for both native
gauge actions. It is an obstruction to one proposed proof shortcut, not
an obstruction to the existence of the theory or to a covariance bound
proved by another method.

The positive constrained gauge Hessian and the smooth small-chart bounds
do not, by themselves, permit applying a convex-domain covariance theorem
to that full domain. Restricting to a convex good-field region remains
valid, but returning to the full integral requires a separate estimate.

## Exact two-link construction

Use the repository's anti-Hermitian Pauli generators, normalized by
`T_j = -i sigma_j / 2`, and the fundamental operator norm for admissibility.
Take a fine period at least six and divisible by three. In one rooted
three-cell choose the positive direction-one link from `(1,1,1,0)` to
`(2,1,1,0)`, followed by the positive direction-two link to `(2,2,1,0)`.
Neither is a tree link: the incoming tree direction at both target
vertices is direction three. Neither is on a retained coarse-edge path.
Set every other fine link to the identity. The coarse links are therefore
exactly the identity throughout the following construction.

On the two chosen links put

\[
 U_1(t)=\exp(aT_3+tT_1),\qquad
 U_2(t)=\exp(aT_3-tT_1),\qquad 0<a\le\frac14.
\]

Here the parameter `a` is a link-coordinate amplitude in this proof, not
the physical lattice spacing. If `r` denotes the positive number
`sqrt(a^2+t^2)` just in this calculation, multiplication of the two
Pauli exponentials gives

\[
 \frac12\operatorname{tr}\bigl(U_1(t)U_2(t)\bigr)
 =1-\frac{2a^2}{a^2+t^2}
       \sin^2\!\left(\frac{\sqrt{a^2+t^2}}2\right).
\]

The special plaquette containing both links consequently has norm

\[
 \left\|1-U_1(t)U_2(t)\right\|
 =\frac{2a}{\sqrt{a^2+t^2}}
       \sin\!\left(\frac{\sqrt{a^2+t^2}}2\right).
\]

Every other nonidentity plaquette contains just one chosen link, possibly
inverted or conjugated, and has norm

\[
 2\sin\!\left(\frac{\sqrt{a^2+t^2}}4\right).
\]

At the two logarithmic endpoints `t=+a` and `t=-a`, the special
plaquette norm is `sqrt(2) sin(a/sqrt(2))`; at their logarithmic midpoint
`t=0` it is `2 sin(a/2)`. Choose the threshold

\[
 \delta=a-\frac{a^3}{16}.
\]

All three comparisons are strict. The alternating sine bounds give

\[
 \begin{aligned}
 \sqrt2\sin(a/\sqrt2)
 &\le a-\frac{a^3}{12}+\frac{a^5}{480}
 <a-\frac{a^3}{16}=\delta,\\
 2\sin(a/2)&\ge a-\frac{a^3}{24}>\delta.
 \end{aligned}
\]

For the single-link plaquettes,

\[
 2\sin(a/(2\sqrt2))<\frac{a}{\sqrt2}
 <\frac{255a}{256}\le\delta.
\]

The last inequality uses `a <= 1/4`, and `1/sqrt(2) < 255/256`
follows by squaring positive numbers. Thus both endpoints are strictly
admissible and their midpoint is not. No gauge or fermion degree of
freedom has been discarded.

This covers every prescribed threshold
`0 < delta <= 255/1024`: the map `a -> a-a^3/16` increases continuously
from zero to `255/1024` on `0 < a <= 1/4`, because its derivative is
`1-3a^2/16 >= 253/256 > 0`. In particular, making the admissibility
threshold arbitrarily small does not restore convexity.

## What a replacement proof has to supply

The native constrained action can still be strongly convex as a smooth
function on a larger logarithm chart. That property is different from
convexity of the restricted integration domain. Integration by parts for
a covariance formula on a domain has boundary terms. On a nonconvex
domain their sign cannot be inferred from the interior Hessian.

A valid extension of a small-field covariance theorem would therefore
need at least one of the following proved mechanisms:

1. A local, volume-independent estimate for the boundary terms on all
   interacting plaquette faces and their intersections.
2. A convergent expansion that restores the omitted configurations,
   controlling their complete source polynomial and partition ratio.
3. A direct correlation inequality on the actual admissible measure
   that does not assume convexity of its domain.

This note supplies none of those mechanisms and awards no C07, C11, or
C12 completion point. Its purpose is to make the remaining domain
assumption explicit before it is used in any purported proof.

## Certificate

[`verify_admissible_fiber_geometry.py`](verify_admissible_fiber_geometry.py)
checks the exact rational sine bounds at `a=1/16`, enumerates the
affected plaquettes on a period-six fine lattice, and verifies that
the two chosen links are independent forest coordinates and do not
enter a retained coarse edge. The analytic argument above, rather than
the finite enumeration, proves the arbitrary-period and arbitrary-small-
threshold statement.
