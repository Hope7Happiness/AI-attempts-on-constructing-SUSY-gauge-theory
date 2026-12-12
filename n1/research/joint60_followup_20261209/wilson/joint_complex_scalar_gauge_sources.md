# Joint complex scalar and gauge sources with arbitrary gauge-history spectators

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`.
Date: 9 December 2026, Asia/Shanghai. Issues #16 and #270; Wilson–Majorana
C14/C18 supplier, input main `fc5e916a1e54ce8b706c9bd33968612c6573233f`,
tree `e4852d420cb2baca041978d3710957623b5ae9a2`.

This note uses the [companion pointwise positivity theorem](local_mass_history_bound.md) for the complete
polynomial in the original site-dependent scalar masses. It combines that
theorem with the already proved exact local-mass coefficient budget in
[`local_mass_sources.md`](../../intrinsic_covariance_20261125/local_mass_sources.md),
equations (13)–(17). The new assertion allows an arbitrary bounded function
of the full gauge history and simultaneous complex gauge couplings. No
conditional gauge field, absolute-Pfaffian replacement, or field restriction
is used. The original negative-exponent Majorana orientation is unchanged.

## 1. Full source integral and its coefficient budget

Use the original compact Wilson action and the positive thermal partition
at real `beta >= 0`, `m >= 0`. Spatial fermions are periodic and temporal
fermions antiperiodic. All temporal holonomies remain integrated. The
number of four-dimensional sites is the existing `V`; there are `6V`
elementary plaquettes, counted with the original action multiplicity.

The inherited local mass shifts are `delta_y`. In this note `delta beta_p`
means an external complex change in the existing Wilson coupling on
plaquette `p`; it does not alter the gauge domain. With the original
normalized fundamental trace `W_p`,

\[
0\le 1-W_p\le2,\qquad
e^{-\beta\sum_p(1-W_p)}
\longmapsto
e^{-\beta\sum_p(1-W_p)}e^{-\sum_p\delta\beta_p(1-W_p)}.
\tag{1}
\]

Write the deformed integral without introducing a new measure:

\[
Z(\beta+\delta\beta,m+\delta)
=\int dU\,
 e^{-\sum_p(\beta+\delta\beta_p)(1-W_p)}
 \frac{\operatorname{Pf}(C D_W(m+\delta))}{\operatorname{Pf}(C)}.
\tag{2}
\]

The companion theorem proves that every coefficient of the Pfaffian
polynomial in all `delta_y`, expanded at real `m >= 0`, is nonnegative
at each original gauge field. This statement includes all powers zero
through six at every site and the complete twelve-coordinate saturation.
The integrated coefficient estimate from the pinned local-mass theorem is

\[
\frac1{Z(\beta,m)}\int dU\,e^{-\beta\sum_p(1-W_p)}
 [\prod_y\delta_y^{k_y}]
 \frac{\operatorname{Pf}(C D_W(m+\delta))}{\operatorname{Pf}(C)}
\le \prod_y {6\choose k_y}(1+m)^{-k_y}.
\tag{3}
\]

There are no cancellations inside the left side of (3). For any bounded
complex gauge-history function `H(U)`, its absolute value can therefore
be inserted before the full gauge integral, at a cost `||H||_infinity`.
The coefficient of a gauge-coupling power contributes precisely
`(-(1-W_p))^(j_p)/j_p!`. Thus every mixed coefficient satisfies

\[
\begin{aligned}
&\frac1{Z(\beta,m)}
\left|[\prod_y\delta_y^{k_y}\prod_p(\delta\beta_p)^{j_p}]
 \int dU\, H(U)
 e^{-\sum_p(\beta+\delta\beta_p)(1-W_p)}
 \frac{\operatorname{Pf}(CD_W(m+\delta))}{\operatorname{Pf}(C)}\right|\\
&\qquad\le\|H\|_\infty
 \prod_y {6\choose k_y}(1+m)^{-k_y}
 \prod_p\frac{2^{j_p}}{j_p!}.
\end{aligned}
\tag{4}
\]

Here every `k_y` ranges from zero to six, and every `j_p` is a
nonnegative integer. The finite mass polynomial and the entire gauge
exponent have no omitted degree. Summing their full absolute series gives

\[
\begin{aligned}
&\frac1{Z(\beta,m)}\int dU\,e^{-\beta\sum_p(1-W_p)}
 |H(U)|\,
 \left|e^{-\sum_p\delta\beta_p(1-W_p)}
 \frac{\operatorname{Pf}(CD_W(m+\delta))}{\operatorname{Pf}(C)}\right|\\
&\qquad\le\|H\|_\infty
 e^{2\sum_p|\delta\beta_p|}
 \prod_y\left(1+\frac{|\delta_y|}{1+m}\right)^6.
\end{aligned}
\tag{5}
\]

The same right side bounds the sum of the absolute mixed Taylor
coefficients with those radii. These are original vacuum units: the
denominator is `Z(beta,m)`, not an integral of the modulus.

## 2. An explicit zero-free neighborhood and normalized readings

In the difference from the undeformed integrand, remove only the common
constant Taylor coefficient. Positivity of the mass coefficients and
absolute convergence of the gauge exponential then give

\[
\left|
\frac{Z(\beta+\delta\beta,m+\delta)}{Z(\beta,m)}-1
\right|
\le
 e^{2\sum_p|\delta\beta_p|}
 \prod_y\left(1+\frac{|\delta_y|}{1+m}\right)^6-1.
\tag{6}
\]

Consequently the deformed original partition is nonzero whenever

\[
2\sum_p|\delta\beta_p|
+6\sum_y\log\left(1+\frac{|\delta_y|}{1+m}\right)<\log2.
\tag{7}
\]

For a fixed finite set of marked sites and plaquettes this condition
does not depend on the ambient volume or on separations between marks.
It applies at `m=0` even though individual background Pfaffians can vanish.

For any bounded gauge-history spectator, dividing (5) by the exact lower
bound from (6) gives

\[
\left|\langle H\rangle_{\beta+\delta\beta,m+\delta}\right|
\le\|H\|_\infty\,
\frac{e^{2\sum_p|\delta\beta_p|}
 \prod_y(1+|\delta_y|/(1+m))^6}
 {2-e^{2\sum_p|\delta\beta_p|}
 \prod_y(1+|\delta_y|/(1+m))^6}.
\tag{8}
\]

Subtracting the undeformed normalized reading before the same division
also gives

\[
\begin{aligned}
&\left|\langle H\rangle_{\beta+\delta\beta,m+\delta}
       -\langle H\rangle_{\beta,m}\right|\\
&\quad\le2\|H\|_\infty
\frac{e^{2\sum_p|\delta\beta_p|}
 \prod_y(1+|\delta_y|/(1+m))^6-1}
 {2-e^{2\sum_p|\delta\beta_p|}
 \prod_y(1+|\delta_y|/(1+m))^6}.
\end{aligned}
\tag{9}
\]

No factorization of `H` into single-time observables occurs in (4)–(9).
Only its boundedness and independence of the external source parameters
are required.

## 3. A finite-volume joint neighborhood containing the negative mass tube

Set the undeformed mass to zero. Let `m` now be the uniform complex
mass and `delta beta` the common complex shift of every plaquette
coupling. The same proof supplies the following closed neighborhood
for every finite allowed volume and every real `beta >= 0`:

\[
|m|\le\frac1{12V},\qquad
|\delta\beta|\le\frac1{192V}.
\tag{10}
\]

Its complete series budget is bounded explicitly by

\[
e^{12V|\delta\beta|}(1+|m|)^{6V}
\le e^{1/16+1/2}=e^{9/16}<\frac95.
\tag{11}
\]

For the last strict inequality,

\[
\log\frac95
=2\int_0^{2/7}\frac{dt}{1-t^2}
>\frac47>\frac9{16}.
\tag{12}
\]

Therefore throughout (10), with the same original normalization,

\[
\boxed{
\left|\frac{Z(\beta+\delta\beta,m)}{Z(\beta,0)}-1\right|<\frac45,
\quad
\left|\frac{Z(\beta+\delta\beta,m)}{Z(\beta,0)}\right|>\frac15,
\quad
|\langle H\rangle_{\beta+\delta\beta,m}|\le9\|H\|_\infty.}
\tag{13}
\]

For `V=N^4`, (10) contains the entire prescribed interval
`-1/(12N^4) <= m <= 0`. The coupling radius here has power `N^(-4)`.
It bounds the vacuum partition and bounded gauge-history readings; it is
not a lower bound for the physical Ward probe determinant.

Cauchy's formula in the two complex source variables gives, for all
nonnegative integers `p,q`,

\[
\left|
\left.\partial_m^p\partial_\beta^q
       \langle H\rangle_{\beta,m}\right|_{m=0}
\right|
\le9\|H\|_\infty\,p!q!\,(12V)^p(192V)^q.
\tag{14}
\]

The analytic logarithm fixed to zero at the undeformed point obeys

\[
\left|\log\frac{Z(\beta+\delta\beta,m)}{Z(\beta,0)}\right|
\le\sum_{j\ge1}\frac{(4/5)^j}{j}=\log5.
\tag{15}
\]

For `p+q >= 1`, its mixed connected response consequently satisfies

\[
\left|\left.
\partial_m^p\partial_\beta^q\log Z(\beta,m)\right|_{m=0}\right|
\le (\log5)\,p!q!\,(12V)^p(192V)^q.
\tag{16}
\]

All derivatives in (14)–(16) are of the same physical source functional.
Mass derivatives are the original full scalar insertions, and coupling
derivatives are the original full plaquette energy insertions. Their
normalizations and all coincident coefficients are fixed by (2).

## 4. Relation to earlier results and exact remaining scope

The local-mass zero-free neighborhood without gauge variations was already
proved in the pinned November local-mass source theorem. The present
contribution adds simultaneous complex gauge variations and arbitrary
bounded full-history spectators using pointwise coefficient positivity.
It does not attribute the earlier local-mass theorem to this work.

The complete local scalar source polynomial is retained, but it is one
part of the full physical fermionic source hierarchy. Generic ordinary
gluino, curvature and supercurrent insertions need additional estimates.
For a fixed physical scalar source, `delta_y=a j(ay)`, the old divergent
support cost in equation (22) of the local-mass theorem remains. The
shrinking uniform-source radii in (10) are stated explicitly; they do
not establish a physical renormalization trajectory or continuum
composite bound. No Ward numerator sign, critical mass, current
normalization, or new milestone credit follows from (13).

The pointwise mass theorem and these estimates must receive distinct
internal analytic review before publication. The exact finite checks
verify source algebra and the explicit rational budget; the analytic
neighborhood and bounds are proved above.
