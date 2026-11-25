# Full compact local fermion comparison with no volume loss

**24 November 2026. Deterministic and conditional C12 input.**

Fix any coarse gauge field of the actual scale-three block. Use its
root-identity forest coordinates. The 80 tree links in a cell are
identity, and each solved third link on a coarse edge is the fixed
coarse link. The other 240 links are free. The actual average `Q`
is therefore constant when only these free links vary.

Let `U` and `U'` have the same coarse field and agree outside a set
of `k` free links. Keep the common mass interval `|m|<=1/2592` and
the full fine matrices

\[
 L=D_W(U,m)+Q^\dagger Q,
 \qquad L'=D_W(U',m)+Q^\dagger Q.
 \tag{1}
\]

The all-field fine theorem and the elementary Wilson hopping bound
give, on every compact field,

\[
 \|L\|,\|L'\|\le10,
 \qquad \|L^{-1}\|,\|L'^{-1}\|\le2592.
 \tag{2}
\]

Both oriented fine Pfaffians are positive. No inverse or sign of the
physical coarse matrix is assumed.

## 1. Finite-rank changes of the actual complete Wilson matrix

The difference of two adjoint SU(2) transport matrices has rank at
most two: after multiplication by one inverse it is a proper
three-dimensional rotation minus the identity, with its fixed axis.
Each directed Wilson hop also contains a rank-two spin factor.
Consequently changing one link changes that directed block by rank
at most four, and changes the forward/backward pair by rank at most
eight. Summing the `k` changes proves

\[
 \operatorname{rank}(L'-L)\le8k.
 \tag{3}
\]

This is a rank estimate of the difference of two *complete*
physical matrices. All original spin and color variables remain
in both matrices.

## 2. Fine Pfaffian ratio under a local gauge change

The matrix `L'L^(-1)` differs from identity by rank at most `8k`.
All of its eigenvalues, and those of its inverse, have modulus at
most `25920` by (2). At most `8k` eigenvalues, counted algebraically,
differ from one. Therefore

\[
 25920^{-8k}\le\left|\det(L'L^{-1})\right|
                        \le25920^{8k}.
 \tag{4}
\]

Taking the positive oriented Pfaffian square root gives the exact
local comparison

\[
 \boxed{
 25920^{-4k}\le
 \frac{\operatorname{Pf}(CL')/\operatorname{Pf}C}
      {\operatorname{Pf}(CL)/\operatorname{Pf}C}
 \le25920^{4k}.}
 \tag{5}
\]

The constants are independent of the exterior field, volume,
coarse background and coupling. The same statement holds when the
changed-link set is disconnected; connectedness is only needed
later for a polymer organization.

For example, fix all exterior links and integrate precisely these
`k` free links. Compare the lifted conditional probability, whose
density includes the fine Pfaffian, with the pure Wilson conditional
probability on exactly the same links and with exactly the same
exterior. Taking any one interior field as reference in (5) gives,
for every measurable event in those links,

\[
 \boxed{
 \mathbb P_{\rm lift}(\text{event}\mid\text{exterior})
 \le25920^{8k}
       \mathbb P_W(\text{event}\mid\text{same exterior}).}
 \tag{6}
\]

The second factor of `25920^(4k)` pays the actual conditional
denominator. This comparison loses only the number of changed
links, not the full lattice volume. It does not assert that the
pure Wilson conditional event is rare for every exterior.

## 3. Every retained coarse fermion degree

The actual coarse matrix is

\[
 D'=3-3QL^{-1}Q^\dagger.
 \tag{7}
\]

In this section a second prime on an argument is avoided by writing
`D'(U')` and `D'(U)` explicitly. The resolvent identity and (3)
give

\[
 \operatorname{rank}\bigl(D'(U')-D'(U)\bigr)\le8k.
 \tag{8}
\]

The complete common-interval bound in
[`coarse_source_bound.md`](coarse_source_bound.md) is `||D'(U)||<=6`.
Hence

\[
 \left\|D'(U')-D'(U)\right\|_1\le(8k)(12)=96k,
 \tag{9}
\]

where the subscript one is the matrix trace norm. Multiplication by
the unitary charge matrix preserves it.

The ratio of the two retained Gaussian Grassmann densities is
defined by the exact finite polynomial

\[
 \exp\!\left[-\tfrac12\chi^TC
                    \bigl(D'(U')-D'(U)\bigr)\chi\right].
 \tag{10}
\]

Its constant coefficient is one, so taking this ratio uses no
physical Pfaffian division. The exterior two-form inequality at
the C10 radius `h=2` gives

\[
 \boxed{
 \left\|\exp\!\left[-\tfrac12\chi^TC
              \bigl(D'(U')-D'(U)\bigr)\chi\right]\right\|_{2}
 \le\exp(192k).}
 \tag{11}
\]

Every retained coarse spinor and every even Grassmann degree is
included in (10)--(11). Combining (5) and (11), the complete local
change of the fine-integrated fermion density has exterior norm
bounded by

\[
 \exp\!\left[(4\log25920+192)k\right].
 \tag{12}
\]

The actual Wilson factor multiplies (12) by
`exp[-(S_W(U')-S_W(U))/g^2]`; its sign and energy difference must be
kept in the contour argument.

## 4. Finite original source tags can also be retained

Let the original source row with tag `eta_j` be `F_j(U)` and its
C10 tag radius be `rho_j`. It may depend on the gauge field. Assume
the displayed finite bound

\[
 A_F=\sum_j\rho_j\sup_U\|F_j(U)\|_2<\infty.
 \tag{13}
\]

The complete bordered fine Gaussian has source mean row bounded
by `72 sqrt(3) ||F_j||_2` and source covariance entry bounded by
`2592 ||F_i||_2 ||F_j||_2`, as proved in
[`coarse_source_bound.md`](coarse_source_bound.md). Between two
fields, the corresponding differences are bounded by twice these
values, even when the original rows themselves change with `U`.

For the full relative exponent in the variables `chi` and all
`eta_j`, its coarse-coarse two-form has norm at most `192k` by
(9). Its mixed term has norm at most `288 sqrt(3) A_F` at coarse
radius two. Summing the original-source two-form over `i<j` gives
at most `2592 A_F^2`. Exterior submultiplicativity and the finite
exponential therefore yield

\[
 \boxed{
 \|\text{complete relative source Gaussian}\|_{2,\rho}
 \le\exp\!\left(192k+288\sqrt3 A_F+2592A_F^2\right).}
 \tag{14}
\]

This is a bound, not an equality identifying the two source rows.
Both original row families and every induced contact stay in the
relative exponent. For fixed physical source tags the explicit
row budget in (13) is the condition that must be checked; it is
not automatically true for a growing family of unrenormalized fine
composite insertions.

## 5. Remaining contour obligation

Equations (5), (11) and (14) remove a spurious volume loss from
local fermion comparisons. The fine determinant and source factor
can be paid by explicit costs per changed region and fixed source
budget. This is useful input to C12.

It does not prove a positive bosonic energy difference relative to
the actual exterior field, nor the needed connected relative
partition estimate. Furthermore a finite-rank Schur difference is
not, by itself, a function of only the changed links: the inverse
retains dependence on the exterior. The local representations in
[`connected_localization.md`](../gauge/connected_localization.md)
are needed to assign that dependence to actual connected supports.
Neither this note nor that deterministic representation performs
the remaining full compact gauge integration.
