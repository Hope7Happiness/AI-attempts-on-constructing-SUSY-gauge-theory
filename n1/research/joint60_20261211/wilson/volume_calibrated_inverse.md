# One Wilson conditional coupling in the volume limit

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`.
Date: 11 December 2026, Asia/Shanghai. Route: `wilson_majorana`.
Existing tasks: #134 and the coupling-response task #140.
Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Unchanged milestone: C16. This continuation resolves the open
common-volume inverse in Section 5 of
[conditional_terminal_inverse.md](conditional_terminal_inverse.md).
It leaves that reviewed proof and its finite-box constants unchanged.

## 1. The same conditional response and a common coupling interval

Keep the normalized 81-path soft kernel, all 244 independent fine links
and 80 forest Haar variables per coarse cell, the full adjoint
Wilson–Majorana field, bare mass zero and temporal antiperiodic boundary
condition. Fix the terminal physical spacing and prescribed one-link
response before selecting the coupling. The generator remains
`T=-i sigma_3/2`; every coarse period is at least nine. The scalar
coefficient, Hessian, Haar density, lifted Pfaffian, retained polynomial
and original sources remain those of the first note. The gauge marginal
obtained by integrating the retained fields is a different coefficient.

The first note proves for its response (6)

\[
\partial_g(\text{response (6)})\le-\frac{729}{3277g^3}.
\tag{1}
\]

Its endpoint is bounded in absolute value by its explicit positive
bound (9). Below, “bound (9)” always means that number. First intersect
the positive coarse radii and support reserves of the first note and
the cover theorem in Section 2. Use the resulting `rho` in the first
note's bound (9), remainder (10) and coupling condition (11). Reduce
`g_0` to meet that condition and both original first-step domains.
All these choices precede the target, coupling and volume choices.

Require the same prescribed response in every box to obey

\[
\text{prescribed response}>\text{bound (9)}+\frac{3}{2g_0^2}.
\tag{2}
\]

The first note gives exactly one coupling in each box. Its equation
(13), using the absolute endpoint bound with the correct inequality
direction, puts every solution in

\[
\sqrt{\frac{729}
{6554[\text{prescribed response}+\text{bound (9)}]}}
\ \le g\le g_0\le\frac14.
\tag{3}
\]

Thus the common compact coupling interval is established before
the volume comparison and the inverse limit.

## 2. Exact matching of the full small graphs

Use the existing Wilson theorem
`stage40_connected_20261124/extraction/cover_templates_and_bulk_jets.md`,
Sections 1–2, and its distinct `cover_templates_review.md`, at the
input commit. It concerns the same complete original first-step
integral. The new zero-coupling stationary factorization is an exact
identity for that integral, so the older guarded-staircase
representation can establish the spatial dependence of its output.

The applicable full-output budget is equation (23) of
`complete_reference_budget.md`, the guarded local-staircase branch.
Its joint compact norm comes from
`complete_coarse_analytic_first_step.md` and the finite-collar Gaussian
theorem. The alternative stationary-Hessian budget (19) is not used.
There is one Gaussian determinant and one Haar contribution, in the
positions declared by the exact guarded identity.

The cover theorem retains full finite matrix powers and their
declared boxes, stationary coefficient trees, compact and forest Haar
integrations, normalized finite Gaussian marginals, the complete
constant covariance-tail series and the connected logarithm. The
active Gaussian inverse depends on the entire finite collar union.
Contractible scalar paths have canceling temporal spin signs;
winding paths retain theirs and are included in the tail.

A rooted graph whose entire lifted diameter is less than one quarter
of the smallest coarse period has exactly the same coefficient on
the torus and integer cover. All other graphs, including wrapping
polynomial boxes and active collars, retain their unquotiented support
price. Matching small graphs and estimating both unmatched tails gives

\[
2K(g)\exp[-b(\text{smallest coarse period})/4].
\tag{4}
\]

Here `K(g)` and `b>0` retain their definitions in the cover theorem.
Choose `b` below the common proved reserves so that `K(g)` can be
the explicit `epsilon_full,E(g)` of reference-budget equation (23).
Equality of finite graph coefficients is used in addition to their
uniform bound; a volume-uniform norm alone would not imply (4).

The scalar reading selects a coefficient after these full identities
are proved. All sources and saturation sectors stay in the output.
No global infinite-volume density or total partition function is
asserted on the cover.

## 3. An explicit uniform bound for the entire output

The guarded source budget is

\[
\begin{aligned}
k(g)={}&732\log g-610\log2-122\log\pi-6\log3
             +16g^{-2}-4\log Z(4/g^2),\\
K(g)={}&e^{4a_{\rm ext}}|k(g)|\\
&+81\left[\epsilon_{\rm guarded}(g)
 +\frac{C_{\rm comp}\,472716e^{26244a}}{g^2}
 +\frac12L_E+\frac12C_{\rm comp}L_f+C_\chi\right].
\end{aligned}
\tag{5}
\]

All symbols in (5) retain the source definitions. The support
exponents `a,a_ext` are not the terminal physical spacing. The
fine-to-coarse root cost is the displayed 81. Haar density and
stationary quadratic difference lie inside `epsilon_guarded`, so
a second `C_J` is not added. The retained Gaussian is bounded by
`C_chi`, and the original sources stay in the guarded gas. The
established common-domain bound is `epsilon_guarded(g)<=sigma/2`.

For the normalized SU(2) Haar integral, the positive even series gives
`Z(t)>=1` at `t>=0`; the integrand is at most `exp(t)`. Consequently

\[
\begin{aligned}
0&\le16g^{-2}-4\log Z(4/g^2)\le16g^{-2},\\
g^{-2}&\le\frac{6554}{729}
 [\text{prescribed response}+\text{bound (9)}],\\
|\log g|&\le\frac12\log\left\{
\frac{6554}{729}[\text{prescribed response}+\text{bound (9)}]
\right\}.
\end{aligned}
\tag{6}
\]

The logarithm's argument exceeds one by (2). Substitution gives
an actual finite bound, rather than an assumed bounded supremum:

\[
\begin{aligned}
\sup_{\text{interval (3)}}K(g)\le{}&e^{4a_{\rm ext}}\left[
366\log\left\{\frac{6554}{729}
 [\text{prescribed response}+\text{bound (9)}]\right\}
+610\log2+122\log\pi+6\log3\right.\\
&\left.\hspace{15mm}+\frac{104864}{729}
 [\text{prescribed response}+\text{bound (9)}]\right]\\
&+81\left[\frac\sigma2+
\frac{6554\cdot472716}{729}C_{\rm comp}e^{26244a}
 [\text{prescribed response}+\text{bound (9)}]
+\frac12L_E+\frac12C_{\rm comp}L_f+C_\chi\right].
\end{aligned}
\tag{7}
\]

All root, inverse, collar, support and source-radius constants were
fixed before varying `g`. This retains the exact normalizer and
every scalar reference term; no extensive determinant or
exterior-volume factor is hidden in the bound.

## 4. Uniform convergence of the response and inverse

Two repeated marks on the same coarse link cost `2! rho^(-2)`;
its two endpoint roots cost at most two. Applying these to (4) gives
the response difference between a box and the cover:

\[
\frac8{\rho^2}\left[\sup_{\text{interval (3)}}K(g)\right]
\exp[-b(\text{smallest coarse period})/4].
\tag{8}
\]

No displacement moment is taken. The additional reserve reduction
to an exponent with denominator eight is unnecessary. Equation (8)
is uniform throughout the previously proved coupling interval.

For `g_1<g_2` in that interval, integrating (1) proves

\[
\text{response}(g_1)-\text{response}(g_2)
\ge\frac{729}{3277g_0^3}(g_2-g_1).
\tag{9}
\]

Uniform convergence passes (9) to the cover. Its response is
continuous as a uniform limit of continuous finite-box responses.
Each finite-box root lies in (3), so the endpoint readings bracket
the target; their limits do too. Existence and uniqueness of the
cover root follow. No derivative of a limiting function is assumed.

Use the existing coupling notation with `box` and `cover` subscripts
to distinguish the solutions. Evaluate (8) at the box solution and
apply (9) on the cover:

\[
\boxed{|g_{\rm box}-g_{\rm cover}|
\le\frac{26216}{729}\frac{g_0^3}{\rho^2}
\left[\sup_{\text{interval (3)}}K(g)\right]
\exp[-b(\text{smallest coarse period})/4].}
\tag{10}
\]

The coefficient is exactly `8*3277/729=26216/729`. Applying (10)
twice proves

\[
\boxed{|g_{\rm first\ box}-g_{\rm second\ box}|
\le\frac{52432}{729}\frac{g_0^3}{\rho^2}
\left[\sup_{\text{interval (3)}}K(g)\right]
\exp[-b(\text{minimum period of the two boxes})/4].}
\tag{11}
\]

Every admitted family of thermal boxes whose periods all tend to
infinity therefore gives the same limit, including different aspect
ratios. The physical terminal spacing, prescribed scalar datum,
Wilson soft kernel and full source normalization remain fixed.
The limiting coupling is strictly positive by (3).

## 5. Scope and next estimate

This resolves the first note's open common-volume conditional
inverse, using the actual compact integral, its rough configurations
and complete lifted Majorana scalar. The overlap hard-fiber
curvature constant is not imported. The new result combines the
separately reviewed Wilson cover comparison with the calibrated
strict inverse and its correct guarded reference budget.

Physical retained-coarse integration, simultaneous mass and
wavefunction calibration, next-step input admission and arbitrary
ultraviolet depth remain unproved. Bare Wilson mass zero has not
been identified with the interacting critical mass. C16 remains
partial; this continuation adds no default score and does not
establish either requested score of 65.

The exact checker tests immutable source hashes, rational constants,
inverse inequalities and finite comparison controls. These checks
do not evaluate an interacting gauge integral or formally verify
the analytic cover theorem. Separate internal AI review is recorded
in the companion review file.
