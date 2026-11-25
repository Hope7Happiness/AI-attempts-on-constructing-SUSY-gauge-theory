# Complete inverse and logarithm with connected background support

**24 November 2026. Wilson–Majorana curved reference input; no C11 closure
is inferred from this lemma alone.**

The result below proves locality in the background variables. It does not
infer that locality from decay in the two matrix endpoints. Every long word
is retained in an exact convergent remainder expansion. The finite truncation
is an intermediate identity, not a change of the physical operator or field
space.

## 1. Precise hypotheses and the two different norms

Use the current four-dimensional lattice, or any finite periodic quotient
compatible with its actual cell partition. The number of complete internal
coordinates at a site is at most twelve. They may be the twelve Majorana
coordinates, or the complete nonforest link coordinates anchored there.
The actual field space is used throughout.

Fix a real compact background in the stated reference domain. Each oriented
link has its three Pauli coordinates, and the common complex component
radius is `rho`. Suppose the complete matrix `A(u)` is analytic there and
satisfies, throughout that complex polydisc,

\[
 \operatorname{Re}A(u)\ge c\mathbf1,\qquad c>0.                 \tag{1}
\]

Here the real part is the Hermitian part of the actual complex matrix.
The constants below are uniform over all allowed real centers, volumes
and step labels.

Assume a specified complete decomposition into analytic matrix atoms.
An atom joining `x` and `y` has a connected background support containing
both endpoints, and an integer length `w`. Its support has at most `w+1`
sites and lies at lattice distance at most `w` from either endpoint. The
length controls **the entire background word**, including portions far
from the two endpoints. All matrix and gauge coordinates remain present.
Let the absolute Taylor coefficient norm of each atom at radius `rho` be
formed with the operator norm of its full internal block. Require the
explicit row and column estimate

\[
 \max\left\{
 \sup_x\sum_{y,\omega} e^{\beta w(\omega)}
                       \|A_\omega(x,y)\|_\rho,
 \sup_y\sum_{x,\omega} e^{\beta w(\omega)}
                       \|A_\omega(x,y)\|_\rho\right\}\le H,
 \qquad \beta>0.                                               \tag{2}
\]

An on-site constant may have length zero. A finite-support analytic kernel
may be one atom, provided its declared length bounds its whole support as
above. Formula (2), rather than endpoint decay alone, is the needed input.
It implies `||A|| <= H`; in particular `H >= c`.

For a decomposition into connected supports, its weighted row/column norm
at smaller radius `s` is the larger of the two sums in (2), with the weight
replaced by `exp(a |support|)`. Its rooted norm is

\[
 \sup_z\sum_{x,y,\omega:\ z\in\operatorname{support}\omega}
       e^{a|\operatorname{support}\omega|}
                        \|A_\omega(x,y)\|_s.                  \tag{3}
\]

These are norms of the displayed decomposition, not an assertion that
individual Taylor monomials must themselves have connected support. The
coefficient assigned to a connected support depends only on its links.
The canonical scalar-entry norm costs at most an additional factor 144
per complete matrix block; no spinor or color component is discarded.

If two such kernels are multiplied, their supports meet at the summed
matrix endpoint. Their union is connected. Submultiplicativity of the
coefficient norm and the union bound for a fixed root give

\[
 \begin{aligned}
 \operatorname{row}(BC)&\le\operatorname{row}(B)
                                      \operatorname{row}(C),\\
 \operatorname{root}(BC)&\le
 \operatorname{root}(B)\operatorname{row}(C)
       +\operatorname{row}(B)\operatorname{root}(C).
 \end{aligned}                                                  \tag{4}
\]

The notation `row` in (4) includes both row and column bounds. The second
inequality follows by placing the root in the first or second support;
it is valid without translation invariance of the background.

## 2. Constants selected before the coupling and volume

The following order is essential. First set

\[
 \lambda=\frac{2H^2}{c},\qquad
 q=\sqrt{1-\frac{c^2}{4H^2}},\qquad 0<q<1,                     \tag{5}
\]

and, for a positive integer `ell`, set

\[
 B_{\ell}=
 \frac{\sqrt{12}(2\ell+1)^2}{\lambda}
                   \frac{1+q}{(1-q)^3},\qquad
 t_{\ell}=eH e^{-\beta\ell/2}.                                 \tag{6}
\]

Choose `ell` large enough that

\[
 H e^{-\beta\ell}\le\frac c2,
 \qquad t_{\ell}B_{\ell}\le\frac1{32}.                         \tag{7}
\]

Any required fixed local atoms may additionally be included by imposing
`ell` at least their declared length. This is a finite explicit choice:
`B_ell` grows quadratically in `ell`, while the exponential in (7) decreases.
No dependence on a future power cutoff occurs in (6) or (7).

With that `ell` fixed, choose a positive integer `N` such that

\[
 \sqrt{12}(2N\ell+1)^2q^N\le\frac1{32}.                       \tag{8}
\]

Define the fixed box and coordinate counts

\[
 V_N=(4N\ell+3)^4,\qquad D_N=12V_N,                           \tag{9}
\]

and use

\[
 s\le\frac{\rho}{4D_N},\qquad
 0<a\le\min\left\{1,\frac\beta4,
                         \frac{\log(4/3)}{V_N}\right\}.       \tag{10}
\]

There are four positive link directions and three coordinates per link;
(9) bounds all coordinates needed by any row or column of a power through
`N`. Periodic identifications only reduce their number. All constants and
the positive radius in (10) are chosen before the coupling, total volume
and step number.

## 3. A fixed finite-range polynomial and its complete support

Retain all atoms of length at most `ell` in `A_ell`, and denote the sum of
all other atoms by `R_ell`. Equation (2) gives

\[
 \|R_{\ell}\|\le H e^{-\beta\ell},\quad
 \operatorname{Re}A_{\ell}\ge\frac c2,\quad
 \|A_{\ell}\|\le H.                                          \tag{11}
\]

All inequalities hold in the original complex polydisc. Define the exact
finite-range matrix and polynomial

\[
 S=\mathbf1-A_{\ell}/\lambda,\qquad
 T=\lambda^{-1}\sum_{n=0}^{N-1}S^n.                           \tag{12}
\]

Accretivity and the full operator-norm bound give

\[
 \begin{aligned}
 \|S v\|^2
 &\le\left(1-\frac c\lambda+
                      \frac{H^2}{\lambda^2}\right)\|v\|^2
   =q^2\|v\|^2,\\
 \|S^n\|&\le q^n.                                            \tag{13}
 \end{aligned}
\]

An entry of `S^n` can depend only on paths of at most `n` retained atoms.
Every such connected union lies in the coordinate box of radius `n ell`
around its initial endpoint. Its matrix range is at most `n ell`. Thus
`S^n(x,y)` is one complete analytic coefficient depending on a finite box.
It is not expanded into individual path products before the cancellation
in (13) is used. For `n <= N` all these coefficients are assigned fixed
boxes with cardinality at most `V_N`.

The endpoint range contains at most `(2n ell+1)^4` sites. For a complete
block row, the sum of squared block operator norms is at most twelve times
`||S^n||^2`, by the Hilbert--Schmidt norm of that row. Cauchy--Schwarz yields

\[
 \max\{\text{unweighted row sum of }S^n,
             \text{unweighted column sum of }S^n\}
       \le\sqrt{12}(2n\ell+1)^2q^n.                           \tag{14}
\]

For columns, the union of all relevant dependence boxes is contained in
the radius `2N ell+1` box about the final endpoint. It is this larger box
that is counted in (9). Cauchy's coefficient integral in those at most
`D_N` variables multiplies the uniform row or column bound by at most

\[
 (1-s/\rho)^{-D_N}
 \le(1-1/(4D_N))^{-D_N}<2.                                    \tag{15}
\]

The inequality is valid for row sums as well as individual entries: sum
the absolute entry bounds inside the common Cauchy integral. No separate
entry supremum or volume factor is inserted. The support weight in (10)
then multiplies the bound by at most `4/3`.

Summing (14) before choosing `N` was possible because

\[
 \sum_{n=0}^{\infty}(n+1)^2q^n=\frac{1+q}{(1-q)^3}.
\]

Consequently the resulting connected coefficient decompositions obey

\[
 \operatorname{row}(T)\le\frac83 B_{\ell},\qquad
 \operatorname{row}(S^N)\le\frac1{12}.                         \tag{16}
\]

Their rooted bounds are at most `V_N` times their respective row bounds.
Indeed a root in a fixed box about `x` permits at most `V_N` possible
initial endpoints. This is a finite local cost, not a factor of the
lattice volume.

## 4. The complete long-word remainder and the inverse

The remainder atoms retain their actual connected word supports. Their
weighted coefficient row and column sums at (10) are bounded by

\[
 \operatorname{row}(R_{\ell})
 \le eH e^{-\beta\ell/2}=t_{\ell}.                            \tag{17}
\]

This follows from `a <= beta/4`, `a <= 1` and (2), including the additional
one in the support bound `w+1`. No Cauchy conversion is needed for these
atoms: their full coefficient majorant was already assumed at `rho`.

A useful explicit rooted bound is

\[
 \begin{split}
 J_{\ell}={}&16eH e^{-\beta\ell/4}
  \frac{1+11e^{-\beta/4}+11e^{-\beta/2}+e^{-3\beta/4}}
       {(1-e^{-\beta/4})^5},\\
 \operatorname{root}(R_{\ell})&\le J_{\ell}.                  \tag{18}
 \end{split}
\]

For a word of length `w` containing a specified root, its initial endpoint
has at most `(2w+1)^4` positions. The contribution at that length is bounded
by `eH(2w+1)^4 exp(-beta w/2)`. Use
`(2w+1)^4 <= 16(w+1)^4`, extract `exp(-beta ell/4)`, and sum
`sum_{w>=0}(w+1)^4 z^w=(1+11z+11z^2+z^3)/(1-z)^5`.
This argument remains valid for nonconstant backgrounds.

The exact multiplication identity is

\[
 AT=\mathbf1-S^N+R_{\ell}T=\mathbf1+E,
 \qquad E=-S^N+R_{\ell}T.                                    \tag{19}
\]

The fixed-support coefficients in `S^N` and `T`, and the actual long-word
coefficients in `R_ell`, give

\[
 \operatorname{row}(E)\le\frac1{12}+
                t_{\ell}\frac83B_{\ell}\le\frac16.            \tag{20}
\]

Each product support is connected at its summed endpoint. Equations
(4), (16)--(18) also give the explicit finite rooted bound

\[
 \operatorname{root}(E)\le
       \frac{V_N}{12}+
           (J_{\ell}+t_{\ell}V_N)\frac83B_{\ell}.              \tag{21}
\]

The complete inverse is therefore the exact, absolutely convergent series

\[
 \boxed{A^{-1}=T\sum_{n=0}^{\infty}(-E)^n.}                   \tag{22}
\]

For clarity, put the right side of (21) directly into the estimates to get

\[
 \begin{aligned}
 \operatorname{row}(A^{-1})
 &\le\frac65\frac83 B_{\ell},\\
 \operatorname{root}(A^{-1})
 &\le\frac65V_N\frac83B_{\ell}
  +\frac{36}{25}\frac83B_{\ell}
     \left[\frac{V_N}{12}
          +(J_{\ell}+t_{\ell}V_N)\frac83B_{\ell}\right].       \tag{23}
 \end{aligned}
\]

Indeed `root(E^n) <= n root(E) row(E)^(n-1)`. A root anywhere inside an
arbitrary Neumann word costs that factor `n`; the convergent sum in (23)
accounts for every placement. Thus (22) is a connected **background-support**
representation, with a positive support exponent and a common analytic
radius. Endpoint decay alone was never used to assert this conclusion.

## 5. The scalar logarithm, including its absolute constant

The full scalar logarithm is fixed by the principal matrix logarithm on the
accretive domain (1). In particular its value, not merely its derivative,
is specified. The finite-range part has the convergent exact identity

\[
 \begin{split}
 \operatorname{Tr}\Log A_{\ell}
 ={}&\operatorname{Tr}\mathbf1\,\log\lambda
   -\sum_{r=1}^{N}\sum_{n=0}^{\infty}
       \frac{\operatorname{Tr}[S^r(S^N)^n]}{nN+r}.              \tag{24}
 \end{split}
\]

The indices `nN+r` with `1 <= r <= N` enumerate all positive powers once.
This is the original power series grouped into fixed-size bundles. Only
`S^r`, with `r <= N`, and the fixed small kernel `S^N` appear as support
atoms. No coefficient is assigned a ball whose radius grows with `n`.
Instead its support is the connected union of the displayed chain of fixed
boxes. The trace closes that chain.

The trace of one complete block costs at most twelve. Applying (4) to
(24), retaining its constant on the corresponding singleton supports, gives
the explicit rooted bound

\[
 \begin{split}
 \|\operatorname{Tr}\Log A_{\ell}\|_{\rm root}
 \le{}&12e^a|\log\lambda|
 &+12V_N\frac83\lambda B_{\ell}
                          \left(\frac{12}{11}\right)^2.
 \end{split}                                                   \tag{25}
\]

For the second term, bound the finite sum of the row norms of `S^r` by
`(8/3) lambda B_ell`, use `row(S^N) <= 1/12`, and sum
`sum_{n>=0}(n+1)(1/12)^n=(12/11)^2`. Dropping `1/(nN+r) <= 1`
only enlarges this bound.

To include the entire long-word part, first use

\[
 A_{\ell}^{-1}=T\sum_{n=0}^{\infty}(S^N)^n.                  \tag{26}
\]

It has row bound `(12/11)(8/3)B_ell` and rooted bound
`(144/121)V_N(8/3)B_ell`. Thus the complete kernel
`F=A_ell^{-1}R_ell` satisfies

\[
 \begin{aligned}
 \operatorname{row}(F)&\le\frac1{11},\\
 \operatorname{root}(F)&\le
  \frac{144}{121}V_N\frac83B_{\ell}t_{\ell}
      +\frac{12}{11}\frac83B_{\ell}J_{\ell}.                   \tag{27}
 \end{aligned}
\]

The remaining scalar identity is

\[
 \boxed{\operatorname{Tr}\Log A
  =\operatorname{Tr}\Log A_{\ell}
       +\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}n
                                   \operatorname{Tr}F^n.}     \tag{28}
\]

Its added rooted norm is at most

\[
 \frac{132}{10}
 \left[\frac{144}{121}V_N\frac83B_{\ell}t_{\ell}
       +\frac{12}{11}\frac83B_{\ell}J_{\ell}\right].           \tag{29}
\]

Here the factor `n` from the rooted product cancels the `1/n`; the remaining
geometric sum is at most `11/10`. Each term again has a connected support.

There is no unrecorded integer branch in (28). Along
`A_ell+t R_ell`, `0 <= t <= 1`, accretivity persists: it is a convex
combination of the two accretive endpoint matrices. Also `||tF|| < 1`.
Differentiate both sides of (28) along this path and use cyclicity of the
finite trace; their derivatives and initial values agree. This proves the
identity for the specified principal logarithm.

## 6. Full Majorana Pfaffian and source kernels

For the fermionic application take `A=L_j` with its full spinor-color
matrix and fixed charge-conjugation matrix `C`. The full skew identity
`(CA)^T=-CA` holds throughout the holomorphic domain. The reference
orientation is fixed at `A=1`. The accretive interpolation
`(1-t)1+tA` is nonsingular and remains charge compatible, so

\[
 \boxed{\frac{\operatorname{Pf}(CA)}{\operatorname{Pf}C}
     =\exp\left[\frac12\operatorname{Tr}\Log A\right].}        \tag{30}
\]

Both sides square to `det A` and agree at `t=0`; continuity without a zero
fixes the sign along the entire interpolation. Formula (30) retains the
complete scalar constant and supplies a globally specified branch on the
accretive reference domain. It is not a claim that the ungapped physical
Pfaffian has no zero.

Multiplication of (22) by the actual finite-support averaging kernels or
by declared marked source rows uses (4). It therefore transports the entire
conditional Gaussian mean and covariance, including all coincident source
contacts and every Majorana coefficient. Those exact formulas are unchanged.
A general physical source row must still have its declared coefficient
norm; the lemma does not replace it by a bounded time-local row.

To reserve a derivative margin, apply the theorem at radius `2s` with
`2s <= rho/(4D_N)`. Any nonconstant Taylor part at a smaller radius `r <= s`
is then bounded by `r/(2s)` times its coefficient norm at `2s`. This gives
actual small fluctuation differences of the reference logarithm and source
kernels while retaining their full central values exactly.

## 7. Verified application to the curved Majorana reference

Use `gauge/curved_fermion_reference.md` and its complete cover-to-quotient
lemma. Write its constants as in that proof:

\[
 M_f=4374\pi^2,\qquad \sigma=(2^{21}\pi^2)^{-1},
\]

with its specified positive `rho`. For every compact center in its intrinsic
curvature domain the real gap is `1/(4M_f)`, and the complex perturbation
has norm at most `1/(8M_f)`. Hence throughout that common polydisc

\[
 c=\frac1{8M_f}.                                               \tag{31}
\]

For the complete Dirac part retain each of the 24 coordinate-order paths
and its actual multiplicity as an atom. Its length is the full integer
displacement length, including winding. Its full coefficient majorant is
`4 exp(-sigma |r|_1) exp(3rho |r|_1)` after summing the path average.
For `Q_3^dagger Q_3`, the complete block row and column coefficient sum is
one at zero perturbation, and each root-path word has length at most sixteen.
Use the holomorphic inverse-word convention of that proof. Then (2) holds
with the explicit values

\[
 \boxed{\beta=\frac\sigma4,\qquad
 H=4\left(\frac{1+e^{-\sigma/2}}{1-e^{-\sigma/2}}\right)^4
                   +e^{48\rho+4\sigma}.}                     \tag{32}
\]

Indeed `3rho <= sigma/4`, leaving at least `sigma/2` in the Dirac exponent
after adding the weight `beta`; the second term bounds all forest words.
Choose `ell >= 16` in (7), and then make the remaining selections in
(8)--(10). Every hypothesis is now verified with the complete source and
spin structure, all winding paths and all finite compatible volumes.
No claim that the interacting blocked quadratic coefficient equals this
reference is required or made.

## 8. Gauge-Hessian interface and scope

The same lemma applies to a full curved gauge Hessian **after its own
uniform complex accretivity has been proved** on the actual nonforest
coordinates. For the loop reference in `compact/loop_reference_realization.md`,
the atom length must be the complete closed-word length, not just the
separation of the two differentiated edges. Its second derivative has
coefficient majorant at most `(9/4) w^2 exp(3rho w/2)` times the normalized
word coefficient. The rooted word and length-moment bounds in that proof
therefore supply (2) at any smaller radius and exponent satisfying
`3rho/2+beta < sigma/2`, after their finite orientation counts. More explicitly,
put `delta = (sigma-3rho-2beta)/2 > 0`, with the loop reference's own
strip constant `sigma` and coefficient bound `M_K`. A sufficient contribution
from that complete action Hessian is

\[
 \begin{split}
 H_{\rm loops}={}&82944M_K\delta^{-3}
       e^{12\rho+8\beta+\delta}
       \left(\frac{1+e^{-\delta}}{1-e^{-\delta}}\right)^4\\
 &+3456\left(e^{6\rho+4\beta}+e^{12\rho+8\beta}\right).
 \end{split}                                                   \tag{33}
\]

For the first line, the rooted four-word count gives `12M_K` times the
length; the two derivatives add `(9/4)` times its square. With
`w=2|z|_1+8`, use
`w^3 <= 3072 delta^(-3) exp(delta(|z|_1+1))` and sum the remaining
geometric series. Thus the coefficient is `27*3072=82944`.
For the correction `3-4w(W)+w(W^2)`, the constant differentiates to zero,
and the two other words have lengths four and eight. Their contribution is
`(9/4)*24*(4*16 exp(6rho+4beta)+64 exp(12rho+8beta))`, which is precisely
the second line. These estimates concern all differentiated word entries,
not a restricted set of physical directions. The normalized
soft-kernel Hessian is an analytic finite-support atom; its entire support
and its actually proved coefficient bound must be added to (33) to define
`H`. Its own common positive complex gap remains a required separate input.

At depth zero, for the Wilson action alone, at most 24 plaquettes meet a
site and each nonconstant word has coefficient magnitude four and length
four. A sufficient atomic second-derivative row/column bound is

\[
 3456\,e^{6\rho+4\beta}.                                     \tag{34}
\]

This follows from `(9/4)*24*4*4^2=3456`. The Wilson Hessian alone has gauge
zero directions; (33) is not an accretivity claim. The actual forest chart
and normalized coarse kernel must supply the lifted positive Hessian, with
their own proved constants. No bosonic gap is silently imported from the
fermionic proof.

Equations (22)--(32) supply the missing connected background-support
inverse and scalar Pfaffian reference representation. They do not prove
smallness of the full interacting remainder, physical normalized-source
integrability on a critical negative-mass trajectory, large-field control,
or closure of the complete C11 operator theorem. Those require their
separate unchanged hypotheses.

## 9. Positive inverse square root with the same full support control

Suppose in addition that `A` is real symmetric positive definite at the
real compact center. Keep the same complete analytic matrix on its complex
domain. Its principal inverse square root has the exact resolvent formula

\[
 A^{-1/2}=\frac1\pi\int_0^\infty
                         t^{-1/2}(A+t\mathbf1)^{-1}\,dt.       \tag{35}
\]

For a positive real scalar, substitution `t=a v^2` evaluates the integral
as `a^(-1/2)` using `integral_0^infinity (1+v^2)^(-1) dv=pi/2`.
Real orthogonal diagonalization proves (35) for positive matrices. Both
sides are holomorphic on the accretive complex domain; alternatively the
same scalar formula and the finite-dimensional holomorphic functional
calculus prove the complex continuation directly.

The following constants make coefficientwise integration explicit. Take

\[
 T_0=2eH,\qquad H_+=H+T_0.                                   \tag{36}
\]

On `0 <= t <= T_0`, apply sections 2--4 with the same `c,rho,beta` and
the enlarged atomic bound `H_+`. The shift is an on-site constant atom,
so it changes neither the background support nor the accretivity lower
bound. Make one common selection of `ell,N,s,a` from those enlarged
constants for the entire interval. Write `B_+` and `J_+` for the explicit
row and rooted inverse bounds in (23), evaluated at that single choice.
They are independent of `t`.

For `t >= T_0`, use the original complete atomic expansion:

\[
 (A+t\mathbf1)^{-1}
     =t^{-1}\sum_{n=0}^\infty(-A/t)^n.                        \tag{37}
\]

At the smaller chosen radius and support exponent, its row/column bound
is `row(A) <= eH`; the extra `e` allows for the one additional support
site in `w+1`. Thus the ratio in (37) is at most one half. For the sharper
row bound including the identity singleton, a chain of `n` atom supports
has cardinality at most the sum of their lengths plus one: consecutive
supports meet at their matrix endpoint. Therefore
`row(A^n) <= exp(a) H^n`, also for `n=0`. Since `exp(a) <= 4/3`,

\[
 \operatorname{row}((A+t\mathbf1)^{-1})
 \le\frac{e^a}{t(1-H/t)}
 \le\frac{4/3}{t(1-1/(2e))}<\frac2t.
\]

An explicit rooted bound for the complete `A` is

\[
 J_A=16eH
 \frac{1+11e^{-\beta/4}+11e^{-\beta/2}+e^{-3\beta/4}}
      {(1-e^{-\beta/4})^5}.                                  \tag{38}
\]

The proof of (18) with all nonnegative lengths gives (38), including the
on-site term. Equation (4) then gives

\[
 \operatorname{root}((A+t\mathbf1)^{-1})
           \le\frac{e^a}{t}+\frac{4J_A}{t^2}.                 \tag{39}
\]

Every support in (37) is a connected chain, and every support on the compact
integration interval is built from the same fixed boxes chosen with `H_+`.
The scalar parameter integral therefore preserves each finite-support
assignment. Integrating (23) and (37)--(39) coefficientwise yields

\[
 \boxed{
 \begin{aligned}
 \operatorname{row}(A^{-1/2})
  &\le\frac{2\sqrt{T_0}B_++4/\sqrt{T_0}}\pi,\\
 \operatorname{root}(A^{-1/2})
  &\le\frac{2\sqrt{T_0}J_++2e^a/\sqrt{T_0}
                      +8J_A/(3T_0^{3/2})}\pi.
 \end{aligned}}                                               \tag{40}
\]

These bounds prove a complete connected analytic representation of the
actual positive inverse square root. They require a verified atomic input
and complex gap for the Hessian to which they are applied. In particular,
applying them at a stationary mean also requires the proved connected
background dependence of that mean and the coefficient bounds after its
substitution; endpoint decay of its inverse is insufficient.

For such a verified real Hessian, the complete linear change of real
fluctuation variables by `A^(-1/2)` has covariance equal to the identity.
Its positive determinant is exactly

\[
 \det A^{-1/2}=\exp[-\tfrac12\operatorname{Tr}\Log A],         \tag{41}
\]

with the full scalar logarithm and constant supplied by (24)--(29).
No fluctuation coordinate is removed. A product of balls in the new
variables defines its exact image as the GOOD region in the old chart;
identification with a different pre-existing cutoff is not asserted.

## 10. Re-entering the atomic hypothesis after a nonlinear mean

After substituting a connected analytic stationary mean into a Hessian,
its coefficients generally no longer depend on the original finite loop
alone. The following precise conversion is sufficient; it prevents that
loss of support from being hidden in an application of section 9.

Suppose the substituted matrix already has a complete connected-support
representation whose row and column coefficient sums, at radius `rho_0`
and support weight `exp(a_0 |Y|)`, are at most `H_0`. Each assigned support
must contain both matrix endpoints. Suppose its real center has the full
positive gap `c_0`. These are hypotheses on the actual composed matrix.

For each coefficient on `Y`, assign the integer length `w=2|Y|`. A spanning
tree of a finite connected support has `|Y|-1` edges; traversing each edge
twice verifies the declared length and distance bounds. Choose

\[
 \beta=\frac{a_0}{2},\qquad H=H_0,\qquad c=\frac{c_0}{2},
 \qquad
 \rho=\rho_0\min\left\{\frac12,\frac{c_0}{2H_0}\right\}.     \tag{42}
\]

Then `exp(beta w)=exp(a_0 |Y|)`, so (2) follows with the actual new supports.
Every nonconstant Taylor term loses at least one factor `rho/rho_0` upon
shrinking the radius. The operator perturbation is consequently at most
`H_0 rho/rho_0 <= c_0/2`, proving the complex accretivity (1).
All hypotheses of sections 2--9 are now verified with (42).

This conversion supplies an explicit uniform choice once the complete
composed Hessian's connected coefficient bound and real gap have been
proved. It does not assert that those inputs follow from a pointwise bound
on the stationary mean. The support graph and its lattice units must also
be specified consistently when fine endpoints and coarse background
variables are present.
