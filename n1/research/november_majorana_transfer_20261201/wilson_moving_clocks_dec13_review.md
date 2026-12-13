# Independent review of signed Wilson moving clocks

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), Wilson--Majorana C14/C18 interface. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. Review date: 12 December 2026.

## Verdict

I accept the moving-clock zero, confinement, complex-time expansion, full integer-clock minimax, and stated physical-scale implications under the hypotheses inherited from the signed comparison. The result is conditional on the pinned signed spectral-measure and forward-table suppliers. It does not establish the physical sign or tuning at `t=N/3`, and it does not supply a rate for the actual `epsilon_N` sufficient for the propagation compatibility condition.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `9ff48a4d4d77ed807ad2de75e3c3d91146c8664d` |
| Reviewed tree | `960fa96b06f92190f9d3cced74e846455a25fdd6` |
| Reviewed parent | `7436ee56824b2ede8a3e233b7d04b3f77b7170eb` |
| Input main | `46949282b1886f485cb50bfdb0db12561ae2159f` |
| Input-main tree | `9d31e0d83f80d26e168f592e995a17512ffbec8b` |
| Note | `n1/research/november_majorana_transfer_20261201/wilson_moving_clocks_dec13.md` |
| Note blob | `d8839aafac0c89d7cc28ad2a99c71d3a32375bea` |
| Checker blob | `569f22fe83e440ad481cfd0e06cdf057c403a5a2` |

The cited supplier blobs are:

```text
wilson_signed_clock_window_dec13.md  9030e5641ac07037b2de7a89f35966ad3793747a
wilson_signed_clock_roots_dec13.md   4b2d1a8a98464eb35baac35a75947aeca4881e90
wilson_shrinking_mass_dec13.md       7d138650ae1835598e391ad8628442637ecbe4b9
wilson_onsite_propagation_dec13.md   53926e898560127caa892216830ed95bde90a012
```

The attributed Issue #270 comment `7665984522` was read. It claims the moving-band zero/confinement statement under `t^7 epsilon_N -> 0`; it does not claim cap-wide behavior at new times and leaves physical tuning at `N/3` open.

## Replays and independent checks

The pinned checker was run from the reviewed checkout:

```text
cd /Users/libotao/.codex/worktrees/susy-both-100/susy
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_clocks_dec13.py
107024 exact assertions
```

The parent-to-commit check was also run:

```text
git diff --check 46949282b1886f485cb50bfdb0db12561ae2159f..9ff48a4d4d77ed807ad2de75e3c3d91146c8664d
```

It produced no output. The checker certifies quotient algebra, determinant expansion, fixed-z derivatives of the displayed expansion, endpoint balance, integer-time series, interval inequalities, and compatibility powers. It does not certify the signed measure comparison, complex domination, holomorphic continuation, or the interacting Wilson integral.

Independent checks passed:

1. For `B=2`, `Re z >= 0.75`, `N=16t`, and `t=8,16,32,64`, direct grid integration of total variations for `f_{tz}`, `t sinh(E) f_{tz}`, and their first z-derivative multipliers stayed bounded. The maxima over tested z were below 1.86, 1.50, 1.65, and 4.53 for the four variation families.

2. Independent symbolic expansion at `r=1+u` gave

$$
\frac{21}{4}(1-r^{-4})+u^2\left[\frac{9\mu_r}{8}(1-r^{-2})+\frac{1347}{16}(1-r^{-6})\right]
=21u-\frac{105}{2}u^2+\frac{1173}{2}u^3-1869u^4+O(u^5).
$$

After multiplication by `t^{-4}` this gives exactly

$$
21t^{-5}-\frac{105}{2}t^{-6}+\frac{1173}{2}t^{-7}+O(t^{-8}).
$$

3. The exact identity

$$
1-r^{-4}=4\frac jt\int_0^1(1+s j/t)^{-5}\,ds
$$

gives `4B^{-5}j/t <= 1-r^{-4} <= 4j/t` for `1 <= j <= (B-1)t`.

4. For sample `epsilon_N=t^{-8}`, direct evaluation of

$$
b_t=\min\left(\frac1{2592},\frac{\log(1/(t^4\epsilon_N))}{4Bt}\right)
$$

gave positive `b_t` and `t^4(1-b_t)^{-Bt}\epsilon_N` tending to zero for B=1.1,2,10,100. The general implication follows from `t^7 epsilon_N -> 0`.

## Analytic-time control

For real `E`,

$$
f_{tz}(E)=\frac{e^{-tzE}}{1+e^{-NE}}.
$$

Since `t/N -> 0`, choose a fixed `eta>0` so that `(B+eta)t<N/2` eventually. On a fixed complex neighborhood with `Re z >= 1/2+eta` and `Re z <= B+eta`, this gives decay on both half-lines. For `E<0`,

$$
f_{tz}(E)=\frac{e^{(N-tz)E}}{1+e^{NE}},
$$

so the negative tail has exponent at least `N-(B+eta)t`; the positive tail has exponent at least `t(1/2+eta)`. Multiplication by `t sinh(E)` and any fixed z-derivative inserts only polynomial factors and preserves integrability. After `u=t|E|`, the total-variation estimates reduce to

$$
\int_0^\infty u^q(1+u)e^{-cu}\,du
$$

with `c>0` fixed. Integration by parts against the cumulative signed-measure discrepancy therefore gives the same scaled error for each fixed z derivative.

For the forward table, the split `0<r<h`, `h<=r<=c/h`, and `r>c/h` with `h=t^{-1}` is sufficient. On the middle region, `t(E_g+E_f) >= cr`; the complex exponential has an integrable majorant, with Taylor product errors bounded by `C h^4(1+r)^j e^{-c'r}`. The small region has volume `O(h^3)` and retains the original `Cr^2` bound; the large tail is exponentially smaller than any fixed power of h. Thus the row error `O(h^3)` is compatible with the claimed `O(t^{-3}+t^7 epsilon_N)` quotient remainder.

On real `z` in `[1,B]`, the rescaled table is the same table at time `tz` with mass variable `(tz)^4m=z^4mu`. Holomorphy and the identity theorem extend the coefficient identities to the complex neighborhood. The determinant leading term `81/(2z^9)` is nonzero on a smaller neighborhood, so Cauchy estimates give equation (4), including fixed z derivatives.

## Moving zeros and confinement

For `|m|>=M/t`, division of the signed-comparison error by `|m|` gives uniformly for `t<=v<=Bt`

$$
O(t^{-1})+O((Mt^3)^{-1})+O\left(t^4(1-b_t)^{-Bt}\epsilon_N\right),
$$

which tends to zero under condition (2). For `|m|<=M/t`, the error is

$$
C_{B,M}\left(\frac{|m|}{t}+t^{-4}+t^3\epsilon_N\right).
$$

At `|m|=Kt^{-4}`, division by `|m|` is at most `C/K+o(1)` at fixed K, because `t^7 epsilon_N -> 0`; choosing K after the constant C makes this smaller than the lower bound for the derivative of the reference function. Since

$$
\frac{d}{dm}\sinh(\log(1+m))=\frac{1+(1+m)^{-2}}2
$$

is bounded below on the cap, opposite signs occur at the two endpoints and continuity gives a zero. The same estimates confine every zero to a fixed compact `mu=t^4m` interval. The mixed determinant remains positive by the inherited lower bound. Also, `epsilon_N>=N^{-4}` and `t^7 epsilon_N -> 0` imply `Bt<N/2` eventually.

## Minimax over all integer clocks

For bounded `mu`, equation (4) has leading derivative

$$
\frac{d}{dz}\left(\mu+\frac{21}{2z^4}\right)=-\frac{42}{z^5}<0.
$$

The derivative remainder is smaller uniformly, so the fitted mass is decreasing in z on `[1,B]`. The absolute maximum over all integer clocks in `[t,t+j]` is therefore at an endpoint. A balancing mass exists between `-12t^{-4}` and zero, and the outer comparison excludes minimizers outside a fixed bounded `mu` interval.

For `r=1+j/t` and `mu_r=-21(1+r^{-4})/4`, the exact identity is

$$
\max\left(\left|\mu+\frac{21}{2}\right|,\left|\mu+\frac{21}{2r^4}\right|\right)
=\frac{21}{4}(1-r^{-4})+|\mu-\mu_r|.
$$

The endpoint remainder difference is `O((r-1)(t^{-3}+t^7 epsilon_N))`. Balancing forces `mu=mu_r+O(t^{-2}+t^7 epsilon_N)`; the second-order substitution cost is within the displayed remainder. This proves equation (5) uniformly down to `j=1` without bare-mass monotonicity.

At `j=1` the expansion gives equation (6). At a zero at time `t`,

$$
\mathfrak m_{t+1}=-42t^{-5}+105t^{-6}-1173t^{-7}+O(t^{-8}+t^2\epsilon_N).
$$

The note correctly requires `t^8 epsilon_N -> 0` and `t^9 epsilon_N -> 0` to resolve the second and third coefficients; the leading claim uses only `t^7 epsilon_N -> 0`.

## Physical scale and limitations

Using

$$
4B^{-5}\frac jt<=1-r^{-4}<=4\frac jt,
$$

equation (5) after restoring `t^{-4}` gives a residual of size `o(1/N)` exactly when `Nj/t^5 -> 0`, under the note hypotheses. For one step this is `N/t^5 -> 0`, equivalently `t/N^{1/5} -> infinity`.

The propagation condition requires `t/beta^{alpha/4} -> infinity` and `t^7 epsilon_N -> 0`. Such a sequence exists exactly when

$$
\beta^{7\alpha/4}\epsilon_N\longrightarrow0.
$$

The geometric-mean construction gives sufficiency, and multiplication gives necessity. At `alpha=1/4` the exponent is `7/16`.

No rate for the actual `epsilon_N` proving this compatibility is supplied. The moving interval is short-time; because `epsilon_N>=N^{-4}`, its parent comparison range is at most logarithmic in `N`. Nothing here transfers a zero, sign, or tuning statement to `N/3`, proves a common interacting critical trajectory, or closes C14/C18. No score or milestone change follows from this review.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
