# Distinct internal review of the conditional volume inverse

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/acceptance_audit`. Date: 11 December 2026, Asia/Shanghai.
This is an internal AI analytic and scope review, not external human
refereeing or formal verification. The reviewer did not author
`volume_calibrated_inverse.md`. The reviewer's earlier contribution to
the classical lemma in the separate first note is disclosed there and
has the distinct Section 2 review preserved in
`independent_classical_review.md`.

## Exact reviewed objects

The reviewed continuation is `volume_calibrated_inverse.md`, SHA-256
`0bdc5f6163c2c70f24b63433bad44ea4b40ab48b2280d3ea3c446574672c0d65`.
The first note remains byte-for-byte unchanged at SHA-256
`6e0c394f908fb2aaea646719823fdaa4fd990aec7ed81129341f2cb20837a6f0`.

The graph input was read directly from Section 7 of
`full_real_output_extraction.md` at commit
`bd345f8212dc5bd2f684d497edde3888f98a10cb`, Git blob
`bc72f6c2bee444a82cdc8f815768874120553b2f`. Its full rooted budget,
equation (4), and its scalar reference factors, equation (2), were
also checked. That exact source is one of the six independently
hash-verified inputs recorded by the earlier review.

## 1. The local cover comparison is actually supplied

The pinned source resolves stationary inverses and finite matrix
functions into convergent finite labeled graphs. Its graphs include
their entire declared connected support, the hard fiber, forest,
normalized Haar law, physical collar, Gaussian splitting, original
thermal signs and logarithm. A graph with diameter below one quarter
of every coarse period has the same coefficient on the torus and
integer cover. Its explicitly supplied unmatched rooted tail is

\[
2K_k(g)\exp[-b(\text{smallest coarse period})/4].
\]

Here the source's `K_k(g)` bounds the complete output, including its
scalar reference. The continuation therefore does not infer a cover
limit merely from a volume-uniform norm. It uses the additional exact
coefficient agreement for every graph below the diameter threshold.
Contractible scalar graphs have canceling antiperiodic signs; winding
signs remain in the bounded unmatched tail. Fixed order `k>=4` includes
the two marks needed here.

The comparison is for a local jet of the conditional density. No
infinite-volume total scalar density, globally normalized cover
partition function, or integration over retained physical coarse
fields is implied by this graph statement.

## 2. The common compact coupling interval is not assumed

Write the target and the positive endpoint bound in full, as in the
continuation. The earlier inverse estimate is

\[
g^2\ge
\frac1{3[\text{prescribed value minus the actual endpoint}]}.
\]

Because the endpoint's absolute value is at most the uniform positive
bound (9b), it follows, with the correct direction of inequality, that

\[
g^2\ge
\frac1{3[\text{prescribed value plus bound (9b)}]}.
\]

The common target is strictly larger than bound (9b) plus `3/g_0^2`.
Each finite-box solution already exists below the same `g_0` by the
first note. Consequently every solution lies in the displayed common
closed interval before any supremum over that interval is used.

After reducing `g_0` to at most one, the source's explicit full-output
budget gives exactly

\[
\begin{aligned}
g^{-2}&\le3[\text{prescribed value plus bound (9b)}],\\
\beta&\le12[\text{prescribed value plus bound (9b)}],\\
|\log g|&\le\frac12
\log\{3[\text{prescribed value plus bound (9b)}]\}.
\end{aligned}
\]

The target threshold makes the logarithm on the right positive.
The other reference terms are the stationary, Haar, collar, lifted
Pfaffian, source and fixed finite-whitening terms of the source.
Their existing rooted real-jet bounds, together with the complete-gas
bound, are uniform on this coupling interval. The same fixed guard
choices, finite polynomial choices, support reserve and mark radius
are used throughout. Thus the asserted finite supremum of `K_k(g)`
comes from its actual budget rather than a continuity assumption on
an unspecified family of constants.

## 3. The derivative and inverse constants are correct

The graph tail is a norm on normalized real Taylor coefficients.
Extracting two repeated marks costs `2! rho^(-2)`. The marked support
may be charged to the two endpoint coarse cells of the varied link,
costing at most a factor two. Therefore the local response difference
is bounded by

\[
2\cdot2!\cdot2\,\rho^{-2}
\left[\sup_{\text{interval (2)}}K_k(g)\right]
\exp[-b(\text{smallest coarse period})/4]
=\frac8{\rho^2}
\left[\sup_{\text{interval (2)}}K_k(g)\right]
\exp[-b(\text{smallest coarse period})/4].
\]

The first note gives a derivative at most `-2/(3g^3)`. Integrating
between two couplings in the common interval gives the uniform
inverse slope `2/(3g_0^3)`, without any need to differentiate a
limiting infinite-volume function. The resulting constants are

\[
\frac8{\rho^2}\frac{3g_0^3}{2}
=\frac{12g_0^3}{\rho^2},
\qquad
2\frac{12g_0^3}{\rho^2}
=\frac{24g_0^3}{\rho^2}.
\]

These are the continuation's box-to-cover and two-box constants.
The latter uses the smaller minimum period of the two boxes, which
is a valid upper bound for each of their exponential tails.

## 4. Existence and uniqueness survive the cover limit

The tail estimate is uniform on the closed coupling interval, so
the cover response is a uniform limit of continuous finite-box
responses. It is therefore continuous. The two-point decreasing
inequality passes to that limit and makes it strictly decreasing.
Every finite-box root is in the common interval. Hence its two
endpoint responses bracket the target; their limits still bracket
it. This proves existence and uniqueness of the cover root.

Evaluating the uniform response estimate at a finite-box root and
applying the limiting two-point inequality proves equation (7) of
the continuation directly. No premise that the finite-box roots
already converge is used. The displayed bound proves that convergence
along every admitted family whose smallest period tends to infinity,
and identifies the same limit for different box shapes.

The terminal spacing, original source normalization, single-link
coordinate `T=-i sigma_3/2`, and conditional scalar coefficient stay
fixed. In particular the global top-monomial description of that
coefficient in the first note is not promoted to a local physical
observable with an independently proved infinite-volume expectation.
The result remains a local response of the complete conditional
output.

## Reproduction and acceptance

The reviewer independently ran `check_volume_inverse.py`. It passed
all 367 exact rational assertions. Its SHA-256 is
`121571bb33962e57bfa610a49d2f27129bccaf803377ae30f1640dbf1911db2e`.
Those tests control the arithmetic factors and representative exact
inverse inequalities. They do not numerically verify the analytic
graph theorem, the compact physical integral, or any continuum limit.

The continuation is accepted at its stated scope: there is a unique
infinite-volume **conditional** coupling selected by this fixed
terminal response, with the displayed exponential finite-box error.
It removes the first note's open common-volume issue for this one
datum. It does not solve the simultaneous relevant and marginal
conditions, establish output reentry, iterate to arbitrary ultraviolet
depth, or integrate the retained physical fields.

Together with the first note and its separate reviews, this supports
the proposed existing default partial C16 grade. It does not support
C16 completion or new credit for a different gate. No ledger or
assessment is changed by this review.
