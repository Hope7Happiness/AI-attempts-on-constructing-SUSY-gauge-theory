# Wilson: the pressure-centered mass disk with complete local mass sources

Human operator: Li Botao. Derivation: ChatGPT GPT-6 Astra Pro, `/root`.
12 December 2026, America/Los_Angeles. Issue #270,
`november-majorana-source-pressure-20261201`; Wilson–Majorana, B08/C14/C18.
Scientific input: `ed62429208e2c7aa478ad453887eff4bdad61bb3`.
This is a composition of the existing complete local-source theorem and
the reviewed pressure-centered disk, with a new joint domain and constants.
The original full field, temporal holonomy, signed Berezin law and all
local saturation coefficients are retained.

## 1. Inputs and the joint domain

Use the original kinetic-centered transfer `T`, partition `Z`,
logarithmic mass `tau=log(1+m)`, and `p(tau)=log Z(tau)` from
[the pressure-centered disk](wilson_centered_mass_disk_20261212.md).
Keep its family

\[
N=32\cdot3^j,\quad j\ge0,\quad N_t=N,\quad V=N^4,
\qquad \beta/\log N\text{ in a fixed positive compact interval},
\]

its sufficiently-large-cutoff condition, and its compact interior and
outer real mass bands in `m>-1`. The constants `A,L,d` have exactly the
meanings given there. In particular

\[
|p'(\tau)-f'(\tau)|\le A V\beta^{-1/20},\qquad
|f''(\tau)|\le LV,\qquad
r=\min\left\{\frac d2,
\frac1{8(1+AV\beta^{-1/20}+\sqrt{LV})}\right\}.
\tag{1}
\]

The complex uniform logarithmic increment is `z`; write `s=Re z`.
The additive local scalar mass increments `delta_y` are exactly those
of [the complete local-mass theorem][local]. At every original spacetime
site `y`, the deformed bare mass is

\[
\exp(\tau+z)-1+\delta_y.
\tag{2}
\]

The six coherent modes at that site all receive the same increment;
they are the invertible rewriting of its twelve original Majorana
generators. The local term in the action is exactly
`(1/2) sum_y delta_y lambda_y^T C lambda_y` with the original negative
exponent. Nothing is divided by a fixed-background Pfaffian.

The joint closed domain proved here is

\[
\boxed{\quad |z|\le r/4,\qquad
\sum_y|\delta_y|\le\frac{\exp(\tau-r/4)}{96}.\quad}
\tag{3}
\]

Every finite support, including the entire finite lattice, is allowed.
The local bound is a sum of the absolute increments; it is not a
support-independent bound on their maximum. On (3),

\[
\boxed{\quad
|Z(\tau+z,\delta)|
\ge\frac{53}{70}Z(\tau)\exp\{s p'(\tau)\}>0.
\quad}
\tag{4}
\]

In the notation `T_t` for the exact transfer at slice `t` with the
specified local masses, the complete ordered normalized operator obeys

\[
\boxed{\quad
\left\|\frac{\prod_{t=0}^{N_t-1}T_t(\tau+z,\delta(t))}
{Z(\tau+z,\delta)}\right\|_1\le\frac{256}{159}<2.
\quad}
\tag{5}
\]

The product is in the original time order. For time-dependent real
increments it need not be self-adjoint or positive. Equation (5) is a
trace-class ordered-operator bound, not a positivity assertion for an
inhomogeneous density matrix. At `z=0,delta=0` it is the original
positive normalized state.

## 2. Positive coefficients before the time-ordered trace

The full local-source theorem, section 2, proves the multivariate
positive-operator expansion of the canonical one-slice density in
`x_y=1+m_y`. Its proof uses the complementary exterior identity for
`det B Gamma(B^{-1})`, the Cauchy–Binet formula, and the common
mass-independent pairing congruence. The degree at each site is at most
six, including degree six. The unchanged kinetic and gauge congruences
give the same positive coefficients for each transfer on the complete
physical Hilbert space. Positivity is asserted for these operator
coefficients, not for traces of their noncommuting products.

Use `T_t^{[k]}` for the coefficient of
`product_(y on t) delta_y^{k_y}`, as in that theorem; here
`0<=k_y<=6`. Its positive multivariate coefficients are unchanged when
the common mass is complex. Indeed each original monomial
`product_y x_y^{nu_y}` contributes the positive scalar multiple

\[
\left[\prod_{y\text{ on }t}{\nu_y\choose k_y}\right]
\exp\left\{(\tau+z)\sum_{y\text{ on }t}(\nu_y-k_y)\right\}
\tag{6}
\]

times its positive coefficient operator; monomials with `nu_y<k_y`
give zero. The notation `nu_y` denotes the original monomial degree,
always between zero and six, and does not select physical modes.

Applying Cauchy–Schwarz to the finite sum of coefficient square roots,
with the imaginary exponential in (6) as a unit-modulus multiplier,
gives for every pair of full physical vectors `u,v`

\[
|\langle u,T_t^{[k]}(\tau+z)v\rangle|
\le
\langle u,T_t^{[k]}(\tau+s)u\rangle^{1/2}
\langle v,T_t^{[k]}(\tau+s)v\rangle^{1/2}.
\tag{7}
\]

Equation (8) of the local-source input, at real mass
`exp(tau+s)-1`, states exactly

\[
0\le T_t^{[k]}(\tau+s)
\le\left[\prod_{y\text{ on }t}{6\choose k_y}
e^{-(\tau+s)k_y}\right]T(\tau+s).
\tag{8}
\]

Consequently the relative quadratic form of `T_t^{[k]}(tau+z)`
between two `T(tau+s)^{1/2}` factors extends to a bounded operator,
with norm at most the bracket in (8). The extension uses its bounded
form on the dense range, not an inverse spectral-gap hypothesis.

## 3. All local coefficients in the original vacuum units

The complete coherent identity of the local-source theorem, equation
(10), identifies the deformed path integral with the ordered product
in (5). It is a polynomial identity in the additive mass increments
and an entire identity in `z`; therefore it retains the original spin
seam and temporal holonomy for complex values as well.

Use the relative factors supplied by (7)–(8) and group adjacent half
transfers. For the trace norm apply Schatten Holder with exponent
`2 N_t` to the two end half transfers and exponent `N_t` to the
`N_t-1` interior full transfers. These exponents have reciprocal
sum one and their norms multiply to `Z(tau+s)`; no trace-norm
cyclicity is used. The result, for every complete
spacetime degree list, is the trace-norm coefficient estimate

\[
\left\|[\prod_y\delta_y^{k_y}]
\prod_t T_t(\tau+z,\delta(t))\right\|_1
\le Z(\tau+s)\prod_y{6\choose k_y}e^{-(\tau+s)k_y}.
\tag{9}
\]

The zero-degree slice factors are included; their relative norm is at
most one. The trace absolute value is no larger than this trace norm.
Summing every degree yields

\[
\left\|\prod_t T_t(\tau+z,\delta(t))\right\|_1
\le Z(\tau+s)\prod_y(1+e^{-\tau-s}|\delta_y|)^6,
\tag{10}
\]
\[
|Z(\tau+z,\delta)-Z(\tau+z,0)|
\le Z(\tau+s)
\left[\prod_y(1+e^{-\tau-s}|\delta_y|)^6-1\right].
\tag{11}
\]

The subtraction in (11) removes only the source-free term from a
difference of complete polynomials. All nonzero degrees, including
every locally saturated coefficient and all shared-time contacts,
remain in (9)–(11).

## 4. Centering the uniform mass and retaining the local budget

The reviewed pressure-disk input gives, on `|z|<=r/4`,

\[
\left|\frac{Z(\tau+z,0)}{Z(\tau)}e^{-zp'(\tau)}-1\right|
\le\frac16,
\qquad
\frac{Z(\tau+s)}{Z(\tau)}e^{-sp'(\tau)}
\le e^{1/8}\le\frac87.
\tag{12}
\]

The local budget (3) implies

\[
6e^{-\tau-s}\sum_y|\delta_y|\le\frac1{16},
\qquad
\prod_y(1+e^{-\tau-s}|\delta_y|)^6
\le e^{1/16}\le\frac{16}{15}.
\tag{13}
\]

Both rational exponential bounds follow termwise from the geometric
series. Combining (11)–(13) gives the centered scalar estimate

\[
\left|\frac{Z(\tau+z,\delta)}{Z(\tau)}e^{-zp'(\tau)}-1\right|
\le\frac16+\frac87\left(\frac{16}{15}-1\right)
=\frac{17}{70}.
\tag{14}
\]

Its complement is `53/70`, proving (4). The centered trace-norm
upper bound from (10) is `128/105`. Dividing by `53/70` proves
(5), since

\[
\frac{128}{105}\frac{70}{53}=\frac{256}{159}.
\tag{15}
\]

No pointwise sign for the spacetime Pfaffian or for a product of
positive transfer coefficients is used in these divisions.

## 5. Complete mixed derivatives and bounded inserted words

Fix finitely many bounded physical operators `B_i` at specified cuts
of the same ordered transfer product. Keep all `N_t` transfer factors;
a cut can carry several marks in their prescribed order. Repeating
the Holder argument multiplies the numerator bound only by
`product_i ||B_i||`. Dividing by the same original deformed partition
therefore gives `256/159` times this product on the entire domain (3).
If a mark depends holomorphically on the masses, use its supremum norm
on that domain and differentiate the entire marked word, including
the mark. No contact derivative is omitted.

For any finite local degree list, choose positive radii `r_y` satisfying

\[
\sum_y r_y\le\frac{e^{\tau-r/4}}{96}.
\tag{16}
\]

Banach-valued Cauchy differentiation gives, for every integer `k>=0`,

\[
\left\|
\left.\partial_z^k\prod_y\partial_{\delta_y}^{k_y}
\frac{\prod_tT_t(\tau+z,\delta(t))}{Z(\tau+z,\delta)}
\right|_{z=0,\delta=0}\right\|_1
\le\frac{256}{159}\,k!\left(\frac4r\right)^k
\prod_y k_y!r_y^{-k_y}.
\tag{17}
\]

The analogous scalar estimate for the full marked quotient includes
the product of the bounded mark norms. The undivided original
polynomial still has degree at most six at each site; the normalized
quotient can have derivatives of all orders because its denominator
also varies. Equation (17) includes those denominator derivatives.

Thus the improved homogeneous logarithmic disk is compatible with
the existing fixed local mass-source budget and every local scalar
contact. A source dictionary with growing support must still obey
(16); no extensive local maximum-norm ball is inferred.

## 6. Scope, donor interface, and checks

The local polynomial, the single-site saturation, and the uncentered
local budget were already proved in the local-source input. The
pressure-centered homogeneous disk was already proved in PR #521.
The new conclusion is their simultaneous original-law domain
(3), the complete operator constants (4)–(5), and the joint derivative
estimate (17). It does not establish spatially inhomogeneous pressure
curvature, a physical current norm on this domain, a fixed homogeneous
radius, a Ward root, or its determinant lower bound.

The selected November donor is
`YM.Massive.Pressure.Ray.Budget`, `jointFit`, and `pressure` in
`proof/YM/Massive/Pressure/Runs.lean`, lines 74–138, at
`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`.
The exact source copy in
`november_majorana_transfer_20261201/signed_pressure_dec12_inputs/Runs.lean`
was read. Its extracted scalar must be holomorphic and nonzero on its
common disk, and it requires upper and real lower budgets at all
specified stops. Equations (3)–(17) concern the full original finite
transfer and local scalar sources. They do not supply the donor's
scale-dependent extracted densities or their all-stop budgets.

Accordingly B08.5 and C14–C18 retain their existing status. There is
no score increment. The two-regulator scores remain separately
701/10 and 352/5 at the input ledger.

The accompanying checker tests positive multivariate coefficients,
complex coefficient-form domination, the complete ordered product,
mixed local/global differentiation and every rational constant using
exact arithmetic. Its finite matrices are diagnostic fixtures on
their entire stated spaces; they are not a physical Haar integral,
a change of regulator, a Lean replay, or a proof of analytic
uniformity. The analytic proof is sections 2–5.

## Immutable source bindings

All repository inputs below were read at the declared input main.

| File | Git blob | Used statement |
|---|---|---|
| `wilson_centered_mass_disk_20261212.md` | `4b4053f32db8fa50b692eb76d80e076ee1838327` | Equations (5), (11), (13): radius and centered scalar bounds |
| `n1/research/intrinsic_covariance_20261125/local_mass_sources.md` | `e6b20fe67c6b3eb77cd533cd5a42bbae62d88544` | Complete positive multivariate transfer coefficients, all local contacts and ordered trace |
| `n1/research/intrinsic_covariance_20261125/reviews/mass_source_scope_review.md` | `982d5903b7f56336d99625e2e8771f666948e48d` | Distinct original scope and Cauchy–Binet review |
| `n1/research/team_20261124/b08/mass_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` | Full positive uniform transfer polynomial and scalar contacts |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | Actual pressure response and exact thermal family |

[local]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ed62429208e2c7aa478ad453887eff4bdad61bb3/n1/research/intrinsic_covariance_20261125/local_mass_sources.md
