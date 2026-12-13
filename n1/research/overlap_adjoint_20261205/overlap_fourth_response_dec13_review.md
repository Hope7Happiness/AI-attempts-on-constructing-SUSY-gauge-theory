# Independent review of overlap fourth response

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C15/C18 route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. Review date: 12 December 2026.

## Verdict

I accept the fourth-response note as a conditional analytic supplier. The moving complex reading, finite-cutoff mixture expansion, loss term, exceptional index strata, and terminal-product analytic-radius argument are internally consistent. The note correctly does not claim a finite fourth coefficient when the loss integral is infinite, and it does not transfer terminal-product analyticity to first-coarse conditioning.

This gives no grade or milestone credit beyond acceptance of the stated supplier. It does not close C14, C15, or C18, nor the other results in the ten-result branch.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `663e8866764cf4f3b0b2997112c7bd7fff045ba7` |
| Reviewed tree | `4c9f5788b083db516470298e243fa3b7b85c344c` |
| Reviewed parent | `c9dacb18898c6993c034909f3ce3bc4a09be67b7` |
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` |
| Input-main tree | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Note | `n1/research/overlap_adjoint_20261205/overlap_fourth_response_dec13.md` |
| Note blob | `4f7fa838ded65a7e19e92a4ebf1567b3e84b1313` |
| Checker blob | `c03de5c740a59c00e2d0cba6e07fb0480571e4b1` |

The cited supplier blobs are:

```text
overlap_conditional_increments_dec13.md  a1c7d9dfc1d88bc553c9f32d2aa44aa825510781
overlap_coarse_index_dec13.md             5403640295debda217cb7ebfa168356eec46a8d5
overlap_terminal_variances_dec13.md       8dc33359c75c13511a22747db4a6ea6c7457131b
```

The new coarse-index input c9dacb18898c6993c034909f3ce3bc4a09be67b7 is treated as a separately reviewed supplier. The cited Issue #305 contributions are comment 7667508708 for the second sea coefficient and comment 7667520950 for the joint diagnostic. They are recorded as proposed inputs, not as independent proof.

## Replay and independent checks

The immutable checker was replayed:

```text
cd /Users/libotao/.codex/worktrees/susy-both-100/susy
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_fourth_response_dec13.py
overlap fourth response: 54573 exact assertions passed
```

The input-to-commit whitespace check produced no output:

```text
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75..663e8866764cf4f3b0b2997112c7bd7fff045ba7
```

Independent checks passed:

1. Symbolic integration verified the two-atom loss examples:
   for z_0(y)=y and z_1(y)=1, the integrated variance is x-x^2 log((1+x)/x); for z_0(y)=y^2, it is x-x^(3/2) arctan(1/sqrt(x)). Both have infinite fourth loss I.

2. Symbolic series division verified the normalized fourth coefficient

$$
\frac{D_4-I}{P_0}-\frac{P_2D_2}{P_0^2}
+\left(\frac{P_2^2}{P_0^3}-\frac{P_4}{P_0^2}\right)D_0.
$$

3. Independent scalar inverse checks verified the moving-probe identity for several real and complex z values, including the disk values.

4. Exact arithmetic independently verified the constants 54,573-check-compatible loss algebra, including the small-x bounds and the mass-mark denominator expansion.

These checks cover finite algebra and asymptotic examples only. They do not prove the pressure estimate, the coarse-index supplier, or the gauge-integrated analytic radius.

## Mixture expansion and fourth loss

Let z_j(y) be the unnormalized mass-mark fiber masses and let P_{2j} be their common-reference integrals. Let h(f) be the mean under the first positive mark on each fiber. The form

$$
d_j(f,g)=\int_y p_{2j}
\overline{(f-h(f))}(g-h(g))
$$

is well-defined without dividing by a vanished lower mark. For a real mass m, x=m^2, the fiber variance is

$$
\sum_jx^jd_j(f_m,f_m)-\frac{|u|^2}{z(x)},
\qquad
u=\sum_jx^j\int_y p_{2j}(f_m-h(f_m)).
$$

The first term has a finite power expansion. Dividing u by m^2 isolates the p_2 term A, the probe correction B_m, and higher mass marks T_m. The B_m and T_m terms vanish after the required normalization by dominated convergence, including fibers where the first positive mark is j>=2.

The limiting loss is

$$
I=\int_{\{z_0>0,z_1>0\}}
\frac{z_1^2}{z_0}
|h_1(f_0)-h_0(f_0)|^2\,dy.
$$

Monotone convergence and L2 triangle bounds give

$$
\lim_{m\to0}
\frac{V(m^2;f_m)-D_0-mD_1-m^2D_2-m^3D_3}{m^4}
=D_4-I,
$$

with the right side allowed to be negative infinity. Thus the note does not silently assume I is finite. A finite fourth coefficient requires I<infinity. The weaker cubic remainder condition is exactly

$$
|m|\int\frac{|A|^2}{z(m^2)}\,dy\longrightarrow0.
$$

The normalized coefficient formula follows by division by

$$
Z_m=P_0+m^2P_2+m^4P_4+O_N(m^6),
$$

and agrees with the independent symbolic check.

## Exceptional index strata

The separately pinned first-coarse index fixes the fine index on each first-coarse fiber. Every fiber contributing to I has index zero. On absolute-index-four fibers, z_0=0; if z_1>0, the order-four coefficient contains the p_4 conditional variance and its p_4-to-p_2 mean-difference term. If z_1=0 as well, it reduces to the p_4 unnormalized variance. This includes the absolute-index-eight fibers. Higher charged sectors do not enter through order four.

Therefore an upper bound on neutral leading variances alone cannot settle I. The exceptional strata are retained in the coefficient expansion rather than discarded by division by the vacuum density.

## Terminal-product analytic radius

When the shared variables are only the straight terminal products W, the deletion bound gives a uniform lower bound on z_0(W). For rho=exp(-A_r V beta^(-221/220)), the all-mark estimate

$$
z_j(W)\le Z_0\exp(C_rVs)\binom{3V}{j}\beta^{2j}
$$

makes the nonconstant absolute mass at |m|<=rho at most beta^(-1)z_0(W), after increasing A_r. Hence each complex denominator z(m^2) remains away from zero on this shrinking disk.

Subtracting the fiber-constant reading

$$
b^{-1}(1+m)^{-1}F_iC^{-1}F_j^T
$$

leaves the variance unchanged for real m and gives a uniformly bounded analytic difference on the disk. The lifted terminal variance supplier bounds its conditional second moment by

$$
C_r b^{-2}
\left(\left(b^{-1}+\beta^{-1/5}\right)^2+\beta^{-1}\right)
$$

relative to z_0(W). Cauchy--Schwarz then controls both the product integral and the product of the first moments. Cauchy coefficient estimates yield, for every coefficient degree n,

$$
\left|\text{coefficient}_n\right|
\le C_r b^{-2}
\left(b^{-1}+\beta^{-1/5}\right)^2
\exp\left(nA_rV\beta^{-221/220}\right).
$$

The radius shrinks to zero with the cutoff. No uniform physical analyticity radius is claimed.

## Scope across the ten-result branch

| Criterion | Accepted supplier content | Remaining obstruction |
|---|---|---|
| C14 | Fourth-order terminal-product variance response, including exceptional index strata | Finiteness of I, P_2/Z_0 control, and physical massless normalization |
| C15 | Moving complex first-lift reading and all fixed-degree connected coefficients on the stated terminal conditioning | First-coarse conditioning and arbitrary moving source rows |
| C18 | Conditional fourth-response algebra with retained exceptional sectors | Gauge-integrated fiber estimate, joint sector weights, and continuum reconstruction |

The proof does not combine the terminal-product analytic radius with the finer first-coarse derivative. It does not establish the full gauge-fiber integral or the physical denominator. No grade, score, or milestone change follows from this review.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
