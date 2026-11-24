# Whole compact Wilson fiber: non-Abelian coercivity and normalized moments

**24 November 2026. Partial C07/C12 input; no completion claim.**

Use the Wilson–Majorana model of
[`stage30_20261124/wilson/scope_and_packets.md`](../../stage30_20261124/wilson/scope_and_packets.md)
and fix every coarse edge product to the identity. All fine links are
still integrated over the full compact group. The root-identity forest
is an exact gauge-coordinate change with unit Haar orbit volume.
It leaves 240 free SU(2) links per coarse cell, the 80 forest links and
four last links being identity. Put

\[
 V=81V_c,\qquad d=720V_c,
 \qquad
 S_W(U)=4\sum_p\left(1-\frac12\operatorname{Tr}_{\rm fund}U_p\right).
 \tag{1}
\]

The physical gauge factor is `exp(-S_W/g^2)`; thus the usual Wilson
parameter is `beta=4/g^2`. Each unoriented coordinate plane is counted
once. This fixes the normalization before any estimate.

## 1. An exact group identity, rather than a tangent-space identity

For a free edge, follow the increasing-coordinate forest path from its
root to its initial vertex, traverse that edge, reverse the forest
path from its final vertex to its root, and, if the two roots differ,
return along the inverse coarse edge. The resulting closed word has
holonomy equal to the free edge variable in forest gauge.

Reduce that word by the following deterministic operations:

1. Cancel an adjacent step and its inverse whenever one exists.
2. Otherwise interchange the leftmost adjacent pair whose absolute
   coordinate directions are in decreasing order.
3. Repeat until the word is empty.

A cancellation leaves the group word unchanged. An interchange
changes it by a conjugate of one elementary plaquette or its inverse.
This is an identity in the noncommutative free group on oriented
covering-lattice links. In particular it holds for arbitrary, rough
SU(2) link values.

The exhaustive certificate
[`verify_nonabelian_fillings.py`](verify_nonabelian_fillings.py)
performs these operations on all 240 representative free edges. For
every operation it checks the noncommutative word identity, and it
checks that the ordered product of all plaquette factors recovers the
original word. It finds

\[
 \max_e\#\{\text{actual plaquette factors for }e\}=18,
 \qquad
 \max_p\#\{\text{actual factors at }p\}=36.
 \tag{2}
\]

The column count includes all translated representatives by reducing
the plaquette position modulo three. There are 972 factors in total
over the 240 rows. These counts concern actual group interchanges;
no cancellation of coefficients in an Abelian two-chain is used to
reduce the count. Periodization preserves the bound when factors are
counted with multiplicity.

For unitary matrices, telescoping a product gives

\[
 \|1-U_1\cdots U_n\|\le\sum_{j=1}^n\|1-U_j\|.
 \tag{3}
\]

Conjugation and inversion preserve this norm. Cauchy–Schwarz for each
row of the exact factorization, followed by (2), proves the global
compact inequality

\[
 \boxed{
 \sum_{e\ {\rm free}}\|1-U_e\|_{\rm fund}^2
 \le18\cdot36\sum_p\|1-U_p\|_{\rm fund}^2
 =648\sum_p\|1-U_p\|_{\rm fund}^2.}
 \tag{4}
\]

No small-field hypothesis is present in (4). Differentiating the
exact words at identity also recovers the constrained quadratic
inequality with the same constant 648.

## 2. Exact action lower bound on every compact configuration

Choose a principal Pauli logarithm `u_e` of each free link, of length
`0 <= |u_e| <= 2 pi`. The antipodal point has Haar measure zero;
its arbitrary logarithm direction has no effect on the estimates.
The exact SU(2) identities and the elementary chord bound are

\[
 \|1-U_e\|_{\rm fund}=2\sin(|u_e|/4)
 \ge |u_e|/\pi,
 \qquad
 1-\tfrac12\operatorname{Tr}_{\rm fund}U_p
 =\tfrac12\|1-U_p\|_{\rm fund}^2.
 \tag{5}
\]

Combining (1), (4), and (5) yields

\[
 \boxed{
 S_W(U)\ge\frac1{324}\sum_{e\ {\rm free}}
       \|1-U_e\|_{\rm fund}^2
 \ge\frac1{324\pi^2}\sum_{e\ {\rm free}}|u_e|^2.}
 \tag{6}
\]

The first coefficient is `2/648=1/324`. The full compact domain is
included. In particular this is stronger in domain than a Hessian
bound valid only near the identity.

Conversely, `||1-exp(u)|| <= |u|/2` and the four links of a plaquette
give

\[
 S_W(U)\le12\sum_{e\ {\rm free}}|u_e|^2.
 \tag{7}
\]

Indeed each fine link belongs to six plaquettes, with multiplicity,
and the forest and fixed last-link logarithms vanish on this fiber.
Equation (7) is also global, though only its small-cube application
is used below.

## 3. The full positive lifted normalization, with explicit constants

The actual gapped fine weight is

\[
 \mathcal W_f(U,m)=\frac{\operatorname{Pf}(CL)}{\operatorname{Pf}C}>0,
 \qquad L=D_W(m)+Q^\dagger Q,
 \qquad |m|\le1/2592.
 \tag{8}
\]

The established all-configuration fine theorem gives

\[
 2592^{-6V}\le\mathcal W_f(U,m)\le10^{6V}.
 \tag{9}
\]

All determinants and zero-mode saturation information remain in the
exact density; (8) is the lifted factor, not the physical coarse
Pfaffian. The conditional normalization considered here is

\[
 Z_{\rm lift}(g,m)=\int_{\pi U=1}
       e^{-S_W(U)/g^2}\mathcal W_f(U,m)\,dH.
 \tag{10}
\]

The block prefactor `3^(-6 V_c)` is independent of the fine field and
cancels from every normalized expectation. It can be restored outside
(10). The normalized SU(2) Haar measure in the principal chart is

\[
 dH(u)=\frac1{16\pi^2}
       \left(\frac{\sin(|u|/2)}{|u|/2}\right)^2d^3u.
 \tag{11}
\]

It is bounded above by `1/(16 pi^2)`. On a cube with each Pauli
coordinate between `-g` and `g`, for `0 < g <= 1`, it is bounded below
by `1/(4 pi^4)`. This follows from `sin t/t >= 2/pi` on
`0 <= t <= pi/2`, since `sqrt(3)/2 < pi/2`.

Define the two explicit constants already used in the partition
comparison format by

\[
 b=e^{-12}\left(\frac2{\pi^4}\right)^{1/3},\qquad
 B=\left(\frac{729\pi^{5/2}}2\right)^{1/3}.
 \tag{12}
\]

The small cube and (7) give the lower bound. Equation (6), the Haar
upper bound, and integration of the complete Gaussian over all real
coordinates give the upper bound. Thus

\[
 \boxed{
 2592^{-6V}(bg)^d
 \le Z_{\rm lift}(g,m)
 \le10^{6V}(Bg)^d,
 \qquad 0<g\le1.}
 \tag{13}
\]

For example the upper single-link Gaussian integral is exactly

\[
 \frac1{16\pi^2}
 \int_{\mathbb R^3}e^{-|u|^2/(324\pi^2g^2)}d^3u
 =\frac{729\pi^{5/2}}2g^3.
 \tag{14}
\]

There is no change of the actual integration law in (13); the
Gaussian integrals are bounds on that law.

## 4. Uniform mean energy, and the surviving volume loss in tails

For `0 < g <= 1/sqrt(2)`, positivity gives the exact identity

\[
 \mathbb E_{\rm lift,g,m}
       \exp\left[\frac{S_W}{2g^2}\right]
 =\frac{Z_{\rm lift}(\sqrt2g,m)}{Z_{\rm lift}(g,m)}.
 \tag{15}
\]

Since `6V/d=27/40`, equations (12)–(13) imply

\[
 \begin{aligned}
 \log\frac{Z_{\rm lift}(\sqrt2g,m)}{Z_{\rm lift}(g,m)}
 &\le d\left[
 \frac{27}{40}\log25920+12+\log9
       -\frac16\log2+\frac{13}{6}\log\pi\right],\\
 \frac1d\mathbb E_{\rm lift,g,m}\sum_e|u_e|^2
 &\le648\pi^2g^2\left[
 \frac{27}{40}\log25920+12+\log9
       -\frac16\log2+\frac{13}{6}\log\pi\right].
 \end{aligned}
 \tag{16}
\]

The second line uses Jensen's inequality and (6). All constants are
independent of the lattice periods and the mass in the common
interval. The law is invariant under coarse translations, including
the antiperiodic temporal spin structure by its unitary continuation.
For any fixed free-link type, the same bound times `d/V_c=720`
therefore bounds its mean square. This gives a genuine pointwise
`g^2` fluctuation estimate on the whole compact lifted vacuum fiber.

It does **not** give a useful local exceptional-set estimate. If a
specified set `I` contains `k` links and all satisfy `|u_e| >= r`,
the direct bound from (6) and (15) is only

\[
 \begin{aligned}
 \mathbb P_{\rm lift,g,m}
      \{|u_e|\ge r\text{ for all }e\in I\}
 \le\min\Bigg\{1,\exp\Bigg(&
 d\left[\frac{27}{40}\log25920+12+\log9
       -\frac16\log2+\frac{13}{6}\log\pi\right]\\
 &-\frac{k r^2}{648\pi^2g^2}\Bigg)\Bigg\}.
 \end{aligned}
 \tag{17}
\]

The first term in the exponent depends on the *whole volume*, even
when `I` is local. It cannot be replaced by a term proportional to
`|I|` using the argument above. Consequently (17) does not provide
the rooted bad-cluster sum required by C12 or the separated response
covariance required by C07. Removing that volume loss is the next
analytic task, not an inference made from global coercivity.
