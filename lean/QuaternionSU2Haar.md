# Integer Quaternions, SU(2) Adjoint Action, Q_8 / 2T Haar Identities, and Boundary Wedge Cancellation

**Input and scope.** This note accompanies [`QuaternionSU2Haar.lean`](QuaternionSU2Haar.lean)
and kernel-checks two distinct finite algebraic mechanisms used in the five-slice
and $\mathrm{SU}(2)$ color-averaging program:
- the quaternion, $\mathrm{SO}(3)$ adjoint representation, $Q_8$ interior color-column
  annihilation (Eq. (3) of [`n1/research/shaoyang_susy_pro_p02_20261201/conditional_source_cancellation.md` at `426a847`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/426a847ae2adc11a07d7c83394b946b4ebd47243/n1/research/shaoyang_susy_pro_p02_20261201/conditional_source_cancellation.md)),
  and binary tetrahedral $2T$ Schur isotropy identities;
- the two-history $\gamma_0$-antisymmetric boundary pure-electric wedge
  cancellation and helicity determinant pairing (Eqs. (3)-(5) and (13) of
  [`n1/research/shaoyang_susy_pro_p02_20261201/followup_01/boundary_channel_cancellation.md` at `644e39f6`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/644e39f6d946c296cc7c003f8d44c7f396af6f84/n1/research/shaoyang_susy_pro_p02_20261201/followup_01/boundary_channel_cancellation.md)).

All 20 theorems are checked over exact `Int` values in Lean 4.19.0 (`6caaee842e94`,
no Mathlib dependency). Continuous Haar integration on $S^3 \cong \mathrm{SU}(2)$
reduces to the finite $Q_8 \subset 2T$ identities via left/right coset invariance;
the measure-theoretic Fubini step on $S^3$, lattice transfer positivity, and
asymptotic rate bounds remain external analytic arguments outside this file.

## Kernel-checked results

1. **Quaternion algebra and Euler's four-square identity (`conj_mul`, `normSq_mul`).**
   Over integer quaternions $q = (w, x, y, z)$, conjugation reverses multiplication
   ($\overline{p q} = \bar{q}\,\bar{p}$) and $N(p q) = N(p) N(q)$ where
   $N(q) = w^2 + x^2 + y^2 + z^2$.

2. **Adjoint $3 \times 3$ representation (`conj_action_eq_adApply`, `ad_trace_identity`, `ad_preserves_dot`, `ad_mul_hom`).**
   Conjugating a pure imaginary quaternion $\mathrm{pureIm}(v)$ by $q$ produces
   $\mathrm{pureIm}(\operatorname{Ad}(q) v)$, satisfying:
   - $\operatorname{tr}\operatorname{Ad}(q) = 4 w^2 - N(q)$ (yielding $4(\operatorname{Re} h)^2 - 1$ when $N(h) = 1$);
   - $\langle \operatorname{Ad}(q) u, \operatorname{Ad}(q) v \rangle = N(q)^2 \langle u, v \rangle$;
   - $\operatorname{Ad}(p q) v = \operatorname{Ad}(p)(\operatorname{Ad}(q) v)$.

3. **$Q_8$ interior color annihilation and $2T = Q_8 \cdot C_3$ Schur isotropy (`q8_unit_norm`, `q8_adjoint_sum_zero`, `q8_interior_pairing_zero`, `hurwitz24_normSq`, `hurwitz24_schur_tensor`, `q8_diagonal_projection`, `generated2T_normSq`, `generated2T_nodup`, `generated2T_subset_hurwitz24`, `hurwitz24_subset_generated2T`, `hurwitz24_schur_isotropy`).**
   - On the 8-element unit quaternion group $Q_8 = \{\pm 1, \pm \mathbf{i}, \pm \mathbf{j}, \pm \mathbf{k}\}$,
     $\sum_{g \in Q_8} \operatorname{Ad}(g) v = 0$ and $\sum_{g \in Q_8} \langle c_L, \operatorname{Ad}(g) c_R \rangle = 0$
     for all $c_L, c_R \in \mathbb{Z}^3$ (annihilating open unpaired interior site
     color columns as in `426a847` Eq. (3)), while `q8_diagonal_projection` kills
     all 6 off-diagonal entries of any $3 \times 3$ integer matrix $M$:
     $\sum_{h \in Q_8} \langle \operatorname{Ad}(h) u, M \operatorname{Ad}(h) v \rangle = 8(M_{11} u_x v_x + M_{22} u_y v_y + M_{33} u_z v_z)$.
   - On the 24-element Hurwitz binary tetrahedral group $2T$ (scaled by $2$ so
     $N(g) = 4$ and $\operatorname{Ad}(g)/4 \in \mathrm{SO}(3)$), `generated2T`
     ($= Q_8 \cdot C_3$) is proved duplicate-free and set-equal to `hurwitz24`,
     `hurwitz24_schur_tensor` checks $3 \sum_{g \in 2T} (\operatorname{Ad}(g) e_i)_a (\operatorname{Ad}(g) e_j)_b = 384\,\delta_{ij}\delta_{ab}$
     across all $81$ index quadruples, and `hurwitz24_schur_isotropy` proves the
     full bilinear Schur identity for **every** $M \in \mathrm{Mat}_3(\mathbb{Z})$
     and **all** vectors $u, v \in \mathbb{Z}^3$:
     $$3 \sum_{g \in \mathrm{generated2T}} \langle \operatorname{Ad}(g) u, M \operatorname{Ad}(g) v \rangle
       = 384\,(\operatorname{tr} M)\,\langle u, v \rangle,$$
     confirming the exact $1/3 = 384 / (3 \cdot 24 \cdot 16)$ Schur constant.

4. **Two-history boundary pure-electric wedge cancellation (`boundary_pure_electric_wedge_cancellation`, `boundary_layer_antisym_sum_zero`, `boundary_determinant_helicity_pairing`).**
   Unlike open interior color columns, integrated boundary $EE$ self-contributions
   are color singlets and cancel through the two-history $\gamma_0$-antisymmetric
   wedge (`644e39f6` Eqs. (3)-(5), (13)):
   - With $e_1 = e_+ - e_-$, $e_2 = e_+ + e_-$, $b_1 = b_+ - b_-$, $b_2 = b_+ + b_-$,
     $\tau_1 = e_2$, $\tau_2 = e_1$, $s_1 = b_2 - e_2$, and $s_2 = b_1 - e_1$,
     $$s_2 \tau_1 - s_1 \tau_2 = (b_1 - e_1) e_2 - (b_2 - e_2) e_1 = 2(b_+ e_- - b_- e_+),$$
     canceling $-e_1 e_2 + e_2 e_1 = 0$ identically even when $e_+ e_- \ne 0$.
   - Across any finite boundary-layer index list `xs`,
     $\sum_{a \in \mathrm{xs}} \sum_{b \in \mathrm{xs}} 2(d_-(a) d_+(b) - d_+(a) d_-(b)) = 0$.
   - For $c_1 = g_+ - g_-$, $c_2 = g_+ + g_-$, $d_1 = d_+ - d_-$, and $d_2 = d_+ + d_-$,
     $c_1 d_1 - c_2 d_2 = -2(g_+ d_- + g_- d_+)$.

## Reproduction

```sh
cd lean
lean QuaternionSU2Haar.lean
```

Every audited theorem reports no axioms, `[propext]`, or `[propext, Quot.sound]`.
