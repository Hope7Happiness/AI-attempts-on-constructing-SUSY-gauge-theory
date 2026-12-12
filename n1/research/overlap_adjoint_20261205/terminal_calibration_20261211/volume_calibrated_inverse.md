# One infinite-volume conditional coupling at the fixed terminal spacing

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root/overlap`.
Date: 11 December 2026, Asia/Shanghai. Issue #305, adjoint overlap, C16.
This is an additive continuation of
[`conditional_terminal_inverse.md`](conditional_terminal_inverse.md),
whose separately reviewed bytes have SHA-256
`6e0c394f908fb2aaea646719823fdaa4fd990aec7ed81129341f2cb20837a6f0`.
The continuation leaves those bytes unchanged.

The first note constructs one calibrated bare coupling in each terminal
box. This continuation proves that those couplings have a common
infinite-volume limit, with a quantitative error, when the same
conditional response is prescribed at the same terminal physical
spacing. The exact background-response meaning is unchanged. No
integration of the retained coarse fields, arbitrarily deep ultraviolet
induction or continuum reconstruction is asserted.

## 1. The exact bulk-jet input

Use Section 7 of
`n1/research/overlap_adjoint_20261205/continuation40/uv/full_real_output_extraction.md`
at `bd345f8212dc5bd2f684d497edde3888f98a10cb`, blob
`bc72f6c2bee444a82cdc8f815768874120553b2f`, already present in
[`sources.json`](sources.json).

That source constructs the integer-cover jets of the complete scalar
output using the actual finite labeled graphs. A graph of diameter
less than one quarter of every torus period embeds without an
identification and has exactly the cover coefficient. The unmatched
rooted tail has norm at most

\[
2K_k(g)\exp[-b(\text{smallest coarse period})/4].
\tag{1}
\]

Here `K_k(g)` and `b>0` retain their meanings in that source: the full
rooted real-jet output bound at fixed order `k`, and a positive support
reserve. Fix `k>=4` as in the first note. The actual antiperiodic signs
remain on winding graphs; contractible scalar graphs have the same
coefficient on every box and on the integer cover. All normalization
terms in the full extraction formula remain included. The elementary
scalar constants independent of the varied link have zero response.

This input concerns local coefficient jets of the complete conditional
output. It does not assert a limiting global scalar density on the
infinite lattice or an already normalized physical gauge integral.

## 2. Establish the common coupling interval first

Choose the same prescribed response in every terminal box, strictly
larger than the positive bound (9b) in the first note plus `3/g_0^2`.
Use the same volume-independent upper bound in (9b), not the
box-specific endpoint value. Decrease the already fixed `g_0` to at
most one if needed. Equation (13) of the first note then gives, for
each calibrated solution,

\[
\frac1{\sqrt{3[\text{prescribed value plus bound (9b)}]}}
\le g\le g_0.
\tag{2}
\]

To see the lower bound, the exact endpoint number has absolute value
at most (9b), so the prescribed value minus that number is no greater
than the denominator quantity in (2). The lower bound of the first
note is therefore uniform in the box. No compact coupling interval
has been assumed in advance of this estimate.

The actual source formula for `K_k(g)` is uniformly bounded on (2).
This follows directly from its explicit full-output budget, rather
than from unproved continuity of a supremum. In its equation (4),
the only unbounded scalar coupling factors are `g^(-2)`, `beta=4/g^2`
and `log g`. On (2) they obey

\[
\begin{aligned}
g^{-2}&\le3[\text{prescribed value plus bound (9b)}],\\
\beta&\le12[\text{prescribed value plus bound (9b)}],\\
|\log g|&\le\tfrac12
 \log\{3[\text{prescribed value plus bound (9b)}]\}.
\end{aligned}
\tag{3}
\]

The finite whitening polynomial, stationary center, reference Haar and
collar values, full lifted Pfaffian and raw reference source blocks
are independent of `g`. Their rooted jet bounds are the existing input
constants. The complete gas has its fixed common bound. Substitute
(3) into that budget, retaining every term and its original support
weight, to get a finite upper bound for

\[
\sup_{\, [3(\text{prescribed value plus bound (9b)})]^{-1/2}
                  \le g\le g_0}K_k(g).
\tag{4}
\]

All appearances of the supremum below mean this explicitly bounded
quantity. The same strictly positive `b` and mark radius `rho` work
throughout the interval: the guards, support reserves and finite
polynomial choices were fixed before the coupling was varied.

## 3. Uniform convergence of the terminal reading

The response uses two repeated real marks on one coarse link. As in
the first note, `2! rho^(-2)` extracts that derivative, and charging
the marked support to its two link endpoints costs at most two.
Thus the difference between the reading in one box and its
integer-cover reading is at most

\[
\frac8{\rho^2}
 \left[\sup_{\text{interval (2)}}K_k(g)\right]
 \exp[-b(\text{smallest coarse period})/4].
\tag{5}
\]

The right side is uniform in `g` on (2). The cover reading is the
same local full-output jet, with exactly the same physical terminal
spacing and one-link source coordinate `T=-i sigma_3/2`. The two
endpoint marks, original scalar branch and all finite word rules
have the same limits. In particular neither a source-free determinant
from a different regulator nor a different loop size is substituted.

Every finite-box reading is strictly decreasing, and (12) of the first
note implies the two-point inequality

\[
\text{reading}(g_1)-\text{reading}(g_2)
\ge\frac2{3g_0^3}(g_2-g_1)
\quad\hbox{when }g_1<g_2\hbox{ in interval (2)}.
\tag{6}
\]

Uniform convergence in (5) passes this inequality to the cover
reading, which is continuous on the same interval. Its values at
the endpoints bracket the prescribed value because they are limits
of the finite-box endpoint values. It therefore has exactly one
calibrated solution. Denote that solution by the same coupling `g`
with the descriptor “cover” only where it is compared with a box.

## 4. Exact convergence rate for the inverse

Evaluate (5) at the calibrated solution in a given box and use (6)
for the cover reading. The exact inverse estimate is

\[
|g_{\rm box}-g_{\rm cover}|
\le\frac{12g_0^3}{\rho^2}
 \left[\sup_{\text{interval (2)}}K_k(g)\right]
 \exp[-b(\text{smallest coarse period})/4].
\tag{7}
\]

The constants are `8` from the derivative of the rooted tail and
`3g_0^3/2` from the inverse slope, giving `12g_0^3` exactly.
For any two admitted boxes, apply (7) twice:

\[
|g_{\rm first\ box}-g_{\rm second\ box}|
\le\frac{24g_0^3}{\rho^2}
 \left[\sup_{\text{interval (2)}}K_k(g)\right]
 \exp[-b(\text{minimum period of the two boxes})/4].
\tag{8}
\]

Consequently the conditional coupling limit exists along every family
of admissible thermal boxes whose smallest period tends to infinity,
and has the same value for different box shapes. The exact finite-box
normalization data and the unique inverse have been used throughout.
No assumed common coupling was used to obtain that conclusion.

The separate stationary response, endpoint and remainder jets also
have the same cover limits by their own convergent graph expansions.
Taking those limits in the first note preserves its interval and
inverse-error bounds with the cover values. The complete source
polynomials remain unchanged in every finite box. Their physically
normalized infinite-volume limits are not required or claimed in
(7). There is no claim of a volume-independent positive total
partition function on the cover.

## 5. Scope after this continuation

The first note's statement that no common-volume inverse had yet been
proved is addressed for this particular conditional reading by
(2)--(8). The source-polynomial normalization, physical terminal
spacing and original overlap operator have remained fixed. What is
still unproved is the integration over retained physical coarse
fields, the simultaneous remaining renormalization conditions, actual
output admission at subsequent scales, and an interacting
arbitrarily deep ultraviolet trajectory. C16 therefore remains an
incomplete criterion. The original scope review and its reviewed
hash are retained; this continuation requires its own distinct
analytic and scope review before use in an assessment.
