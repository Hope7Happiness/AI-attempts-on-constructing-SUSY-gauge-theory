# An actual stationary mean in the complete curved relative-link chart

**24 November 2026. Quantitative implicit-function lemma.**

This note uses the exact dimensionless action (6) in
[curved_gauge_hessian.md](../gauge/curved_gauge_hessian.md), including the
normalized compact gauge kernel. Its coarse background is not required
to be flat. All 244 nonforest links per cell and all three tangent
coordinates on each such link remain integration variables. The forest
orbit variables remain normalized compact Haar variables.

The final connected-support statement below has an additional explicit
inverse-localization input. Pointwise exponential inverse decay alone
is not substituted for that input.

## 1. Constants and the exact equation

Use the gauge note's constants `M_g`, `sigma`, `s_*`, `A_m`, `B_3`,
`C_4`, intrinsic curvature threshold `delta_c`, and coupling threshold.
Write

\[
\begin{split}
 \tau&=\min\{\sigma/16,(8M_gC_4)^{-1}\},\\
 B&=48M_g e^\tau
       \left(\frac{1+e^{-\tau/2}}{1-e^{-\tau/2}}\right)^4,\\
 F&=12M_K\,[S_0(e^{-\sigma})+S_1(e^{-\sigma})]+6.
\end{split}                                                     \tag{1}
\]

Here `S_0,S_1` are the explicit lattice sums in the gauge/fermion notes.
The scalar component supremum norm of a link-coordinate vector is denoted
by `||u||_infinity`. The weighted row/column matrix norm sums the absolute
scalar entries with `exp[(tau/2) dist(e,f)]`; the larger of its row and
column suprema is used.

At the exact staircase center, let `f_0` be the full first derivative of
the conditional action and let `H_0` be its full Hessian. These are
derivatives of the action, not new fields or an altered physical measure.
The preceding gauge theorem proves

\[
 H_0\ge(2M_g)^{-1}\mathbf1,\qquad
 \|H_0^{-1}\|_{\rm weighted}\le B,\qquad
 \|f_0\|_\infty\le F\delta,
                                                               \tag{2}
\]

whenever every fundamental coarse plaquette differs from the identity
by at most `delta <= delta_c`. The normalized kernel contributes exactly
zero to `f_0`. Its complete second and higher derivatives remain in (2)
and in `B_3`.

Let `delta_f` and `rho_f` be the intrinsic adjoint-curvature threshold and
the complex link radius in
[curved_fermion_reference.md](../gauge/curved_fermion_reference.md).
Choose

\[
 \begin{split}
 r_*&=\min\{s_*/8,(8BB_3)^{-1},\rho_f/32,\delta_f/128,1/16\},\\
 \delta_*&=\min\{\delta_c/4,\delta_f/8,r_*/(4BF)\}.
 \end{split}                                                    \tag{3}
\]

All are strictly positive and independent of volume, step number and the
coarse field. The actual stationary equation is the complete equation

\[
 \nabla\mathcal S_j(u_*;\bar U)=0.                             \tag{4}
\]

It includes every derivative of the compact kernel denominator. The Haar
Jacobian and the complete fermionic interaction will be kept in the
fluctuation integrand; they are not silently included in a different
classical stationary equation.

## 2. Contraction and uniqueness with explicit margins

Define the exact nonlinear force remainder by subtracting the constant
and linear terms of the complete first derivative. On the whole ball
`||u||_infinity <= r_*`, the full coefficient bound `B_3` gives

\[
 \begin{split}
 \|\nabla\mathcal S_j(u)-f_0-H_0u\|_\infty
       &\le\frac{B_3}{2}\|u\|_\infty^2,\\
 \|[\nabla\mathcal S_j(u)-f_0-H_0u]
       -[\nabla\mathcal S_j(v)-f_0-H_0v]\|_\infty
       &\le B_3 r_*\|u-v\|_\infty.
 \end{split}                                                    \tag{5}
\]

These follow by integrating the complete Hessian difference along the
line segment. No Taylor coefficient above quadratic is discarded.

Multiply (4) by the actual `H_0^{-1}` and move the nonlinear remainder
to the right. This defines a map of the coordinate ball to itself. Put
`r_delta=2BF delta`, for `0<delta<=delta_*`. It satisfies
`r_delta<=r_*/2`. On that smaller ball the image norm is at most

\[
 BF\delta+\frac{BB_3}{2}r_\delta^2
 \le\frac{r_\delta}{2}+\frac{r_\delta}{32}
 <r_\delta.                                                    \tag{6}
\]

Its Lipschitz constant there is at most `BB_3 r_delta <= 1/16`.
On the larger ball of radius `r_*` it is at most `1/8` and its image
norm is at most `r_*/4+r_*/16<r_*`. Consequently (4) has one and only
one solution in that entire larger ball, and

\[
 \boxed{\|u_*\|_\infty\le2BF\delta\le r_*/2.}                 \tag{7}
\]

At `delta=0`, the force is zero and the unique solution is exactly zero.
This exact flat-field statement does not set the analytic domain radius
to zero: when uniform coarse analyticity is needed, keep a fixed positive
domain bound `0<delta<=delta_*` for all its centers, including flat ones.
The iteration is real on real compact links, hence so is its limit.
It also gives a constructive approximation: after `n` iterations on the
smaller ball, the remaining error is bounded by `r_delta 16^{-n}` if the
initial iterate is zero and the harmless geometric prefactor is replaced
by two. For definiteness the always sufficient bound is
`2 r_delta 16^{-n}`.

## 3. The actual Hessian, curvature and fine Majorana matrix at the mean

At every point in the radius-`r_*` ball the weighted Hessian difference
from `H_0` is at most `B_3 r_* <= 1/(8B)`. Since `B>=4M_g`, its
ordinary operator norm is smaller than `1/(4M_g)`. Therefore the actual
real Hessian at the stationary mean obeys

\[
 \boxed{\mathcal S_j''(u_*;\bar U)\ge(4M_g)^{-1}\mathbf1.}     \tag{8}
\]

Neumann inversion in the weighted row/column norm gives, also on the
same smaller complex domain,

\[
 \|[\mathcal S_j''(u)]^{-1}\|_{\rm weighted}
 \le\frac{B}{1-BB_3r_*}\le\frac87 B<2B.                       \tag{9}
\]

Thus every matrix element of that inverse has absolute value at most
`2B exp[-(tau/2) dist(e,f)]`. The real covariance norm also has the
sharper bound `4M_g` from (8). Its least eigenvalue is bounded below by
the reciprocal of the explicit Hessian row bound `A_2+11000000+B_3r_*`.

The intrinsic fine curvature is controlled on the actual mean, rather
than assumed. For a real component vector with maximum absolute entry
`r`, an adjoint link perturbation has norm at most `3r`. Telescoping the
four complete unitary factors of a plaquette gives an increase at most
`12r`. The staircase's fundamental plaquette bound `delta` gives adjoint
bound `2delta`. Hence throughout the real radius-`r_*` domain,

\[
 \sup_p\|\mathbf1-\operatorname{Ad}U_p\|
 \le2\delta+12r_*
 \le\frac{\delta_f}{4}+\frac{3\delta_f}{32}
 <\frac{\delta_f}{2}.                                         \tag{10}
\]

The complete curved Majorana reference theorem therefore applies to the
mean links. Its lifted inverse has norm at most `17496 pi^2`, with the
stated common holomorphic neighborhood. This is the full fine matrix;
no mode restriction or inverse of the massless physical matrix is used.

## 4. The exact real integration domain and the full nonlinear remainder

For fixed real `bar U`, introduce the full fluctuation coordinate by

\[
 u=u_*(\bar U)+g\phi.
                                                               \tag{11}
\]

On every nonforest link take the Euclidean three-dimensional ball
`|phi_e|<=g^(-1/8)`. Assume `3g^(7/8)<=r_*/2`. The enlarged complex
component polydisc `|phi_e^a|<=2g^(-1/8)` then lies inside the radius
`r_*` chart, by (7). It also lies in the fine Majorana analytic domain
because `r_*<=rho_f/32`. If one compares exponential coordinates based
at the mean link itself, rather than additive coordinates (11), the
convergent product `exp(-iu_*) exp[i(u_*+g phi)]` has coordinate norm at
most twice the increment on this radius. That still lies in `rho_f`.

For an explicit verification of the factor two, the adjoint Lie bracket
on Pauli coordinate vectors has row norm at most `2||u||_infinity`.
The differential of the exponential is the integral of its adjoint
exponential. On `||u||_infinity<=1/16`, its norm and the needed adjoint
conjugation norm are at most `exp(1/8)<8/7`. Its difference from the
identity is less than `1/4`, so its inverse norm is at most `4/3`.
Follow the logarithm of `exp(-iu_*) exp[i(u_*+t v)]` from `t=0`.
As long as its norm is at most `r_*`, its derivative norm is at most
`(4/3)(8/7)^2 ||v||_infinity = (256/147)||v||_infinity`, which is
strictly below twice that norm. Here `||v||_infinity<=r_*/3`; the
resulting bound `2||v||_infinity<=2r_*/3` closes the continuation
inside the same chart. This proves the asserted conversion on the
entire complex increment domain used above.

The exact Haar factor is its full relative-link Jacobian at
`u_*+g phi`, together with the retained powers of `g`. Translation in
Lie-algebra coordinates has determinant one. No new gauge-fixing or
orbit determinant is inserted. The original kernel constant and the
value `exp[-S_j(u_*;bar U)/g^2]` remain outside the fluctuation integral
with their exact values.

The linear term vanishes by (4). The quadratic part is the actual
Hessian (8), not the flat `H_j`. The entire residual has the exact
integral Taylor formula

\[
 \begin{split}
 &\mathcal S_j(u_*+v)-\mathcal S_j(u_*)
                  -\frac12 v^T\mathcal S_j''(u_*)v\\
 &\quad=\frac12\int_0^1(1-t)^2
           \mathcal S_j^{(3)}(u_*+tv)[v,v,v],dt.
 \end{split}                                                    \tag{12}
\]

The coefficient row bound on the third derivative bounds the remainder
anchored at a differentiated edge by `B_3 s^3` on a fluctuation radius `s`
within the retained margin. It does not by itself place a scalar
interaction root at every site of the word support. The complete
anchored-to-root conversion, with its reserved spatial exponent and
explicit `C_sub` factor, is supplied in equation (14) of
[curved_operator_extension.md](../gauge/curved_operator_extension.md).
In particular, at `s=2g^(7/8)`, division by `g^2` gives the anchored majorant

\[
 8B_3 g^{5/8}.                                                 \tag{13}
\]

The Haar logarithm and every entry of the complete Majorana difference
are expanded about the actual mean, with their full analytic remainder.
Their constant terms and all source factors are retained. A fixed
curvature-dependent quadratic term divided by `g^2` is never estimated
as a small interaction: it has already been included in (8).

The cutoff in (11) is the definition of this GOOD partial integral for
each coarse field. It does not identify two different cutoffs chosen
around different flat centers. Compact configurations outside it remain
in the complementary integral. Differentiating a coarse parameter in
the translated variables differentiates the mean, full action and Haar
factor; it does not discard a moving-domain term.

## 5. Coarse analyticity and gauge covariance

The staircase is a local polynomial expression in the coarse links and
their inverses. All action words and normalized kernel expressions are
holomorphic in a common small complex relative-link neighborhood. One
can use the following deliberately conservative common mixed-derivative
majorant:

\[
 J=10^6(1+A_1+A_2+A_3+B_3).                                   \tag{14}
\]

To verify it, introduce a coarse exponential before the fine fluctuation
exponential on each staircase boundary link. A coarse variable is copied
to 27 such links, but the absolute coefficient row sum counts all
appearances of the original fine word already; identifying copies cannot
increase that sum. Splitting one exponential into two ordered exponentials
costs at most a factor two per differentiated slot. The word counts giving
`A_m` and the finite 162-site kernel support therefore bound the first
mixed derivative of `f_0` and of `H_0` by (14), with spare factors for
all three Pauli coordinates. The kernel force at the staircase remains
identically zero even when the coarse parameters vary. Taking both
coordinate radii at most `s_*/16` stays inside their doubled word domain.

For a coarse component radius no larger than

\[
 \min\{s_*/16,(64BJ)^{-1},r_*/(64BJ)\},                       \tag{15}
\]

the change of `H_0` has weighted norm at most `1/(64B)`, and the change
of `f_0` has norm at most `r_*/(64B)`. Its inverse has coefficient
majorant at most `2B`. The same fixed-point map on the radius-`r_*/2`
ball has contraction constant at most `1/4` after retaining these
margins. Its convergent iterations prove holomorphy of `u_*` in every
coarse variable. The full Taylor coefficients can equivalently be
bounded in the absolutely summable coefficient algebra using the same
Neumann and contraction series. No dimension-dependent Cauchy bound
on a whole torus is used.

Root gauge rotations transform the exact relative-coordinate equation
by orthogonal adjoint matrices. They preserve all real Euclidean link
norms. A transformed solution from (7) remains inside the larger
uniqueness ball, since `sqrt(3)/2<1`; uniqueness proves covariance of
the mean. The Euclidean product balls in (11) consequently transform
covariantly as well. Arbitrary coarse holonomies remain in the staircase
and in every action word.

## 6. Connected dependence: the separate sufficient input and its use

For this paragraph require a representation of `H_0^{-1}` as a convergent
sum of coefficients with **finite connected background supports** containing
both endpoint links. Let `B_loc` bound its row/column sum with support
weight `exp(a |Y|)` and the smaller required spatial weight, on a common
coarse analytic domain. The fixed-box construction in
[finite_support_inverse_logarithm.md](../sources/finite_support_inverse_logarithm.md)
is designed to supply precisely this input. This paragraph does not infer
it from (9).

Reserve exponents explicitly when using that input. If the inverse
construction gives the coefficient weight `exp(a_0 |Y|)`, take the support
exponent here at most `a_0/2` and any additional endpoint-distance exponent
at most `a_0/2`. On the declared connected support graph,
`dist(e,f) <= |Y|-1` for its endpoint anchors, so their combined weight is
at most `exp(a_0 |Y|)`. A fixed edge-midpoint convention adds only its
stated constant displacement factor. This uses the mixed fine/coarse
support convention already specified in the gauge-Hessian note.

For any positive `a<=sigma/1024` small enough for that construction, the
complete loop-word sums give an anchored force coefficient bound
`F_loc delta`, with the sufficient choice

\[
 F_{\rm loc}=100(1+A_1),
                                                               \tag{16}
\]

after taking the coarse analytic radius additionally below
`delta/[100(1+A_2+J)]`. The pointwise force contains a curvature factor
in every term. The additional analytic coefficients cost at most the
first mixed derivative times that smaller radius. The exponential
word-length reserve in (7) of the gauge note pays the complete staircase
support paths. The nonlinear force vertices have the complete coefficient
majorant `B_3` with the same support reserve.

Replace `B` by `max(B,B_loc)` and `F` by `max(F,F_loc)` in (3), and reduce
the coarse analytic radius to the common radius just specified. The
identical contraction proof now takes place in the Banach space of
anchored connected coefficient families. A nonlinear vertex joins its
input supports to its own complete word support; an inverse coefficient
joins the output anchor to the force anchor. Thus every term produced
by the convergent iteration has finite connected support. Products use
the union of supports, and the cardinality weight is submultiplicative.
The scalar geometric estimates (5)–(7) still apply with these enlarged
explicit constants. In particular,

\[
 \|u_*\|_{\rm connected,\,a}\le2\max(B,B_{\rm loc})
                      \max(F,F_{\rm loc})\delta.              \tag{17}
\]

Anchoring a final interaction at an interior support site costs a spare
support exponent and the finite lattice sum of `exp(-a dist)`, as in
the existing C10 rooted-norm conversion. One such rooting factor is
applied to the complete connected union. It is not multiplied once
per endpoint without a summable bound.

This supplies the local background dependence needed for the stationary
shift **provided the finite-support inverse input has been proved and
reviewed**. The reference action at the mean, its Hessian, the fine
Majorana matrix and their full fluctuations may then be composed with
this absolutely convergent local series. Their all-degree coefficient
norms, not selected Taylor orders, must be used in the complete curved
integration theorem. Output-to-next-input membership, large-field
activities and critical physical normalization remain separate gates.
