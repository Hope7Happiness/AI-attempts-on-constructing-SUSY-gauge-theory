# A local exact refinement of every compact coarse gauge field

**24 November 2026. Wilson–Majorana, side-three averaged block.**
This note constructs the coarse-to-fine background and relative coordinates
without choosing a global flat center. The construction is exact for every
compact coarse SU(2) configuration. It does not prove stationarity of the
refined background, a curved-background effective-action Hessian, or closure
of C11.

## 1. Definition on the periodic lattice

Write a fine site uniquely as \(3X+r\), with the coarse site \(X\) taken
modulo the coarse periods and \(r\in\{0,1,2\}^4\). For each positive
direction \(\mu\), define the fine background associated with the given
coarse link field by

\[
 E(\bar U)(3X+r,\mu)=
 \begin{cases}
 \mathbf1,&r_\mu=0\text{ or }1,\\
 \bar U(X,\mu),&r_\mu=2.
 \end{cases}                                                     \tag{1}
\]

Thus every boundary-crossing link in a direction has the same coarse
transport, at all 27 transverse offsets. An inverse-oriented edge has
the inverse of its corresponding positive-edge value. Formula (1) uses
one neighboring coarse link, no logarithm of that link and no global gauge
choice. It is defined also at every spatial and temporal seam.

There are 324 positive fine links anchored in an 81-site cell: 216 internal
links and 108 boundary-crossing links. The increasing-coordinate forest
contains 80 internal links. All of them are identity in (1); the 244
nonforest links comprise 136 internal and 108 boundary-crossing links.
No nonforest variable has been solved away.

## 2. Every one of the 81 paths equals its coarse link

The increasing-coordinate root path from \(3X\) to \(3X+r\) uses only
internal links, so its transport in (1) is identity. The length-three line
in direction \(\mu\), starting at that offset, crosses exactly one cell
boundary. Its boundary crossing is at coarse edge \((X,\mu)\), irrespective
of the longitudinal offset \(r_\mu\). Its other two factors are identity.
The reverse root path in the target cell is also identity. Therefore, for
every offset, without commuting any coarse matrices,

\[
 \boxed{P(X,\mu,r;E(\bar U))=\bar U(X,\mu),
              \qquad r\in\{0,1,2\}^4.}                         \tag{2}
\]

At a periodic seam the target root is the periodically identified one.
The length-three line still has exactly one boundary crossing, and the
same proof holds. It also holds when a coarse direction has a single cell;
then the coarse edge is a genuine compact holonomy based at that cell.

The old straight ordered coarse path is one of these 81 paths. Thus its
complete ordered-product value is also exactly \(\bar U\). More generally,
every ordered coarse Wilson line is the value of the corresponding fine
path obtained by replacing each coarse edge by three straight edges.
Winding loops and their ordering are retained.

The normalized averaged kernel consequently has the exact value

\[
 K_{3,\kappa,g}(\bar U(X,\mu)\mid E(\bar U))
       =\frac{e^{4\kappa/g^2}}{Z(4\kappa/g^2)}.                 \tag{3}
\]

Here \(Z\) is the complete SU(2) denominator defined in
[exact_normalization.md](../kernel_normalization/exact_normalization.md).
To obtain (3), apply Haar invariance to its denominator with the common
path value in (2). This scalar is independent of the curvature of \(\bar U\).

## 3. Every fine plaquette is identity or one complete coarse plaquette

For \(\mu<\nu\), use the ordered plaquette based at its initial site.
If neither direction crosses a cell boundary, its four factors are
identity. If just \(\mu\) crosses, the two \(\mu\)-edge factors are the
same \(\bar U(X,\mu)\) and its inverse, while the other factors are
identity. The analogous cancellation holds if just \(\nu\) crosses.
If both directions cross, the four factors are, in their original order,

\[
 \bar U(X,\mu),\quad
 \bar U(X+\mu,\nu),\quad
 \bar U(X+\nu,\mu)^{-1},\quad
 \bar U(X,\nu)^{-1}.
\]

It follows exactly that

\[
 \boxed{
 E(\bar U)_{\mu\nu}(3X+r)=
 \begin{cases}
 \mathbf1,&(r_\mu,r_\nu)\ne(2,2),\\
 \bar U_{\mu\nu}(X),&(r_\mu,r_\nu)=(2,2).
 \end{cases}}                                                   \tag{4}
\]

The coarse-site arithmetic is periodic. Formula (4) therefore includes
plaquettes crossing one or two seams. It is an identity of noncommuting
group words, including the small-period cases; no commutative-background
assumption is made.

For each coarse plaquette the two remaining offset coordinates have nine
choices. In the same Wilson action convention at both lattice sizes,

\[
 \boxed{S_W(E(\bar U))=9S_W(\bar U).}                           \tag{5}
\]

In particular, the supremum of any conjugation-invariant plaquette
distance from identity is unchanged by refinement. Small coarse curvature
gives small fine curvature at the same explicit threshold, while flat
coarse fields give flat fine fields. The complete SU(2) holonomies remain
present. Equation (4) does not assert a new integer topological definition
on arbitrary rough fields.

## 4. Gauge covariance, the exact forest change and Haar normalization

Under coarse root rotations \(h(X)\), extend the rotation constantly over
the fine cell. For an internal edge the two endpoint rotations agree;
for a boundary edge they are the two coarse root rotations. Consequently

\[
 E(h\cdot\bar U)(x,\mu)
     =h(X(x))E(\bar U)(x,\mu)h(X(x+\mu))^{-1}.                 \tag{6}
\]

This covariance is exact at seams as well. Arbitrary original fine gauge
transformations are handled by the existing exact forest change: if the
ordered original root-to-site transport is \(\Omega_x\), set
\(\Omega_{3X}=\mathbf1\) and

\[
 U'_e=\Omega_xU_e\Omega_y^{-1}
 \quad\text{for }e=(x,y).
\]

All forest links become identity. The 80 independent \(\Omega_x\) variables
per cell remain normalized Haar orbit variables, while every nonforest
\(U'_e\) remains an independent SU(2) variable. Recursive Haar invariance
on the tree and left/right Haar invariance on the other links give unit
Jacobian. The complete adjoint Majorana change has determinant one in
color at every spin and site, hence unit oriented Berezin Jacobian.

At fixed \(\bar U\), introduce the right relative link

\[
 R_e=E(\bar U)_e^{-1}U'_e,\qquad
 U'_e=E(\bar U)_eR_e                                      \tag{7}
\]

for every one of the 244 nonforest links. Left Haar invariance gives
\(dU'_e=dR_e\) exactly. Since the retained \(\bar U\) is unchanged, this
remains an exact joint change of variables when \(\bar U\) is integrated:
apply that equality for each fixed \(\bar U\) and then use compact Fubini.
No extra determinant comes from the dependence of \(E\) on \(\bar U\).

Equation (6) implies that \(R_e\) transforms by conjugation with the root
rotation of its endpoint cell. Its principal Lie-algebra ball therefore
rotates by the complete adjoint action. Euclidean three-dimensional balls
and their Haar density are invariant under this rotation.

For the same Pauli-coordinate convention as the kernel proof, write
\(R_e=\exp(iu_e\cdot\sigma/2)\) on \(|u_e|<2\pi\). Its measure is exactly

\[
 dR_e=\frac1{16\pi^2}
     \left[\frac{\sin(|u_e|/2)}{|u_e|/2}\right]^2d^3u_e.       \tag{8}
\]

The closed principal ball with its boundary identification represents
all SU(2). Its boundary is the single group element minus identity, with
no Haar atom. Integrating a smaller product-ball GOOD region is therefore
a specified partial integral in an exact full-domain parametrization;
the rest remains its compact complement. There is no need to choose
overlapping global flat centers to define (7).

The forest coisometry is constant in these coordinates because its paths
are forest paths. All original source rows and orbit variables are still
transformed and integrated. The gauge construction is periodic; fermionic
antiperiodic signs stay on their original temporal shifts and in the
already specified Majorana kernels. Formula (1) introduces no change of
spin structure.

## 5. The normalized kernel remainder extends to this background

Keep \(\bar U\) fixed and expand all relative links in (7), together with
a relative output fluctuation at that coarse edge. By (2), every zero-field
path has value \(\bar U\). Multiplying its path by \(\bar U^{-1}\), move
the fixed background factors into conjugations of the individual
fluctuation factors. This is an exact rearrangement of their ordered
product. A conjugated Pauli generator has the same operator norm \(1/2\).
The root/line/root path has at most 19 factors; including the output
fluctuation gives at most 20.

The complete matrix coefficient majorants in
[exact_normalization.md](../kernel_normalization/exact_normalization.md)
therefore apply unchanged. The relative arithmetic path matrix is identity
at zero field, has the same determinant normalization and obeys the same
zero-free complex bound. The linear path derivative is the actual
average of all transported link variations. Denote this explicitly
determined derivative by \(B_{\bar U}\); its transport matrices are unitary
adjoint rotations, and it includes every path and color.

With \(\kappa=1\), for coordinate radius \(s\le1/480\) and the stated
small-coupling domain, the full remainder after extracting the principal
quadratic \(-|\bar u-B_{\bar U}u|^2/(2g^2)\) is bounded per coarse edge by

\[
 \boxed{324000\,s^3/g^2+5400s^2.}                             \tag{9}
\]

This keeps the denominator and every Taylor degree. Its support is the
same two neighboring cells. Fixed-background unitary conjugation does not
increase the matrix-operator coefficient majorant; a claim of unitary
invariance of a canonical exterior coefficient norm is not used here.
The finite-width quadratic normalization corrections remain in the second
term of (9), exactly as in the original normalization proof.

## 6. What has and has not been supplied

Equations (1)–(9) supply local relative coordinates at every actual compact
coarse field, the exact Haar measure, all averaging paths, a small-curvature
refinement and the full nonlinear normalized-kernel bound. They remove the
need for a globally selected flat center in this coordinate construction.

The reference is not claimed stationary. At a curved coarse field the
Wilson action generally has a nonzero fine linear force. Treating its
term as a small analytic remainder would cost a factor of the background
curvature times \(s/g^2\); at curvature and radius both \(g^{7/8}\), this
power is \(g^{-1/4}\). It cannot be called small. One must complete the
linear term with a proved local mean, or solve a suitable background
stationarity equation and control its remainder.

The actual repeated nonlinear gauge reference, its curved Hessian and
source-dependent interaction domain still need proof. The existence of
the local coordinates and the kernel bound does not establish those
properties or the C11 milestone.

`verify_staircase_reconstruction.py` checks all fine plaquettes and all
81 paths on periodic coarse sides one, two and three as identities of
noncommuting free-group words. Its finite certificate is
[staircase_reconstruction_certificate.json](staircase_reconstruction_certificate.json).
The analytic and measure statements are the proofs above, not conclusions
inferred from that finite certificate.
