# Wilson two-current bounds at every separated time and complete time moments

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), task `november-majorana-source-pressure-20261201`.
Route: Wilson–Majorana. Existing C14, C18 and current-source interfaces.
Human operator: Li Botao. Derivation and exact checks: OpenAI ChatGPT,
GPT-6 Astra Pro, `/root/wilson_supplier`, 12 December 2026.
Input main: `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`.

This extends the already reviewed bare-current theorem in PR #516. It does
not change a criterion or request scientific credit. The original signed
partition, complete ordered Majorana coefficients, temporal contacts and
all gauge variables are retained.

## 1. Exact inherited hypotheses

Use the original compact Wilson gauge law and adjoint Wilson–Majorana
field, periodic gauge and spatial spin, antiperiodic temporal spin, and

\[
N=32\cdot3^j,\qquad j\ge0,\qquad \beta\ge4,
\qquad 0<b_0\le\frac{\beta}{\log N}\le B_0<\infty,
\qquad m\in J\Subset(-1,\infty).
\]

The symbols `N`, `beta`, `J`, `O_i`, `A`, `rho`, `X`, `d_i` and the
time placements are those of [the complete temporal-current proof](wilson_temporal_products_dec12.md),
Git blob `a969bf6b875f832b55075eabd00533b7b8161232` at the input commit.
Its [thermal-tail input](wilson_thermal_tails_dec12.md) has blob
`bdd92061d8a44a6f38bc55222cb440319b45cd2e`; its [complete static/contact input](wilson_static_frames_dec12.md)
has blob `50a8bd4ef4273842443377c63415e876332d9eaf`.

In particular, `O_i` is an actual component of the original complete
four-leaf current `S_mu/g` or the corresponding clover–gluino probe divided
by `g`, with its given spinor readout and original ordering. `A` is its
normalized signed product, not an absolute-Pfaffian expectation. The
transfer density is `rho=T^N/Z_1` on the entire physical Hilbert space.
Constants below depend on the same compact parameter bounds and fixed
current readouts as the input.

## 2. Two-current estimate independent of the positive time gaps

For two center times with both cyclic gaps at least three,

\[
\boxed{\displaystyle
\sup_{\text{spatial locations}}
       |A(t_1,t_2)|\le C_{J,2}.}
\tag{1}
\]

This improves the generic product-of-gap estimate in equation (5) of
the input when there are exactly two currents. Neither time gap has to
be a fixed fraction of the period.

### Both adjoints have the required thermal moments

Equation (7) of the input with exponent two bounds each placement's
`Tr rho X^dagger X`. The same bound holds for `Tr rho X X^dagger`.
For an endpoint electric placement, taking the adjoint exchanges the
annihilation and creation row and reverses the skew derivative. The
bounded Fock row commutes with that gauge derivative. Both directions
therefore have the same complete bond-label form bound
`C(R_1+R_2)^2`, whose thermal expectation is bounded by the inherited
electric tails.

For a middle placement, the input writes `X=U^dagger H U`, where `U`
is the full unitary change of centering and `H` is the relative slice
matrix. Both `H^dagger H` and `H H^dagger` are bounded by

\[
C\left(1+\sum_{f\ \mathrm{incident}}
                   \sqrt{2\beta E_f}\right)^2
\]

times the identity in the whole Fock fiber. The inherited spatial
thermal-tail estimate bounds both traces. Consequently, for every
placement and its adjoint,

\[
\operatorname{Tr}\rho X^\dagger X\le C,
\qquad
\operatorname{Tr}\rho X X^\dagger\le C.
\tag{2}
\]

### Complete trace interpolation

For `0<=s<=1`, Schatten interpolation at exponent two gives

\[
\begin{aligned}
\|\rho^{(1-s)/2}X\rho^{s/2}\|_2^2
&\le
(\operatorname{Tr}\rho XX^\dagger)^{1-s}
(\operatorname{Tr}\rho X^\dagger X)^s.
\end{aligned}
\tag{3}
\]

The logarithm of the squared Hilbert–Schmidt norm is convex in `s`;
this follows from the three-lines inequality, whose imaginary
increments are unitary left and right multiplications. The endpoint
values are the two traces displayed. This does not require `X` to
commute with `rho`.

For an unbounded endpoint placement use the bounded operators
`X(1+epsilon X^dagger X)^(-1/2)`, with `epsilon>0`. Their two squared
moduli are bounded respectively by `X^dagger X` and `X X^dagger`.
For their difference from `X`, both thermal squared norms tend to zero
by monotone spectral calculus and (2). Applying (3) to differences
justifies convergence in every intervening Hilbert–Schmidt norm. This
uses the entire operator at every `epsilon`; no spectral subspace is
discarded.

Trace Cauchy–Schwarz and (3) now imply

\[
\begin{aligned}
|\operatorname{Tr}\rho^{1-s}X\rho^sY|^2
\le{}&
(\operatorname{Tr}\rho XX^\dagger)^{1-s}
(\operatorname{Tr}\rho X^\dagger X)^s\\
&\times
(\operatorname{Tr}\rho Y^\dagger Y)^{1-s}
(\operatorname{Tr}\rho YY^\dagger)^s.
\end{aligned}
\tag{4}
\]

Both moments of `Y` are controlled in the same way. For the actual two
currents, the time placements have offsets `0,1/2,1`. The two transfer
exponents are the original gaps plus the difference of those offsets;
each is positive when the center gaps are at least three, and their
sum is exactly `N`. Each term is therefore the left side of (4) for
one `s` in `[0,1]`, up to its original seam sign. The bounded number
of full placements yields (1). This argument retains the signed
current expectation; it never replaces that expectation by an
unsigned spacetime measure.

## 3. All finite time moments for two currents, including collisions

For every real `p>=1`,

\[
\boxed{\displaystyle
\frac1{N^2}\sum_{0\le t_1,t_2<N}
 \sup_{\text{spatial locations}}|A(t_1,t_2)|^p
\le C_{J,2}^{\,p}
 +\frac{5}{N}\,C_{J,2,\mathrm{contact}}^{\,p}\beta^{5p}.}
\tag{5}
\]

The constant `C_(J,2,contact)` is the complete two-current word
constant in equation (9) of the static/contact input. That theorem
uses the actual ordered joint row at coincident times. Two currents
cost at most `beta^5`: their explicit factors give `beta`, while
their total static spin over all transitions is at most two. The
bad center pairs satisfy cyclic distance at most two. For every
first center there are exactly five such second centers because
`N>=32`. Equation (1) controls all remaining pairs, proving (5).

On the declared logarithmic family the second term tends to zero
and has a finite uniform supremum. Explicitly,

\[
\frac{\beta^{5p}}N
\le B_0^{5p}\frac{(\log N)^{5p}}N
\le B_0^{5p}\left(\frac{5p}{e}\right)^{5p}.
\tag{6}
\]

The last inequality is the maximum of `x^(5p)e^(-x)` over `x>=0`.
For `0<epsilon<1/2`, the part of (5) with cyclic center distance
at most `epsilon N` is bounded by

\[
2\epsilon C_{J,2}^{\,p}
 +\frac{5}{N}C_{J,2,\mathrm{contact}}^{\,p}\beta^{5p}.
\tag{7}
\]

Indeed the separated nearby pairs number at most
`2 N floor(epsilon N)`; the original five contact pairs per center
are accounted for by the second term. Thus two-current time-counting
moments are uniformly integrable at every finite exponent, including
the exponent two endpoint. In particular, pairing this complete
two-time kernel with any prescribed joint time profile is bounded
by the profile's normalized conjugate-exponent norm times the
`p`th root of (5), by the ordinary finite-sum Hölder inequality.
The endpoint exponent one for the profile is not claimed.

## 4. Explicit endpoint bounds for every fixed number of currents

For any `k>=2` and `p>=1`, put `q=p/2` as the exponent in the
following scalar calculation. The decreasing right Riemann sum obeys

\[
\begin{aligned}
\frac1N\sum_{d=1}^N\min\{\beta^q,(N/d)^q\}
&\le\int_0^1\min\{\beta^q,x^{-q}\}\,dx\\
&=\begin{cases}
\displaystyle\frac{q\beta^{q-1}-1}{q-1},&q\ne1,\\[5pt]
1+\log\beta,&q=1.
\end{cases}
\end{aligned}
\tag{8}
\]

Split the integral at `x=1/beta`. Its first part is
`beta^(q-1)`, and integrating the second part gives the displayed
exact expression. For `q<1` this is at most `1/(1-q)`; for `q>1`
it is at most `q beta^(q-1)/(q-1)`.

Apply equation (5) of the temporal-current input to separated center
tuples. Anchor the first label, select the cyclic order of the
other `k-1` labels, and select a largest gap. That gap is at least
`N/k`, and its factor to power `p` is at most `k^(p/2)`. The
other `k-1` gaps determine the selected largest gap. Dropping their
sum constraint only increases the nonnegative sum. There are at
most `(k-1)!` cyclic orders and `k` choices of largest gap. Hence
the full separated contribution is at most

\[
k!\,k^{p/2}C^{kp}
\begin{cases}
\displaystyle
\left(\frac{(p/2)\beta^{p/2-1}-1}{p/2-1}\right)^{k-1},&p\ne2,\\[6pt]
(1+\log\beta)^{k-1},&p=2.
\end{cases}
\tag{9}
\]

For the remaining tuples, any one of the `k(k-1)/2` label pairs
can have cyclic distance at most two, giving fraction at most
`5 k(k-1)/(2N)`. Use the original complete `k`-current word
bound from the static/contact input, `C_(J,k,contact) beta^(5k/2)`.
Thus the full normalized `p`th moment is at most (9) plus

\[
\frac{5k(k-1)}{2N}
C_{J,k,\mathrm{contact}}^{\,p}\beta^{5kp/2}.
\tag{10}
\]

This retains every contact tuple and every source term. At `p=2`
the separated cost is only the explicit power
`(1+log beta)^(k-1)`, rather than a power of `log N`. At `p>2`
it is bounded by the explicit power
`beta^((p/2-1)(k-1))` times the constants in (9). For exactly two
currents, equations (5)–(7) improve these generic bounds to a
uniform bound at every finite `p`.

## 5. Physical scope and next missing supplier

These are bounds for the original complete bare currents divided by
`g`. They do not pay the physical current's inverse-spacing factor,
identify an interacting Ward-root mass, bound the complete
physically normalized source hierarchy, or compare the retained
signed Ward numerator with a negative margin. The bounds therefore
do not complete C14, C18, B08.3.3 or B08.3.5. The fixed original
rubric and both canonical scores are unchanged by this note.

The sharper two-current bound supplies a full same-measure time
estimate on every mass in the inherited compact interval, including
negative masses. Uniform same-time contact moments would require
an additional bound on the complete joint temporal insertion;
they are not inferred from products of separately mapped rows.
Critical physical scaling and the actual Ward denominator remain
separate missing estimates.

The accompanying exact checker tests noncommuting complete trace
inequalities, cyclic gap counts, the rational moment endpoints,
and complete contact counting. It neither integrates the physical
Haar law nor proves the uniform analytic input. The proof of the
uniform new bounds is given above and depends on the three pinned
input theorems.
