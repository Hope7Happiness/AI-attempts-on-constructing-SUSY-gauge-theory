# Thermal Gram Cauchy-Schwarz, Trial-Vector Projection, and Joint Loewner Sandwich

**Input and scope.** This note accompanies [`ThermalGramCauchy.lean`](ThermalGramCauchy.lean)
and kernel-checks the denominator-free algebraic and Hilbert-space inequalities
used in the Wilson-Majorana `B08.3` thermal supercurrent and joint Gram program:
- the finite-projection Cauchy-Schwarz residual enclosure (Eq. (2)) and Ward
  contrast identities (Eq. (1)) of
  [`n1/research/october_ym_majorana_20261124/wilson/averaged_gap/ward_polarization_projection.md` at `b7885511`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b788551152ec8cf83ed6ff660dcc308b465129cb/n1/research/october_ym_majorana_20261124/wilson/averaged_gap/ward_polarization_projection.md);
- the $2 \times 2$ joint coefficient Gram decomposition, determinant
  factorization, and matrix-inverse-free Loewner sandwich (Eqs. (4)-(8)) of
  [`n1/research/cliff40_20261126/15/b08_bv_relative_thermal_20261201/joint/complete_joint_gram_midpoint_control.md` at `2168fa69`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2168fa69d7deaceaffd9c669cf2d49ea534cd650/n1/research/cliff40_20261126/15/b08_bv_relative_thermal_20261201/joint/complete_joint_gram_midpoint_control.md).

All theorems are checked over exact `Int` values in Lean 4.19.0 (`6caaee842e94`,
no Mathlib dependency); positive rational or dyadic interval applications follow
by clearing common positive denominators. Lattice transfer positivity, spectral
gap rates, and compact Haar expectations are external physical inputs, not
consequences of this finite algebraic file.

## Kernel-checked results

1. **Weighted Cauchy-Schwarz (`weighted_cauchy_schwarz`).**
   For any finite list of transition triples $(w_k, x_k, y_k)$ with $w_k \ge 0$,
   expanding $\sum_{j,k} w_j w_k (x_j y_k - y_j x_k)^2 \ge 0$ proves
   $$\left(\sum_k w_k x_k y_k\right)^2 \le \left(\sum_k w_k x_k^2\right)\left(\sum_k w_k y_k^2\right).$$

2. **Trial-vector thermal Gram residual bound (`trial_gram_residual_bound`).**
   Let each transition mode carry weight $w_s \ge 0$, electric amplitude $e_s$,
   target amplitude $t_s$, and measured column vector $c_{s,j}$ ($j \in \mathrm{idx}$),
   with $z = \sum_s w_s e_s t_s$, $h_j = \sum_s w_s e_s c_{s,j}$,
   $w_j = \sum_s w_s t_s c_{s,j}$, and Gram matrix $H_{ij} = \sum_s w_s c_{s,i} c_{s,j}$.
   For **any** integer trial vectors $v, u$ (with zero invertibility or rank
   hypothesis on $H$),
   $$\bigl(z - (v^{\mathsf{T}} w + u^{\mathsf{T}} h - v^{\mathsf{T}} H u)\bigr)^2
     \le \bigl(E_{\mathrm{norm}} - 2 v^{\mathsf{T}} h + v^{\mathsf{T}} H v\bigr)
         \bigl(T_{\mathrm{norm}} - 2 u^{\mathsf{T}} w + u^{\mathsf{T}} H u\bigr).$$

3. **Ward contrast cancellation (`ward_contrast_cancellation`).**
   With $Z_N^2$-normalized quantities $\widehat{\delta}_{\mathrm{norm}} := \widehat{\delta}/Z_N^2 = p_+(d_{m,-} + a_-) + p_-(d_{m,+} + a_+)$
   and $P_{\mathrm{norm}} := P/Z_N^2 = a_+ d_{m,-} - a_- d_{m,+}$, substituting
   $d_{m,\sigma} = 2 z_\sigma - a_\sigma$ ($\sigma \in \{+,-\}$) cancels the
   nonlinear product $a_+ a_-$ identically in both
   $$\widehat{\delta}_{\mathrm{norm}} = 2(p_+ z_- + p_- z_+), \qquad
     P_{\mathrm{norm}} - q\,\widehat{\delta}_{\mathrm{norm}}
     = 2\bigl((a_+ - q p_+) z_- - (a_- + q p_-) z_+\bigr).$$

4. **Joint $2 \times 2$ Gram decomposition and optimal matrix-inverse-free Loewner sandwich (`joint_gram_full_decomposition`, `joint_gram_det_factorization`, `joint_gram_excess_domination_identity`, `joint_gram_loewner_sandwich`, `joint_gram_loewner_upper_bound`, `joint_gram_loewner_sharp_e1`).**
   With spectral moments $M_0 = G$, $M_1 = h$, $M_2 = G + \mathcal{E}_2$ and
   $A = G^2 - h^2$:
   - Off-diagonal cross terms $-G c_2 h + G c_2 h = 0$ cancel identically, yielding
     $\mathrm{Gram} = B_0 + \mathcal{E}_2 \binom{G}{c_1}\binom{G}{c_1}^{\mathsf{T}}$
     with $\det B_0 = A(G c_2 + c_1 h)^2$.
   - The exact identity
     $G\,(x^{\mathsf{T}} B_0 x) - A(G x_1 + c_1 x_2)^2 = \bigl((G c_2 + c_1 h)x_2\bigr)^2$
     proves that whenever $A \ge 0$ and $\mathcal{E}_2 \ge 0$,
     $$A\,(x^{\mathsf{T}} B_0 x) \le A\,(x^{\mathsf{T}}\mathrm{Gram}\,x)
       \le (A + G\mathcal{E}_2)(x^{\mathsf{T}} B_0 x),$$
     attaining equality at $(x_1, x_2) = (1, 0)$ (`joint_gram_loewner_sharp_e1`),
     and extending monotonically to $(A + G\,\mathcal{E}_{2,\mathrm{bound}})(x^{\mathsf{T}} B_0 x)$
     whenever $G \ge 0$, $x^{\mathsf{T}} B_0 x \ge 0$, and $\mathcal{E}_2 \le \mathcal{E}_{2,\mathrm{bound}}$
     (`joint_gram_loewner_upper_bound`).

## Reproduction

```sh
cd lean
lean ThermalGramCauchy.lean
```

All nine audited theorems report only `[propext, Quot.sound]`.
