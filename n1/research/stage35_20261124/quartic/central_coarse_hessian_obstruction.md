# A coarse center defect with exact conditional Hessian zero directions

**24 November 2026. An exceptional-background obstruction, not a mixing counterexample.**

This note concerns the full compact coarse image of the actual
three-to-one Wilson block. It does not challenge a theorem on a
specified small coarse-background chart. It shows why a strictly
positive bosonic Hessian at every conditional saddle cannot be
assumed uniformly over all coarse fields.

Take a periodic coarse torus with at least three sites in every
direction. Set one coarse edge equal to the fundamental SU(2)
center element `-1` and every other coarse edge equal to `1`.
Use the exact forest coordinates on this fiber. There are no
restrictions on the other fine compact links.

## 1. Every entirely central fine field costs at least 48

The six coarse plaquettes incident on the distinguished edge have
holonomy `-1`. Suppose all fine links are central. On any of these
coarse plaquettes, multiplication of the nine elementary fine
plaquette signs gives the coarse sign exactly: all internal link
signs cancel. At least one of those nine fine plaquettes must
therefore be negative.

The six coarse plaquette interiors use disjoint sets of fine
plaquettes. Thus at least six fine plaquettes are negative. Each
contributes exactly

\[
 4\left(1-\tfrac12\operatorname{Tr}_{\rm fund}(-1)\right)=8
\]

to the unit-coupling Wilson action. Hence every entirely central
fine field on this fiber satisfies

\[
                         S_W\ge48.                  \tag{1}
\]

This bound is attained by leaving every fine link equal to identity
except the solved third link on the distinguished coarse edge,
which is `-1`.

## 2. A complete trial field on the actual fiber costs exactly 36

Let `T=-i sigma_3/2`. Put

\[
                  U=\exp[(2\pi/3)T]                \tag{2}
\]

on each of the three consecutive fine links of that coarse edge,
and identity on all other fine links. Their ordered product is
`exp(2 pi T)=-1`, while every other coarse edge product is identity.
The trial therefore belongs to the same exact coarse fiber.

No elementary plaquette contains two of these collinear
consecutive links. Each belongs to six fine plaquettes, so exactly
18 plaquettes have holonomy (2) or its inverse. Since

\[
 \tfrac12\operatorname{Tr}_{\rm fund}\exp[(2\pi/3)T]
 =\cos(\pi/3)=1/2,
\]

each costs two. The total trial action is exactly

\[
                         S_W=36.                    \tag{3}
\]

The root-identity forest change of coordinates preserves this
action and the fixed coarse products. In forest gauge the trial
can therefore be compared with every other field on the compact
product of its 240 free links per cell.

## 3. A noncentral minimum has exact color-orbit zero directions

Compactness supplies a global minimum of the conditional Wilson
action. Equations (1)--(3) imply that no such minimum can have all
fine links central.

Every prescribed coarse link is central. Simultaneous conjugation
of all free fine links by the same SU(2) element preserves these
coarse links, the identity forest, the product Haar law and the
Wilson action. A noncentral minimum has at least a two-dimensional
orbit under this operation: the centralizer of a noncentral
SU(2) element has dimension one, whereas SU(2) has dimension three.

The action is constant on this orbit. At a stationary minimum its
second derivative along each orbit tangent is therefore zero.
The Hessian is positive semidefinite there, so those nonzero
tangents belong to its kernel. In particular

\[
 \boxed{\text{the conditional bosonic Hessian has at least two
 exact zero directions at a global minimum on this coarse fiber}.}
 \tag{4}
\]

These directions have not been removed from the integration.
One cannot transfer the identity-fiber vacuum bound `1/192`
to all coarse backgrounds in these fixed root-identity forest
coordinates. They arise from a residual global color orbit; an
additional exact treatment of that orbit could remove these
coordinate zero directions. This example does not rule out such
a treatment or assert a failure of every possible gauge-coordinate
prescription.

## 4. The complete positive fine Pfaffian does not remove the example

Keep `|m|<=1/2592`. At an entirely central fine field, every adjoint
link is identity. The actual fine operator and the actual within-cell
average therefore have their free adjoint values, independently of
the center signs. Denote this common positive fine weight by
`W_f(1,m)`.

For the trial in (2), only three original fine hopping pairs
change. Their difference has rank at most 24. Only the root
cell's forest average changes, so the difference of the two
`Q^dagger Q` operators has rank at most 24 as well. Consequently
the complete fine matrices differ by rank at most 48. Using
`||L||<=10` and `||L^(-1)||<=2592` exactly as in
[`local_fermion_comparison.md`](local_fermion_comparison.md) gives

\[
 \frac{W_f(\text{trial},m)}{W_f(1,m)}
                         \ge25920^{-24}.             \tag{5}
\]

Consider the invariant energy relative to product Haar measure,

\[
                         S_W-g^2\log W_f.            \tag{6}
\]

For every central configuration it is at least
`48-g^2 log W_f(1,m)`. At the trial it is at most
`36-g^2 log W_f(1,m)+24g^2 log25920`. Thus the trial is strictly
better than every central configuration whenever

\[
                    0<g^2<\frac1{2\log25920}.        \tag{7}
\]

The full lifted energy (6) is smooth on the compact fiber because
the fine Pfaffian is strictly positive. It is also invariant under
the same simultaneous color conjugation. Its global minimum is
therefore noncentral and retains the orbit Hessian zero directions
throughout (7), uniformly in the lattice volume.

## 5. Exact implication for the remaining proof

The coarse field in this example has six maximally nontrivial
coarse plaquettes. A small-curvature or small-link-log background
theorem can explicitly exclude it, while an analysis of the full
coarse image must control its contribution with the actual coarse
weight and complete sources.

The example does not prove that the resulting conditional
quartic fails a rooted norm: a global color orbit associated with
a localized coarse defect can still have localized physical
responses. It proves only the stated failure of a uniform
all-background positive saddle Hessian in the present forest
prescription. Further integration or coordinate treatment of the
residual orbit is possible in principle and would need its own
source/measure accounting. Handling such backgrounds by their
relative connected weights remains part of C12; this is no
fundamental obstruction to coarse gauge integration.
