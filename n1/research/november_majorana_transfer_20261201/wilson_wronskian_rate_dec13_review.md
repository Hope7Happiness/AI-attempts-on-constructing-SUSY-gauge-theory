# Analytic review of the separated Wilson Wronskian

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), Wilson–Majorana, C14 and C18 at B08. Human operator Li Botao. Distinct internal AI analytic reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026, Los Angeles.

**Accepted at the stated scope.** Equations (1)–(7) follow from the cited full-current threshold and sheet results. I checked their application here. The upstream convergence and open-path theorems are inputs to this review.

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/df4358f92cf7496665304329d514e5154c3539c1) | `df4358f92cf7496665304329d514e5154c3539c1` | `c18515f2818d251523357d7dd7a61f9b5813290e` |
| [Reviewed](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/20829331560d93ea52051253a25d0e3baca2d70e) | `20829331560d93ea52051253a25d0e3baca2d70e` | `fbd4982aa5fa776aee7e78eb54263b9c1fea2364` |

The two additions under `n1/research/november_majorana_transfer_20261201/` are `wilson_wronskian_rate_dec13.md`, blob `6d49cd3b3c25385441398bd70dac827e2c377329`, and `check_wilson_wronskian_rate_dec13.py`, blob `3b89581efbeea6590687ad81615caec1a9707343`. I verified the threshold blob `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` and original Wronskian blob `fea56c07aefea11f69174a4652f3d9c40f340e37`.

## Order, normalization and interval

The coherent kernel orders the probe first. Reversing the two odd insertions supplies one minus sign. Reflection gives $-C\gamma_0$ for both plane types, including the electric clover sign. In the temporal frame $(C\gamma_0)^T=C\gamma_0$, $(C\gamma_0)^2=1$ and $(C\gamma_0)C=\gamma_0$. Hence the second trace adds the two spin sectors and the first subtracts them. Translation cancels $N^{-3}$ against $N^3$ spatial copies. Each full output list has squared length two.

For transfer states $i,j$ with weights $w_i=\lambda_i^N/Z_N$ and signed energy $E=-\log(\lambda_j/\lambda_i)$,

$$
(w_i+w_j)f_t(E)=\lambda_i^{N-t}\lambda_j^t/Z_N.
$$

This selects the adjoint measure in threshold (2). Exchanging states reverses $E$ and exchanges the two spin sectors. The zero-energy part is retained.

For $E_*=|\log(1+m)|$, $|m|\le1/2592$, the threshold proof gives a uniform positive lower bound on the integral of the truncated test $E(E_*+\epsilon-E)$. Removing $0<E<a_\epsilon$ costs at most $C a_\epsilon(\sup E_*+\epsilon)$. The remaining test is bounded by $(\sup E_*+\epsilon)^2/4$, giving (4) separately in both sectors. This uses the test integral in the proof of threshold (6). Its bare interval count alone would not justify removal at zero.

Hölder interpolation between the bounded spectral value at zero and threshold (3) at $T=\lfloor N/2\rfloor$ gives (3) down to fixed clocks. No coincident insertion is used. One fixed coarse bound absorbs any finite initial range of periods by changing the constants.

## Pair and centered differences

For $h=N/2-t$ and $u=E+E'$, reflection and exchange multiply the thermal product by $e^{-2hu}$ and negate $\sinh E+\sinh E'$. Averaging cancels the factor two in (5). The two factors in (6) have the same sign. On the positive rectangle their product is at least $2\sinh(a_\epsilon)(1-e^{-2a_\epsilon})$, even at $h=1/2$. Equal positive energies contribute. The line $u=0$ vanishes.

At $t=4$ the backward clock is 3, within separated support. For odd $N$ the last forward value is $F_s(T+1)=F_{-s}(T)$. For even $N$ it is $F_s(T)$ and the midpoint Wronskian vanishes. These bounds give the upper rate from $2|R_s|\le F_s(t-1)+F_s(t+1)$. The positive sum for $c_2/g^2$ cancels the two exponential rates in (2).

For (7), $t\to\infty$ and $t\le(1/2-\rho)N$ keep $t\pm\lfloor\rho t/2\rfloor$ and every fixed difference stencil admissible eventually. The two exponential moments bound the weighted tails exponentially, surviving division by $W/g^4$. On $u>0$ the reflected derivative factor before normalization is

$$
(-\sinh u)^j[1-(-1)^j e^{-2hu}].
$$

For odd $j$ the extra normalized term is bounded on compact energy sets by $C_j/h$ since $\coth(hu)-1\le1/(hu)$. Differencing the common-time product instead gives the ratio $\cosh(u/2)/\cosh((E-E')/2)$, tending to $\cosh E_*\ge1$. Inversion remains valid through $m=0$.

## Finite checks and limits

I piped the immutable checker contents from `git show` to `python3 -I -B -`. The submitted checker passed 61,992 checks and `check_wilson_current_threshold_dec12.py` passed 6,551.

My independent exact calculation used Gaussian-integer spin columns with the reflected adjoint, explicit ordered traces, rational thermal weights and recursive centered differences. Four parity-graded spectra for each $9\le N\le29$ gave 84 models and 8,370 checks, including 1,176 readout comparisons, 1,552 Hölder inequalities, 44 odd last clocks, 40 even midpoints and 1,904 folded differences of orders zero through six.

These tests concern finite identities. The mixed electric responses, determinant nonvanishing and lower Ward sign still require independent control. No gate, grade or status changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
