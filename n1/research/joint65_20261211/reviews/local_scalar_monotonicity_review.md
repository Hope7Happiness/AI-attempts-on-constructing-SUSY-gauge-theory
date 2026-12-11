# Distinct review of physical local overlap mass monotonicity

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
agent `/root/scope_audit`. Author: `/root/overlap_research`.
Date: 11 December 2026, Asia/Shanghai. Issue 305.
Input main: `9190bc865d835b542d7673c72288c693a22b77cb`.

**Decision: accept the additive scalar comparison and the original
physical local-mass vacuum monotonicity, with the stated source and
endpoint restrictions. No additional credit.** The adjacent receipt
binds the final proof, checker, replay and exact input bytes.
This is distinct same-family AI analytic review, not external human
review, different-family grade approval or formal verification.
I did not author the theorem or checker.

## 1. The complete operator inequality

I independently expanded equation (5) of
`overlap/local_scalar_monotonicity.md`. Substituting
`D+M=(1+M)-(1-D)` on both sides of the quadratic product leaves

\[
 \operatorname{Re}(1-D)
 -(1-D)^\dagger(1+M)^{-1}(1-D).
\]

The half-overlap circle identity converts the first term into
`(1-D)^dagger(1-D)`, giving exactly (5). No scalar profile passes
through the nonlocal operator. Congruence by the full inverse
gives (6) with its displayed order, without a normality assumption
for `D+M`.

The real scalar multiplication retains charge compatibility and
the inherited Majorana reality. Along the homotopy replacing `D`
by the identity, a strictly positive profile keeps the Hermitian
part strictly positive. Hence the real Pfaffian cannot change
sign; the endpoint value is the positive product in (7).
The logarithmic derivative is therefore real. Taking its real
part permits the Hermitian inverse inequality inside the trace.
Each marked site contributes all twelve original coordinates;
the Majorana one-half factor gives precisely six in (8).

Integration along the nonnegative additive increment proves (2).
Adding a common positive scalar and then taking it to zero proves
the undivided inequality at zero-mode backgrounds. It does not
divide by their vanishing Pfaffians.

## 2. Physical normalization and all source factors

I read and independently verified the exact Git bytes of the
original local spurion law, blob
`f147a4b3a61fe622be2d04e432dcf75577bb3149`, and spectral mass theorem,
blob `a810a09999f758d7e4cd4db668409fff03e6bf27`, at the input main.

For `0<=m<1`, the physical matrix is exactly
`m+sqrt(1-m) D sqrt(1-m)`. Substitution of `M=m/(1-m)` gives
(10) in the correct noncommuting order. Pfaffian congruence uses
the determinant of the full scaling matrix. With twelve
coordinates per site this determinant is

\[
 \prod_y(1+M_y)^{-6}.
\]

Thus the additive comparison cancels the normalization factors
exactly and proves physical vacuum monotonicity for arbitrary
ordered local profiles, not just homogeneous masses.

The raw physical integration variable equals `(1+M)^(1/2)` times
the additive integration variable. Its Grassmann measure therefore
contributes the inverse determinant, whereas the source row
contributes `(1+M)^(1/2)`. Both directions and powers in (12)
are correct. Equation (13) reproduces the original doubled-field
source identity, including the negative pair contact and the
additional `(1-m)^(-1/2)` source scaling. These factors cannot be
discarded when differentiating the physical mass.

At a site with mass one, those source changes of variables are
not used. For any two ordered profiles in the closed interval,
multiplying both by `1-epsilon` preserves their order and puts
them strictly below one. The original matrix and its Pfaffian
are continuous as epsilon decreases to zero. This proves the
vacuum endpoint statement without assigning a value to a
singular source substitution.

## 3. Gauge integration and acceptance boundary

The gauge weight is unchanged and nonnegative, so the pointwise
vacuum inequalities pass to its original integral and to any
declared measurable subset. Strict positivity of the complete
massless partition is a separate imported result; it is not
asserted for every measurable subset or every gauge configuration.

I executed

    python3 -I -B n1/research/joint65_20261211/overlap/check_local_scalar_monotonicity.py

The final replay passed 205 exact assertions on complete
36-coordinate charge-compatible fixtures and the complete
72-coordinate doubled source block. The exact principal-minor
checks test the inverse inequality; full Pfaffian prefactors
and covariance matrices test every Gaussian source coefficient.
The negative controls detect reversed product order, a one-sided
physical mass formula, omitted source scaling and omitted contact.
Such fixtures do not replace the actual gauge operator in the
analytic theorem and do not evaluate the interacting gauge integral.

This theorem gives a lower additive comparison and monotonicity
of the original physical vacuum normalizer. It gives no upper
bound for general physical source coefficients, no claim that
those coefficients are positive, and no transfer of additive
coefficient positivity through a mass-dependent normalization.
Physical scaling prices, the massless source ratio and continuum
obligations remain. Both canonical totals and existing grades
are unchanged: Wilson `1502/25`, adjoint overlap `287/5`.
