# Full Wilson two-current contact on the simultaneous ultraviolet sequence

12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Author: ChatGPT GPT-6 Astra Pro, `/root/wilson_progress`.
Task: `november-majorana-source-pressure-20261201`, Issue #270;
current interface: Issue #16. Regulator: `wilson_majorana`.
Input main: `b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
Output scope: `n1/research/november_majorana_transfer_20261201/`.

## 1. New bounded statement and unchanged physical domain

The [complete current-product estimate](wilson_uncapped_current_products_dec12.md),
Section 5, explicitly leaves collisions with composite spectators open.
This note resolves the **whole two-supercurrent diagonal** on that same
simultaneous ultraviolet sequence. It gives the finite-cutoff contact
subtractions, their exact finite normalization, a uniform bound through
the diagonal, and the limiting conserved four-spinor matrix distribution.
It does not assert a multi-current diagonal theorem or an interacting
physical-scale continuum limit.

Use that estimate's original signed Wilson law, its temporal
antiperiodic/spatial periodic seams, and its unchanged domain

\[
b\log N\le\beta\le B\log N,\qquad q=c/\beta,\qquad
-q\le m\le1/2592,\qquad m\longrightarrow0,
\quad T=\min(\beta,1/|m|),\quad
R=\lfloor\exp\sqrt{\log T}\rfloor .                         \tag{1}
\]

The zero-mass convention for `T` is the source's convention. The periods
are even and sufficiently large. All constants `b,B,c` are precisely the
source constants. The source's requirement `R<=T^(1/256)/A` holds
eventually for every fixed path allowance `A`. Choose the local chart
for the fixed compact tests away from the thermal seam; equivalently
translate its center and retain the prescribed antiperiodic continuation.
Its diameter in lattice steps is a fixed multiple of `R`, hence smaller
than `N/2` eventually. The physical source is the complete original current

\[
S_\mu/g=\sum_{a=1}^{3}\sum_{r<s}\gamma^{rs}\gamma_\mu
                         (F_{rs}^a/g)\lambda^a .             \tag{2}
\]

All four output spinor positions and every color and clover leaf remain.
The two-current reading below is its **original normalized signed
expectation**, including its exact value at coincident lattice sites.
The counterterms are local source counterterms in the current-current
distribution. They do not change the lattice measure or current (2).

The imported bounds are [the signed estimate](../joint65_20261211/seventy_1212/wilson/README.md),
equations (7), (10), (12), (13); [the simultaneous estimate](../joint65_20261211/seventy_1212/wilson/rates.md);
and [the complete product extension](wilson_uncapped_current_products_dec12.md),
equations (3), (16)--(19). The separated continuum kernels and original
current signs are in [the Ward calculation](../joint65_20261211/seventy_1212/wilson/ward.md),
equations (5)--(6), and [the original current identity](../stage30_20261124/wilson/ward/current_and_ward.md),
equations (1)--(5), (13), (15), (21). Every input is pinned in the
source manifest.

## 2. The exact free lattice input to every counterterm

The subscript `0` in this note means the massless infinite-lattice free
comparison **with the original Wilson term retained**. It is exactly
the comparison in equation (12) of the signed estimate. In particular

\[
\begin{aligned}
\langle\lambda(z)\lambda(0)^T\rangle_0
={}&\int_{[-\pi,\pi]^4}e^{ik\cdot z}
\frac{\sum_\rho(1-\cos k_\rho)-i\sum_\rho\gamma_\rho\sin k_\rho}
 {[\sum_\rho(1-\cos k_\rho)]^2+\sum_\rho\sin^2k_\rho}
 C^{-1}\,\frac{d^4k}{(2\pi)^4}.                            \tag{3}
\end{aligned}
\]

The clover covariance per color is the four-leaf average of the complete
Gaussian curl. Explicitly, for `r<s`, `u<v`, it is

\[
\begin{aligned}
&\langle(F_{rs}/g)(z)(F_{uv}/g)(0)\rangle_0\\
&=\int_{[-\pi,\pi]^4}e^{ik\cdot z}
\cos\frac{k_r}2\cos\frac{k_s}2\cos\frac{k_u}2\cos\frac{k_v}2\\
&\quad\times
\frac{\delta_{sv}\sin\frac{k_r}2\sin\frac{k_u}2
      -\delta_{su}\sin\frac{k_r}2\sin\frac{k_v}2
      -\delta_{rv}\sin\frac{k_s}2\sin\frac{k_u}2
      +\delta_{ru}\sin\frac{k_s}2\sin\frac{k_v}2}
     {\sum_\rho\sin^2(k_\rho/2)}\,\frac{d^4k}{(2\pi)^4}.
                                                               \tag{4}
\end{aligned}
\]

The full two-current coefficient used in every finite sum is therefore

\[
\begin{aligned}
\langle(S_\mu/g)(z)(S_\nu/g)(0)^T\rangle_0
={}&3\sum_{r<s,\,u<v}\gamma^{rs}\gamma_\mu
       \langle(F_{rs}/g)(z)(F_{uv}/g)(0)\rangle_0\\
&\qquad\times\langle\lambda(z)\lambda(0)^T\rangle_0
                    (\gamma^{uv}\gamma_\nu)^T .              \tag{5}
\end{aligned}
\]

There is no same-current contraction between curvature and gluino.
The factor three is the complete adjoint color contraction. The
even Wilson numerator in (3) is retained at every `z`, particularly
`z=0`. Consequently none of the even contact moments below is
discarded by using the oddness of a continuum kernel.

## 3. Full separated continuum coefficient

The existing scalar kernel is `G(x)=1/(4 pi^2 |x|^2)`. Its differentiated
curvature covariance and gluino covariance, for `x` nonzero, are

\[
\begin{aligned}
\langle\lambda(x)\lambda(0)^T\rangle_0
 &=\frac{\gamma_\rho x_\rho}{2\pi^2|x|^4}C^{-1},\\
\langle F_{rs}(x)F_{uv}(0)\rangle_0
 &=\frac{\delta_{ru}\delta_{sv}-\delta_{rv}\delta_{su}}
          {\pi^2|x|^4}\\
 &\quad-\frac{2(\delta_{sv}x_rx_u-\delta_{su}x_rx_v
                  -\delta_{rv}x_sx_u+\delta_{ru}x_sx_v)}
                 {\pi^2|x|^6} .                            \tag{6}
\end{aligned}
\]

These are limiting kernels, distinguished from the lattice expressions
(3)--(4). Combining the complete pairings gives the exact matrix

\[
\boxed{\displaystyle
\langle S_\mu(x)S_\nu(0)^T\rangle_0
=\frac{3}{\pi^4|x|^8}
 \left[\gamma_\mu(\gamma_\rho x_\rho)\gamma_\nu
 +4\left(\delta_{\mu\nu}-\frac{2x_\mu x_\nu}{|x|^2}\right)
                                      \gamma_\rho x_\rho\right]C^{-1}.}
                                                               \tag{7}
\]

Here the limiting current has the source's normalization; the factors
`1/g` have already been included in the lattice limit.

For completeness, charge transposition gives
`C^{-1}(gamma^{uv} gamma_nu)^T=gamma_nu gamma^{uv} C^{-1}`.
Conjugating a bivector by `gamma_rho x_rho` implements the two-form
reflection in (6). The remaining Clifford sum uses, on scalar and
bivector matrices respectively,

\[
\sum_{r<s}\gamma^{rs}1\gamma^{rs}=-6,\qquad
\sum_{r<s}\gamma^{rs}\gamma^{uv}\gamma^{rs}=2\gamma^{uv}.
\]

Applied to `gamma_mu (gamma.x) gamma_nu (gamma.x)`, whose scalar
part is `2 x_mu x_nu-|x|^2 delta_mu,nu`, this gives

\[
4x_\nu|x|^2\gamma_\mu-2|x|^2\gamma_\mu\gamma_\nu
 (\gamma_\rho x_\rho)-16x_\mu x_\nu(\gamma_\rho x_\rho)
 +8|x|^2\delta_{\mu\nu}(\gamma_\rho x_\rho).
\]

Using `gamma_nu (gamma.x)=2 x_nu-(gamma.x) gamma_nu` proves (7),
with its coefficient and ordering. This is a full spinor identity.

## 4. An explicit conserved extension through the diagonal

Write `Delta` for the continuum Laplacian already used in the Ward
calculation. The following bracket is an ordinary third-order
constant-coefficient differential operator:

\[
\left[
\left(\delta_{\mu\nu}-\frac13\gamma_\mu\gamma_\nu\right)
                         \Delta\gamma_\rho\partial_\rho
-\frac23\partial_\mu\partial_\nu\gamma_\rho\partial_\rho
+\frac13(\gamma_\mu\partial_\nu-\gamma_\nu\partial_\mu)\Delta
\right].                                                     \tag{8}
\]

Its left divergence and left gamma trace are identically zero as
constant-coefficient operators. To check this, use
`(gamma.partial)^2=Delta` and
`(gamma.partial) gamma_nu (gamma.partial)=2 partial_nu
(gamma.partial)-gamma_nu Delta`. No field or source is removed.

Acting (8) on `|x|^{-4}` away from zero gives

\[
-\frac{16}{|x|^8}
\left[\gamma_\mu(\gamma_\rho x_\rho)\gamma_\nu
 +4\delta_{\mu\nu}\gamma_\rho x_\rho
 -\frac{8x_\mu x_\nu}{|x|^2}\gamma_\rho x_\rho\right].        \tag{9}
\]

The locally integrable scalar `log(|x|^2)/|x|^2` defines a distribution
without any value at zero. Since
`Delta[log(|x|^2)/|x|^2]=-4/|x|^4` away from zero, an explicit
extension of (7) is

\[
\boxed{\displaystyle
\frac{3}{64\pi^4}
\left[
\left(\delta_{\mu\nu}-\frac13\gamma_\mu\gamma_\nu\right)
                         \Delta\gamma_\rho\partial_\rho
-\frac23\partial_\mu\partial_\nu\gamma_\rho\partial_\rho
+\frac13(\gamma_\mu\partial_\nu-\gamma_\nu\partial_\mu)\Delta
\right]\Delta\frac{\log|x|^2}{|x|^2}\ C^{-1}.}              \tag{10}
\]

The reference length inside the logarithm is one in the source's
physical coordinate convention. Formula (10) is conserved and
gamma-traceless **as a distribution including zero**, since the
operator identities preceding (9) commute with the remaining
derivatives. It is odd in `x`, has scaling degree seven, and has
both external spinor indices. This is a specified local contact
scheme, not an assertion that the raw lattice current product
converges without source counterterms.

There is an explicit dependence on the reference length. Introduce a
positive reciprocal reference length `mu_R` by replacing the logarithm
with `log(mu_R^2 |x|^2)`. Since
`Delta(|x|^{-2})=-4 pi^2 delta`, the derivative of (10) with respect
to `log mu_R` is exactly

\[
-\frac3{8\pi^2}
\left[
\left(\delta_{\mu\nu}-\frac13\gamma_\mu\gamma_\nu\right)
                         \Delta\gamma_\rho\partial_\rho
-\frac23\partial_\mu\partial_\nu\gamma_\rho\partial_\rho
+\frac13(\gamma_\mu\partial_\nu-\gamma_\nu\partial_\mu)\Delta
\right]\delta(x)\ C^{-1}.                                  \tag{10a}
\]

This is a computed local scheme dependence. The same identities keep
it conserved and gamma-traceless. It is not a claim of an anomalous
supersymmetry Ward identity.

## 5. Exact finite lattice counterterms and finite contact normalization

Let `varphi` be a smooth compactly supported scalar test. In the next
display all test derivatives are evaluated at zero. Use the scalar
cutoff `(1-|x|^2)_+^8`, meaning `(1-|x|^2)^8` for `|x|<=1` and
zero for `|x|>1`. The full polynomial test to subtract is

\[
(1-|x|^2)_+^8\left[
(1+8|x|^2)\{\varphi(0)+x_\alpha\partial_\alpha\varphi(0)\}
+\frac12x_\alpha x_\beta\partial_\alpha\partial_\beta\varphi(0)
+\frac16x_\alpha x_\beta x_\gamma
        \partial_\alpha\partial_\beta\partial_\gamma\varphi(0)
\right].                                                     \tag{11}
\]

Its Taylor coefficients through total order three are exactly those
of `varphi`. Thus their difference vanishes to order four at zero.
The cutoff is seven times continuously differentiable, enough for
the five derivatives in (10); its use here requires no boundary
delta terms in that formula.

The required sequence of renormalized original readings is:

1. Take the original signed reading
   `R^{-4} sum_z R^7 <(S_mu/g)(z)(S_nu/g)(0)^T> varphi(z/R)`.
2. Subtract the finite sum `R^3 sum_z <(S_mu/g)(z)(S_nu/g)(0)^T>_0`
   times (11) evaluated at `x=z/R`. Every summand is given by
   the exact integrals (3)--(5); only `|z|<=R` occurs in this sum.
3. Add the following finite local matrices, with all displayed
   derivatives acting on `varphi` at zero:

\[
\begin{aligned}
\frac1{\pi^2}\bigg[
&-\frac{27}{4}\gamma_\mu(\gamma_\rho\partial_\rho)\gamma_\nu
-18\delta_{\mu\nu}\gamma_\rho\partial_\rho
+9(\gamma_\mu\partial_\nu+\gamma_\nu\partial_\mu)\bigg]
                                  \varphi(0)\,C^{-1},         \tag{12}\\
\frac1{13440\pi^2}\bigg[
&-4663\Delta\gamma_\mu(\gamma_\rho\partial_\rho)\gamma_\nu
-13779\delta_{\mu\nu}\Delta\gamma_\rho\partial_\rho\\
&+4873\Delta(\gamma_\mu\partial_\nu+\gamma_\nu\partial_\mu)
+8066\partial_\mu\partial_\nu\gamma_\rho\partial_\rho
\bigg]\varphi(0)\,C^{-1}.                                    \tag{13}
\end{aligned}
\]

The expression `derivatives varphi(0)` in (12)--(13) means apply
the displayed derivatives to the test, then evaluate at zero.
This convention avoids a sign ambiguity with derivatives of delta.
The finite even-order additions are zero because (10) is odd.
**The even-order lattice subtractions in step 2 remain present.**

Here is an independent exact computation of all coefficients in
(12)--(13). Pairing (10) against a test means integrating
`-3/(64 pi^4)` times `log(|x|^2)/|x|^2` against (8) followed by
`Delta` acting on that test. For a monomial with nonnegative even
exponents `2a_0,...,2a_3`, its scalar integral over the unit ball,
divided by `pi^2`, is

\[
-\frac{\prod_{j=0}^{3}(2a_j)!/(4^{a_j}a_j!)}
       {(a_0+a_1+a_2+a_3+1)!\,(a_0+a_1+a_2+a_3+1)^2} .        \tag{14}
\]

It is zero if any exponent is odd. This follows by the exact sphere
moments and the integral of `r^{2(a_0+...+a_3)+1} log r^2`.
Applying (14) to the derivatives of (11) gives the complete tensor
identities below. In them `v` is any real four-vector, introduced only
to record the polarization of the test jets; both identities are
polynomial in `v` and hence determine every jet coefficient.

For the linear term `(1-|x|^2)^8(1+8|x|^2)(v.x)`,

\[
\begin{aligned}
\pi^{-2}\int_{|x|<1}\frac{\log|x|^2}{|x|^2}
                \partial_\rho\Delta^2[\cdots]\,d^4x
 &=432v_\rho,\\
\pi^{-2}\int_{|x|<1}\frac{\log|x|^2}{|x|^2}
                \partial_\mu\partial_\nu\partial_\rho\Delta[\cdots]\,d^4x
 &=72(\delta_{\mu\nu}v_\rho+\delta_{\mu\rho}v_\nu
                                  +\delta_{\nu\rho}v_\mu).
                                                               \tag{15}
\end{aligned}
\]

For the cubic term `(1-|x|^2)^8(v.x)^3`, the same two integrals are

\[
\frac{4663}{35}|v|^2v_\rho,
\qquad
\frac{4033}{35}v_\mu v_\nu v_\rho
+3|v|^2(\delta_{\mu\nu}v_\rho+\delta_{\mu\rho}v_\nu
                                  +\delta_{\nu\rho}v_\mu).    \tag{16}
\]

Inserting (15)--(16) into the full operator (8), and retaining the
Taylor factor `1/6` for the cubic jet, gives (12)--(13). Equations
(14)--(16) are also checked independently by exact polynomial
integration in the accompanying program. No lattice contact is
replaced by a continuum oddness assumption in this calculation.

## 6. Uniform passage through the pair diagonal

The dyadic estimates for (3)--(4), used already in the Ward source,
give norms bounded by a constant times `(1+|z|)^{-3}` and
`(1+|z|)^{-4}` respectively. Equation (5) therefore gives

\[
\left\|\langle(S_\mu/g)(z)(S_\nu/g)(0)^T\rangle_0\right\|
                                  \le C(1+|z|)^{-7}.          \tag{17}
\]

Each lattice contact moment of degree `j=0,1,2,3` in step 2 of
Section 5 consequently costs at most a constant times, respectively,

\[
R^3,\qquad R^2,\qquad R,\qquad 1+\log R.                   \tag{18}
\]

These are bounds on the complete coefficients, not declarations that
every leading coefficient is nonzero. They keep the full Wilson
scalar term and all spinor tensor structures.

Subtract (11) from the test. For `|x|<=epsilon`, its absolute value
is at most a fixed test-seminorm times `|x|^4`. Thus the free
renormalized sum from `|z|<=epsilon R` is bounded by

\[
C_\varphi R^{-1}
  \sum_{|z|\le\epsilon R}\frac{|z|^4}{(1+|z|)^7}
\le C_\varphi(\epsilon+R^{-1}).                            \tag{19}
\]

The shell bound uses at most a constant times `(1+j)^3` sites on
the `j`th unit shell. Away from zero, the existing scaled kernel
convergence, with the full two Wick contractions, gives (7).
Equation (19) permits the limit through the whole diagonal. The
limit before (12)--(13) is the integral of (7) against the test
minus (11). Pairing (10) against that difference yields this same
integral: it vanishes to order four and the boundary terms from
integrating the five derivatives outside a ball tend to zero.
Pairing (10) against (11) is exactly (12)--(13). This proves that
the complete three-step prescription tends to (10).

The transfer from the original signed law has the required uniform
price, including its contact counterterms. The full two-current
word has `s=2`, `n=2`; equation (3) of the uncapped product theorem
gives a uniform entry error

\[
C\{R^4T^{-1/128}+R^{-P}\}.
\]

There are a bounded multiple of `R^4` sites on the fixed compact
support of the test and (11). The Riemann factor is `R^{-4}` and
the physical current factor is `R^7`. Therefore the entire error,
even if one first forms each lattice contact moment separately,
is at most

\[
C_\varphi\{R^{11}T^{-1/128}+R^{7-P}\}.                    \tag{20}
\]

Take `P=9`. On (1), `R^{11}T^{-1/128}` tends to zero since its
logarithm is at most `11 sqrt(log T)-(log T)/128`; also `R^{-2}`
tends to zero. The comparison uses the same original denominator
and includes the source cofactors on the exceptional and singular
configurations. No positive comparison reading is substituted for
the actual final expectation.

Translation invariance of the original constant-mass law extends the
statement from a current fixed at zero to an arbitrary compact test in
both current positions. Sum first over their common center with the
factor `R^{-4}`. This produces a relative-position test with uniformly
bounded derivatives and fixed compact support. Its continuum limit is
the integral of the original two-position test over the common center.
The estimates (19)--(20) are uniform for this family. The subtractions
(11)--(13) then act on the full pair diagonal, with the common center
left integrated. Matrix-valued test components follow by linearity.

## 7. Scope, checks, and remaining obligation

This supplies a uniform current-current contact renormalization for
the original signed interacting finite-cutoff measures along (1),
with a fully computed free ultraviolet limit. The whole pair
diagonal is included. Its limiting contact convention is explicitly
conserved and gamma-traceless, and all finite contact normalization
coefficients are fixed by (11)--(16).

It does not assert mixed collisions with additional composite
spectators, three or more currents colliding, compatibility of
nested subtractions, the individual breaking-term estimates, a
critical interacting mass trajectory, or interacting physical
supercharges. The low-mass band (1) remains the same band whose odd
sources at fixed physical separation are suppressed in the original
signed theorem. No whole E13 or F08 gate, and no score change, is
claimed.

The author ran

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_two_current_contact_dec12.py
```

The checker records the full Clifford and charge contraction, all
four clover-leaf phases, the differential operator identity, its
left and right divergence and gamma-trace polynomials, all 35 Taylor
jet monomials, and the independent rational contact integrals.
The deterministic output is
[`wilson_two_current_contact_checks_dec12.json`](wilson_two_current_contact_checks_dec12.json).
The seven imported project blobs were verified byte-for-byte against
the immutable input tree and are listed in
[`wilson_two_current_contact_sources_dec12.json`](wilson_two_current_contact_sources_dec12.json).
These finite checks support the displayed algebra; they do not
numerically evaluate the physical gauge integral or establish its
inherited uniform bounds. A separately attributed analytic scope
review is required before research acceptance.

**Attribution.** The original current, signed comparison, and complete
source moment bounds retain the authorship stated in their pinned
source packets. The new pair-kernel contraction, full contact
subtractions, finite coefficients, and uniform diagonal passage here
are by `/root/wilson_progress`. `/root` independently recomputed the
radial constants through harmonic radial Laplacians and checked the
exact scale-contact identity (10a); that distinct calculation agrees
with the multivariate polynomial integration above. `/root` also
replayed the 202-assertion checker. These reviewer replays are not
additional primary assertions. The separately assigned analytic and
scientific-scope reviewer is `/root/gate_audit`. All of these are
internal AI contributions by ChatGPT GPT-6 Astra Pro, not external
human refereeing or formal proof-assistant certification.
