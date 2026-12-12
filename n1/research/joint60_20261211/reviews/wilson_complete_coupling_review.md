# Analytic review of the complete Wilson coupling estimate and terminal inverse

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
internal agent `/root/overlap`. Date: 11 December 2026,
Asia/Shanghai. Physical input main:
`30547abd7e244914dc7db866fa854e93794b83bb`.
The assembled coupling theorem is authored by `/root/majorana`;
the terminal endpoint and inverse are authored by `/root`.
These are separately attributed agents of the same model family.
This is an internal analytic review, not human refereeing,
different-model-family review, or formal verification.

**Verdict: pass for the complete first conditional Wilson block and
the stated single-parameter terminal inverse.** The final assembled
argument establishes its marked compact interface; it no longer
assumes that interface as an additional unproved premise. The result
supports consideration of the default partial C16 grade under the
unchanged criterion. It does not complete C16, prove output reentry,
or construct the physical continuum theory. This review changes no
ledger entry or score.

## 1. Reviewed versions and attribution boundaries

The reviewed files and exact SHA-256 digests are:

| File in `../wilson/` | SHA-256 |
| --- | --- |
| `uniform_even_coupling_remainder.md` | `73b11ace529f52a2bae749dbb0d8f932d7a9df730a7b276883f83a516ba18fe7` |
| `conditional_terminal_inverse.md` | `54d5cf85540df973cfc5cc72ae92e67cc67457dcc4070ef679b6922e488550b2` |
| `guarded_rough_kernel_coefficients.md` | `40768f4f59bb560873f615c147f2cd70c979c15bf059684b662570f448cf1ee3` |
| `su2_kernel_coupling_derivatives.md` | `c467cbd16bc5c6aaec126dc7f35fc0cdd015f5df84210985b0aceefd3fabc178` |

The coupling theorem's Git blob is
`58614ec642ace1f59d6bd6169097aaaec95d3503`; the inverse's is
`a144092d0e775d02d3e4663a1fd1b667d13b9374`.

I contributed to the bounded rough-coefficient/guard repair and
to the soft classical curvature argument. Those contributions are
disclosed in the packet. I do not count this review as independent
review of my own contributions. The rough-coefficient repair has
the separate review
[wilson_rough_coefficient_review.md](wilson_rough_coefficient_review.md)
by `/root/majorana`. The root agent separately checked the original
81-path geometry and its exact checker. My separate review here
covers the complete assembly around these inputs and Sections 2–5
of the terminal inverse. It includes direct examination of the
original Wilson sources rather than transfer of the overlap proof.

In particular I read the actual source statements at the input pin:

| Source | Git blob | Use in this review |
| --- | --- | --- |
| `stage35_followup_20261124/gauge/averaged_compact_block.md` | `6344e448e447f0f84770451e227539759b0bad19` | All 81 paths, normalized soft kernel, full Majorana completion |
| `stage35_followup_20261124/kernel_normalization/exact_normalization.md` | `f60db8b4414337a3043aaf3f4ee9b10dd9dce3ec` | Exact denominator, coordinate coefficient norms, quadratic normalization |
| `stage40_connected_20261124/compact/all_depth_stationary_mean.md` | `a61cdece1bd80c217f6f532f1fdc7458f3509e22` | Complete connected inverse and stationary contraction |
| `stage40_connected_20261124/compact/compact_cycle_homotopy.md` | `429570b79834236de30297935413da8b197e912a` | Actual denominator guards, contour, Haar Jacobian |
| `stage40_connected_20261124/compact/local_staircase_analytic_reference.md` | `8b432408a52c460d57f733db4fa836ff6bb4521e` | Independent-slot centering and full coefficient energy envelopes |
| `stage40_connected_20261124/compact/all_depth_guarded_action_matching.md` | `8f32c9255fc776bf007c4073af1d63a7a9aa94d2` | Labelled action identity and weak trace budgets |
| `stage40_connected_20261124/compact/uniform_interacting_compact_component.md` | `48ebb8f7a62e39833bffa066a3c3ae8a52c4f951` | One common support, cut, weak, source, forest and Gaussian system |
| `stage40_connected_20261124/compact/auxiliary_gaussian_extensions.md` | `ddf9d078ed2fd85d347b866565f87a2bb0586d5c` | Every auxiliary extension and exact outside-domain cancellation |
| `stage40_connected_20261124/quartic/majorana_forest_before_compact_integration.md` | `08960e226b35d863f765518642d6941dde22fb3e` | Complete fine degrees, source shift and second support grouping |
| `stage40_connected_20261124/quartic/all_depth_finite_covariance_core.md` | `4ff53e0572c4bc5f39ad5c64ae804ef281bba1ca` | Strong and weak precision, complete constant covariance remainder |
| `stage40_connected_20261124/extraction/complete_reference_budget.md` | `df080d3215284ae1e0144d6dcb069a76c1ad977f` | Exact determinant/Haar identity and endpoint budgets |
| `stage40_connected_20261124/extraction/coarse_composition_and_guard_support.md` | `91c38626dbba505a3e0db6879f51060a846e53a9` | Full stationary constants, attached roots and composition cost |

These paths are relative to `n1/research/`. The proof retains the
actual 244 free links, 732 real gauge coordinates and 80 independent
forest Haar variables per coarse cell. None of the overlap block's
240-link hard-fiber constants is used as a Wilson input.

## 2. Classical center and complete scalar/source identity

The kernel splitting uses the exact Haar denominator. Its classical
term is `4(a-f)`, and the complete prefactor is `a^(3/2)` together
with the full logarithmic normalizer difference. The latter is
retained with its correct sign. Its endpoint second derivative in
the kernel exponent is `+3(a^(-1)-1)/16`.

The center is the limit of the original stationary construction.
The complete connected inverse, not just endpoint decay, is supplied
by equations (11)–(16) of the stationary source. The inverse-difference
identity and its row/root product bounds control the limit in the
same coefficient algebra. The source contraction has constant at
most one quarter, so a difference of its fixed points is bounded
by four thirds of the corresponding uniform map difference.
The full constant stationary atoms are retained.

The local Taylor identities correctly remove the value and linear
term before division by `g^2`. The undifferentiated gas also removes
the extracted full quadratic exactly once. Its derivative is zero
because that quadratic is independent of the coupling. In the
guarded implementation the actual argument is the ordered product
`(U_*|_(g=0)) exp(i g phi dot sigma/2)`. It is not replaced by
addition in the old staircase coordinate. The exact relation
`H_v=B_v^T H_u B_v` and Haar invariance give the single determinant
and single Haar factor in the endpoint.

The full fine Majorana factor has the original negative quadratic
sign, the exact `3^(-6 V_c)` normalization, the scalar fine Pfaffian,
and both original source contractions. All spinor and color factors
remain. The lifted inverse is `L^(-1)` for
`L=D_W+Q^dagger Q`; a physical massless inverse is never inserted.
The central source polynomial stays inside the independent forest
Haar integral, which equals one only in the scalar body. Thus the
endpoint is not a chosen orbit value or a gauge marginal.

## 3. Why the limiting compact interface is established

The original action-matching source first defines `P_i,T_i,Q_i`
with independent displacement and coarse slots. Its centering
identity therefore remains available before a stationary map is
substituted. This is the correct place to take the classical limit.

If one argument of a denominator crosses the original outer guard
threshold, the actual contour source makes every nonforest argument
of that entire denominator undeformed. In
`Q_i=T_i(z,A,v)-T_i(0,0,v)`, the two fine-variable denominator
logarithms then cancel before the limit. Their classical square-root
terms cancel as well. The endpoint value and linear subtractions
remain in the small analytic chart. In the other guard branch the
complete independent-slot norm obeys `||a-1||<1/8`, so the scalar
normalizer bounds give uniform analytic convergence. These two
cases justify the same complete weak coefficient envelopes and
their rooted composition costs in equation (14a).

The strong positive comparisons pass to their finite nonnegative
classical atoms. Their envelopes are not differentiated at a zero
of the path average. Every actual rough kernel is kept as one
original smooth factor before a coupling derivative is taken.
The separately reviewed restoration costs are complete coefficient
bounds below two on both guard branches. Their incidence is charged
only to the fixed bad collar, with the stated
`4 v_col log(2)` per-cell exponential cost.

The first-step positive gauge reference is exactly the original
Wilson action and has no long physical tail. Its physical footprints
and guard neighborhoods admit a fixed collar. The infinite stationary
supports and the complete Gaussian covariance remainder remain
functional supports in the existing rooted norms. They are not
converted into a coupling-dependent physical cutoff or additional
rough integration coordinates. There is consequently no derivative
of the old integer `L(g)` in this first-step argument.

## 4. Smooth extensions and the two simultaneous coupling marks

The contour Jacobian requires three coordinate derivatives of its
guard to admit two coupling derivatives. The replacement guard has
that regularity and retains the original geometric supports and
denominator dichotomy. Its larger first-derivative budget is paid
by shrinking the complete stationary constant and the coarse radius
together.

The auxiliary cell partition is an exact factor plus its complement
on all 244 free links. The displayed derivative constants
`35/(6r)`, `385/(2r^2)` and `40880/(9r^3)` follow from the chain
rule. The partition and its derivatives retain the actual shell
charge. No hard moving boundary is differentiated.

The final proof also replaces every sharp auxiliary principal-domain
indicator, not only those of GOOD corrections. The extension is
applied at the Mayer-correction or complete-factor level on the
actual nonrough footprint. It equals one on the unexpanded physical
support and vanishes by `2r`. This covers the centered `Q_i`, rough
restoration and any source/Jacobian insertion requiring that domain.
The rough physical variables stay compact, and dummy Gaussian
variables are not inserted into a physical footprint. Identical
extensions are used for all coefficients, tags and terms of the
Gaussian-test expansion. Its outside-support cancellation therefore
holds together with both coupling derivatives. In particular no
false identity replacing a smooth multiple of a Mayer correction
by the exponential of a multiplied potential is used.

The same original constants are used for every Gaussian charge.
The actual weak sum costs at most `delta_0/16`; square completion
therefore leaves `15 delta_0/64` in the joint variables. The
active-density cost is at most `delta_0/192`, giving

\[
\frac{\delta_0/192}{15\delta_0/64}=\frac1{45},\qquad
\frac{45}{44}\frac{16}{15\delta_0}
=\frac{12}{11\delta_0}<\frac2{\delta_0}.
\]

Thus the moment calculation does not import an incompatible weak
precision from a different Gaussian theorem. A complete two-mark
coefficient has additional Gaussian degree at most six. The proof
combines repeated coordinate powers before its single tilted
moment, including two cubic factors on coincident coordinates.
The polynomial price and determinant price are then independent
of the total volume. The same weakened precision is used for
unmarked rare factors that share those coordinates.

Actual rough derivatives carry their original rare charge.
Equation (19) pays their negative coupling powers before the bad
component sum. The three exact moments in (20) and the two inverse
network sums in (21) control the marked locations. The local tensor,
cutoff, source and normalizer bounds are evaluated on the fixed
chosen radii. Hence `N_1,N_2` are constructed from primitive inputs,
not assumed derivatives of the unknown output.

The unmarked targets sum to at most `11 epsilon_P/32`. The two
commuting nilpotent marks retain their mixed product and ordinary
second derivative. The marked primitive reserve is at most
`35 epsilon_P/64`. The actual first overlap, complete Majorana
forest, second overlap and Gaussian logarithm estimates consequently
apply in the enlarged coefficient algebra. All integrations and
source-support regroupings occur in their prescribed order.

This proves the uniform second derivative bound for the complete
fine-rooted logarithm. Dominated convergence of this same marked
family proves continuity at zero; the exact sign change of the
Gaussian coordinates proves evenness. Integrating the second
derivative then gives the first derivative and quadratic remainder.
An unmarked inequality is not differentiated to obtain them.

## 5. Endpoint budget and terminal inverse

The endpoint in the inverse includes every term: the full gauge
Hessian determinant, stationary Haar Jacobian, soft-kernel
`a^(3/2)` prefactor and full fine Pfaffian. Their trace identities
have the correct signs and the Pfaffian factor one half. The
singular scalar powers of `g`, Gaussian constants and kernel
normalizations are independent of the coarse test link, so their
second link derivative is exactly zero.

The source's `L_g,C_J,C_comp,L_f` bound the classical-limit
stationary factors on the same reduced positive domain. For the
additional scalar, the exact estimate `||a-1||<=1/128` gives
`||log a||<=1/127`. Four kernels, 81 possible anchors and the
factor three halves give `486/127`, with the declared 6561-site
collar giving `exp(26244a)`. The source composition theorem retains
the attached stationary roots. Equation (9) is therefore an actual
volume-independent endpoint budget.

The final gas norm is fine rooted. Paying the factor 81, both
endpoint roots and the factorial of the second derivative gives
`324/rho^2`. It yields the two remainder prices in (10), with
coefficients 162 and 324. Using the separately checked classical
interval `[729/3277,1]`, the exact window and slope are

\[
g_0^4\le\frac{9\rho^2r_g^2}{13108\sigma},\qquad
\partial_g(\text{complete reading})
\le-\frac{729}{3277g^3}<0.
\]

The endpoint budget plus `3/(2g_0^2)` brackets the actual reading
for every admitted box. Its divergence at zero and strict slope
give the unique inverse after fixing the terminal physical spacing
and target. The interval (13) and both inverse errors follow without
approximating the scalar endpoint. Their exact coefficients are

\[
162\frac32=243,\qquad
162\frac94=\frac{729}{2},\qquad
\frac{729}{3277\cdot324}=\frac9{13108}.
\]

The selected reading is a coefficient of the complete conditional
output, realized by the oriented retained top insertion. Normalizing
by the original physical partition leaves this link derivative
unchanged. This does not substitute an integrated gauge marginal
for that coefficient. The fixed bare mass remains zero; no critical
mass or second normalization condition is asserted.

## 6. Executed checks and acceptance boundary

I independently replayed the four supplied exact checkers after
reading the arguments:

| Checker | Passing exact assertions |
| --- | ---: |
| `check_su2_kernel_coupling.py` | 35 |
| `check_guarded_rough_kernel.py` | 29 |
| `check_marked_assembly_arithmetic.py` | 18 |
| `check_terminal_calibration.py` | 1365 |
| Total | 1447 |

These checks verify finite arithmetic, normalization and combinatorial
controls. They do not numerically evaluate the physical Haar integral
or establish the analytic theorem by themselves. The analytic review
above supplies the separate scope decision.

The accepted new result calibrates one actual scalar gauge coordinate
after one complete block with a controlled nonperturbative remainder.
The constants and threshold are uniform over admitted boxes; this
packet does not prove a common volume limit of the calibrated Wilson
couplings. It also leaves the remaining physical coarse integration,
simultaneous mass and wavefunction conditions, actual output-to-input
inclusion, arbitrary ultraviolet depth and continuum supersymmetry
open. Under those explicit boundaries, the new supplier merits a
separate default-partial C16 assessment, with no criterion change or
nondefault grade implied by this review.
