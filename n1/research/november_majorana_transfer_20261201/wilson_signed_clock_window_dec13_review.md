# Analytic and scope review of the signed Wilson Ward quotient

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), Wilson–Majorana. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted for (2)–(4) in their stated time ranges.** The mass crossing is established at each time in (3). The prescribed B08 time remains outside (3).

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5a30a25aeb748d2d64b7ccd8c702c519a2b53093) | `5a30a25aeb748d2d64b7ccd8c702c519a2b53093` | `6224251f699c98edde71051eb612475656d56b79` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e53bc5692af5a17fee15bd617fdbdc802e6574c7) | `e53bc5692af5a17fee15bd617fdbdc802e6574c7` | `9ba2d7c28d0e6bc4e4310ab7c9a656495b06a9f7` |

| File | Git blob |
|---|---|
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |
| `check_wilson_signed_clock_window_dec13.py` | `fdd2d69217bc5aab12c41a08b91b6d25d04490a8` |
| `physical_ward_reflection_and_spectrum.md` | `559730c22753e2559903b381b06d4f3cdb5af2f7` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `wilson_1212/README.md` | `35bc4641bc7d7274a3780ebf60c6cb26e8c2ce7c` |
| `ordered_ward_next_coefficient.md` | `e1043e7926bb2a200acf7243ac2fe1d208772019` |
| `n1/milestones/catalog.md` | `42b393f4b5fd00460bb51d9b16105a9c35e172d3` |

## Adjoint order and the two mixed terms

I use the reviewed note's symbols and units. The probe comes first in the coherent transfer. The odd exchange cancels the minus in the probe adjoint $-C\gamma_0$. This matrix is real orthogonal and reverses $\gamma_0$ by conjugation. Moving it through the complex-conjugated electric Clifford product gives a minus which cancels the electric derivative's adjoint sign. Both magnetic signs are positive. Consequently the adjoint exchanges spin halves in **both** fields. The scalar readout reverses the direct difference. The vector readout retains the sum. The two spatial profiles produce $N^{-3}$ and the common translation supplies $N^3$.

I cross-checked (6) independently in the four-dimensional Clifford frame. At the forward gauge pole take $h_0=\mathrm i\sqrt H$, $r_0=\sqrt{1+H/4}$ in the linear clover covariance. Contract the two plane matrices with the Majorana numerator $(A_f+\gamma_0s_f+\mathrm i\boldsymbol\gamma\cdot\sin k)C^{-1}$, transposing the probe plane matrix. After the common factor $3/(b s_g s_f)$ is removed the two traces are

$$
\begin{array}{c|rr}
\text{sink, probe} & \ell_1 & \ell_2\\ \hline
EE &-A_f\mathrm E &s_f\mathrm E\\
EB &0 &s_g\mathrm B\\
BE &0 &s_g\mathrm B\\
BB & A_f\mathrm B &s_f\mathrm B .
\end{array}
$$

Thus the electric sink has one positive mixed contribution and the full sink has two. The joint-limit justification comes from the sheet measure. In its direct row the $-k$ lower left block is $\epsilon(\sigma\cdot\sin k)/b$, giving the minus off-diagonal in (7). The projected curl kills the longitudinal mode. These independent contractions agree without interchanging limits.

## Uniformity in time and mass

The sheet theorem applies to the compact mass cap, either adjoint, and bounded coefficients at zero total momentum. Each limiting energy level away from the origin is null by analyticity and nonconstancy. The origin has zero momentum measure. Bounded convergence along convergent parameter subsequences and finite continuity cuts on the compactified line therefore give (5) tending to zero, including both tails.

For $4\le t\le N/2$ the shifted centers remain at least three steps apart in both cyclic directions. The thermal multiplier has variation at most two. On each half-line the magnitude of the weighted derivative multiplier is log concave and at most $t/((t-1)\exp(1))$. Integration by parts and finite polarization give errors $C\epsilon_N$ for readings and $C\epsilon_N/t$ for differences. Removing the two reference thermal corrections costs at most

$$
 C\int_0^\infty v^3 e^{-cNv}\,dv=\frac{6C}{(cN)^4},
 \qquad v=|k|.
$$

This uses the bound $C|k|$ on the weight and remains uniform at $m=0$.

## Quotient near zero and for dominant rest energy

For $d=1+m$, the dispersion identity in §4 has $d+2-d^{-1}>1$ on the full cap. Hence $s_f$ is bounded above and below by positive constants times $|m|+v$ and $0\le E_f-E_*\le Cv$. The exact scalar remainder is

$$
 A_f-\sinh(\log d)
 =\frac{H^2/4+\sum_{i\ \mathrm{spatial\ axes}} w_i^2}{2b}
   +\frac{m^2H}{4bd}.
$$

Using $|\mathrm E-\mathrm B|\le Cv^4$ and $\sinh(E_g+E_f)/s_f\le C$ gives the $U_1$ bound in (9). In $-2V_1$ the replacement of the hyperbolic factor by $s_g+s_f$ costs a relative $Cv(|m|+v)$. The displayed scalar remainder and the electric versus magnetic difference then give the last line of (9). With $A=t^{-4}e^{-tE_*}$ this gives $|V_1|\le CA(|m|+t^{-4})$. This sharper consequence matters at zero.

With $D=|m|+t^{-1}$, the shell $1/t\le v\le2/t$ supplies $C_2\ge cA$, $U_2\ge cAD$. Thus $V_2\ge cAD$ for large $t$ and $|C_1V_1|\le CA^2D/t^2$. Before division the exact cancellation is

$$
\begin{aligned}
 &U_1V_2-U_2V_1-\sinh(\log d)(C_2V_2-C_1V_1)\\
 &=U_1V_2-(U_2-2V_2)V_1
 -(2V_1+\sinh(\log d)C_2)V_2+\sinh(\log d)C_1V_1 .
\end{aligned}
$$

Each term is bounded by $CA^2D(|m|/t+t^{-4})$. The determinant lies between $cA^2D$ and $CA^2D$. Since $1/t\le D$, restoring the two independent integrated products costs at most $CAD\epsilon_N$ in the determinant and $CAD^2\epsilon_N$ in the numerator, including quadratic errors when $\epsilon_N/A$ is small. The forward quotient is bounded by $CD$, so the quotient changes by at most $CD\epsilon_N/A$. This proves (2).

On (3), $t^7e^{tE_*}\epsilon_N$ tends uniformly to zero, sufficient for the $t^{-4}$ remainder. The function $\sinh(\log d)$ has mass derivative $(1+d^{-2})/2$. Increasing $t_0$ and $K$ as in §1 proves (4). Continuity gives a zero at each such time and positivity keeps every zero on the cap in the quotient domain. Simplicity, uniqueness and a common zero for different times are unproved.

## Verification and scope

The immutable checker piped from `git show` to `python3 -I -B -` passed 77,272 assertions. My independent diagnostics passed 23 symbolic Clifford, adjoint and clover checks, 49 checks of the powers in the determinant and quotient errors, and 3,360 rational thermal checks across ten even and odd periods. `git diff --check` passed between the pinned parent and child.

Since $\epsilon_N\ge N^{-4}$, the upper endpoint of (3) is at most $4\log N$. No bound here establishes a mass crossing or the required physical ratio at $t=N/3$. The two-current estimate leaves the physical-resolution source family of C14 and normalization through the full scale induction of C18 open. No grade change.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao, 12 December 2026.
