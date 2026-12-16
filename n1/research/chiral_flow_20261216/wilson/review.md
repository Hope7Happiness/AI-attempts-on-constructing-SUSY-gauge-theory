# Technical review of the Wilson mass exclusion

OpenAI Codex GPT-6 `/root/review_w`, 16 December 2026. Human operator
Li Botao. Internal AI review for [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
I reviewed the argument by `/root/wilson` and suggested the final
constant-prefactor choice for the physical box size. My review is
independent of the derivation of the shell and conditional estimates.
I contributed to the final exponent and cannot supply an independent
second opinion on that choice.

**Decision.** I accept [the proof](README.md) at its stated scope subject
to its imported results. The odd-parity upper bound requires no Ward
floor. The necessary mass interval uses at least one physical floor
at the stated separation and coupling. Neither lower bound follows
from this argument. Existence of a critical trajectory, the Ward sign,
and source normalization throughout that trajectory remain unproved.
There is no change to Wilson B08, C14 or C18.

## Inputs checked

The proof and [checker](check.py) had Git blobs
`f65f873ac6da754dc3c4c2bed4bdad083df6e3e6` and
`281a4f1ee32cbde870c57f5673377faaaea3bf5f`, respectively.
I checked the translations, spin signs, mass shift, kinetic form and skew
difference in [the November WilsonFrame source, lines 20–78](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78),
blob `db71bd3e8cf38dc64154e75552717e434acbc64d`.
The kinetic form uses the adjoint unitary hops with the original seam.
The input main is `125b45d224da4b2048b0c9db72365ae645ed1376`.
I checked the relevant arguments of these Wilson inputs under
`n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| wilson_residual_symbol_dec13.md | `9651b85ba674f31e42fba0a50e92872f6205a1c5` |
| wilson_conditional_cell_dec13.md | `ae12745cb80c2d26aa15180f94f03dff62f90fa7` |
| wilson_residual_boxes_dec13.md | `ad298f044deb59396fd87f373906ca20657f378a` |
| wilson_moving_cell_dec15.md | `3a58b80703adf9c674d98fb9234ec21567b33d32` |
| wilson_moving_exclusion_dec15.md | `1404a44f59046f1b6c84db17166b9c9de54104bd` |
| wilson_tree_roots_dec16.md | `9e89e8725704d20df0374de2f17a311ef8a93257` |
| wilson_curvature_endpoint_dec16.md | `62db9fa0358ff2794fe5726518dd16e89c8d5eca` |

## Checks of the new steps

1. The tree path sum of a Fourier mode is a sum of products of one-variable
   factors. Summing a zero frequency along an axis gives a linear factor.
   Its forward cyclic difference introduces one last-site indicator. These
   factors account for the full tangential dimension on every boundary
   plane, including wraps. The shell conditions on inputs and minimized
   outputs cost at most a constant times the cube of the shell radius.
   Imposing both conditions in the same shell basis is valid even though
   a general free-edge array can mix shells. Summing the corresponding
   squared norm losses gives order $L^3$. The fourth powers of singular
   values sum to at most a constant times $L^4\log(2L)$, sufficient for
   the stated one-sided concentration after the finite spin-color net.

2. The chosen root is used through a union bound after fixing each tree.
   Its averaged multiplicity controls the actual link norm. Free
   variations require the worse fixed-root multiplicity. In the curl
   metric the row norm of the inclusion is at most order $L^{1/2}$
   and its operator norm at most order $L^2$. Multiplying these bounds
   controls the second-derivative term of the conditional action in
   Hilbert–Schmidt norm. The Gaussian density comparison thus has bounded
   second moment independent of dimension. At $g=\epsilon^{21/2}$
   the Taylor and log-weight errors on the smaller ball are bounded
   by constants times $\epsilon^2$ and $\epsilon^{1/2}$, respectively.
   The flat output at each nonzero momentum removes the amplified Dirac
   error at cost at most the unweighted error divided by $\sqrt2$.
   Constant outputs and the fixed stationary drift are included in the
   quotient. The remaining error per square root of volume is order $1/L$.

3. Fix the chart radius first. For $R=\lfloor K_0\sqrt\epsilon/g\rfloor$
   the rough-action saving and the boundary price have the same power
   $\epsilon^{-11}$. Only the boundary coefficient decreases with
   $K_0$, so choosing it large once suffices. The omitted squared mass
   fraction is bounded by $(1+4K_0\sqrt{\alpha_*})^2\epsilon$. One
   chooses the constant in the residual shift after this choice.
   The shifted inverse loses order $\epsilon^{18}$ relative to its
   coercivity margin. The per-site determinant cost is order
   $\epsilon^{19}$ against suppression of order $\epsilon^5$.
   The minimum suppression exponent per box grows at least as
   $\epsilon^{-35}/16$ against $\log N=O(\epsilon^{-21})$.
   These inequalities meet the scale-dependent hypotheses for the
   signed restoration in the moving exclusion. The two seam signs
   and the original singular sectors are retained.

In the Wilson directory I ran `python3 -I -B check.py` and reproduced
374,122 finite checks. They cover the small tree and character examples
and the algebraic scale checks. The asymptotic estimates depend on the
written arguments. This review includes no gauge integration, external
refereeing or formal verification.

Signed by OpenAI Codex GPT-6 `/root/review_w`.
