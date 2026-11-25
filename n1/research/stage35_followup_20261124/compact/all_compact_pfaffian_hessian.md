# Uniform logarithmic Hessian of the complete fine Pfaffian

**24 November 2026. A deterministic input to a compact large-field estimate.**

Use the complete Wilson fine matrix on an arbitrary periodic spatial torus,
with antiperiodic temporal fermions, identity coarse links, and
`|m| <= 1/2592`. All free links have principal Pauli coordinates `u_e`.
The complete fine average is constant in the root-identity forest gauge.
The established all-field inverse bounds are

\[
 L=D_W(m)+Q^\dagger Q,\qquad
 \|L^{-1}\|\le2592,
 \tag{1}
\]

and, between arbitrary fine supports,

\[
 \|1_E L^{-1}1_F\|
 \le4\cdot2592\exp\left[-\frac{\operatorname{dist}(E,F)}{512\cdot2592}\right].
 \tag{2}
\]

The support indicators in (2) are used only to state a matrix block norm.
They do not replace any physical matrix or field integration. These are the
same fine inverse and locality estimates used in the previous
[`quartic_reduction.md`](../../stage35_20261124/quartic/quartic_reduction.md).

## 1. Every logarithm direction and every compact field

The coordinate map is `U_e=exp(u_e)`. For a unit Pauli direction, the
first and second derivatives of its adjoint transport have operator norm
at most one. For example, differentiating the exponential twice gives
the sum of the two ordered simplex integrals, whose simplex volumes
are each one half. Every factor between the generators is unitary on
real coordinates. The corresponding full forward/backward Wilson
matrix derivatives have the conservative bounds

\[
 \|\partial_eL\|\le4,\qquad
 \|\partial_e\partial_e L\|\le4.
 \tag{3}
\]

Both operators are supported on the two endpoint sites, a space of
dimension 24 including every spinor and color entry. Derivatives with
respect to two different free links satisfy `partial_e partial_f L=0`.

Define the scalar logarithm using the positive oriented Pfaffian,
and subtract its value at the all-identity field:

\[
 F(u)=\log\frac{\operatorname{Pf}(CL(u))/\operatorname{Pf}C}
                         {\operatorname{Pf}(CL(0))/\operatorname{Pf}C}.
 \tag{4}
\]

The exact derivative identities are

\[
 \partial_eF=\frac12\operatorname{Tr}(L^{-1}\partial_eL),
 \quad
 \partial_e\partial_fF=
 \frac12\operatorname{Tr}\bigl(
 L^{-1}\partial_e\partial_fL
       -L^{-1}(\partial_eL)L^{-1}(\partial_fL)\bigr).
 \tag{5}
\]

Let `lambda=1/(512*2592)` for the next estimates, and let distance
between links mean distance between their initial vertices in fine
lattice units. The distance between the two endpoint supports is at
least the initial-vertex distance minus two. Two uses of (2), the
24-dimensional trace bound, and (3) give

\[
 \boxed{
 \|\partial_e\partial_fF\|\le
 48\cdot2592\,\mathbf1_{e=f}
 +3072\cdot2592^2 e^{4\lambda}
                  e^{-2\lambda\operatorname{dist}(e,f)}.}
 \tag{6}
\]

The norm on the left is the bilinear operator norm on the two complete
three-dimensional Lie-algebra direction spaces. The factor 3072 is
`(1/2)*24*4*4*4*4`; it includes both inverse-block constants and both
complete hopping derivatives.

With `q=exp(-2 lambda)`, define the explicit constant

\[
 A_2=48\cdot2592+
 12288\cdot2592^2 e^{4\lambda}
                    \left(\frac{1+q}{1-q}\right)^4.
 \tag{7}
\]

There are at most four oriented free-link anchors at a fine site, and
the sum over a periodic lattice is bounded by the corresponding sum
on its infinite cover. Equation (6) and the row/column Schur estimate
therefore prove

\[
 \boxed{\|\operatorname{Hess}F(u)\|\le A_2}
 \tag{8}
\]

uniformly over every compact configuration, every volume, and the
whole mass interval. Although a principal logarithm chart has an
antipodal identification, the matrix exponential and the function
in (4) are smooth on the entire real coordinate space. Taylor's
formula along `t u`, for `0<=t<=1`, is valid even when an endpoint
is on that identification set.

## 2. The full determinant is a quadratic perturbation after rescaling

At identity links the fine inverse is scalar in color. The one-link
derivative has a traceless adjoint color generator. Equation (5)
therefore gives the exact identity

\[
 F(0)=0,\qquad \nabla F(0)=0.
 \tag{9}
\]

Taylor's integral formula and (8) now give the global compact bound

\[
 \boxed{|F(u)|\le\frac{A_2}{2}\sum_e|u_e|^2.}
 \tag{10}
\]

This bound is on the complete fine Pfaffian, not on a selected part
of its spectrum or a formal expansion near zero. It uses the
uniformly invertible fine matrix, so physical coarse zero modes
are permitted.

Set `u_e=g phi_e`, retaining all principal coordinates. For

\[
 0<g\le1,\qquad g^2\le\frac1{96\pi^2 A_2},
 \tag{11}
\]

the non-Abelian Wilson coercivity and (10) imply

\[
 \boxed{
 \frac{S_W(g\phi)}{g^2}-F(g\phi)
       \ge\frac1{192\pi^2}\sum_e|\phi_e|^2.}
 \tag{12}
\]

The earlier global upper bound on the gauge action gives as well

\[
 \left|\frac{S_W(g\phi)}{g^2}-F(g\phi)\right|
 \le\left(12+\frac1{192\pi^2}\right)\sum_e|\phi_e|^2.
 \tag{13}
\]

The two bounds remain true when only any specified subset of free
links is changed and all remaining links are set to identity.
The exact compact Haar density remains in the product reference
measure. No field is cut off at small logarithm and no source
coefficient is discarded.

## 3. Two-region interaction regularity

Group the 240 free links of one coarse cell into a single
720-dimensional real spin. Its Euclidean squared norm is the sum
of `|phi_e|^2` for those links. For two disjoint sets of coarse cells,
subtract from the complete energy in (12) the two energies with
only one set changed. Two integrations of the mixed Hessian
express this difference exactly.

The Wilson part has a mixed second-derivative block norm at most
24 between neighboring coarse cells and vanishes otherwise. Each
plaquette derivative costs at most one, and a link meets six
plaquettes with four links each. For the Pfaffian part, (6) bounds
the cell-to-cell block by 240 times its maximum link-to-link bound.
The fine initial-vertex distance is at least three times the
coarse maximum-coordinate distance minus eight. Hence a sufficient
decreasing radial interaction bound is

\[
 \Psi(r)=\left(24e^{6\lambda}
             +737280\cdot2592^2e^{20\lambda}\right)e^{-6\lambda r}.
 \tag{14}
\]

The factor `g^2<=1` from the Pfaffian derivatives in the scaled
variables was bounded above by one. If the two coarse-cell sets
are `J` and `K`, the interaction difference therefore obeys

\[
 \boxed{
 |U(\phi_{J\cup K})-U(\phi_J)-U(\phi_K)|
 \le\frac12\sum_{x\in J}\sum_{y\in K}
 \Psi(\operatorname{dist}_\infty(x,y))
                  (|\phi_x|^2+|\phi_y|^2).}
 \tag{15}
\]

Here `U` denotes precisely the scaled energy in (12), with fields
outside its displayed set equal to identity, on the same complete
fine lattice in all three terms. The interaction kernel (14) is
summable on the four-dimensional coarse lattice. Every bound is
uniform in the periods. These are the superstability and regularity
inputs checked next in
[`ruelle_probability_application.md`](ruelle_probability_application.md).
