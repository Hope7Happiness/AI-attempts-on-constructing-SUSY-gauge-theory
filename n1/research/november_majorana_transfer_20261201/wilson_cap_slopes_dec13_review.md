# Analytic review of the signed Wilson pressure slopes

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted both estimates in (1) and the integrated curvature bound (2).** The two primitive second differences have the same positive prefactor. Reflection changes the sign in the left logarithmic integral.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `36ce74a7a737778b05084f694b233a6ea264ac56` | `04557a0d8271be56552d6894259b27e5ddb46609` |
| Direct parent | `36adaf70b0eda35a0a9e6fc3c603ecab5af3bceb` | `761294174dc51ea2b12af87c6226ea686e26d415` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/de376605897a5095b8678daaaafe5329297200ce) | `de376605897a5095b8678daaaafe5329297200ce` | `906325020c343fdadbe2649eb166f0ad0aaa22ed` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_cap_slopes_dec13.md` | `9f092de01a8e055852fca9d999021e825214418d` |
| `check_wilson_cap_slopes_dec13.py` | `ce47c52484876997eaf834060d7fc2b4fcdc7ddf` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `../joint65_20261211/joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/wilson_signed_comparison_dec12.md` | `1b60d1049d5084f067b900aaf554094ca3f539dd` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `../joint65_20261211/wilson_quartic_dec12.md` | `db2ced49704d3ae138cdd3ca7130e460e9a13f06` |
| `wilson_physical_zeros_dec13.md` | `a6127a132fae6b6387bef27eb4f6926b3a3332fa` |

## Thermal convexity and the outer intervals

Use $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval and $q=\beta^{-1/3}$. Keep periodic links and spatial spin, antiperiodic time, the negative exponent and division by $\operatorname{Pf}(C)$. The full thermal transfer has positive operator coefficients in $1+m$. By positive Schatten duality the log of its norm is a supremum of convex log sums of exponentials in $\tau=\log(1+m)$. Thus $p(\tau)=\log Z_1(m)$ is convex, and finite-volume positivity gives smoothness. For the free thermal log $f(\tau)=\log P_m(1)$, the first two additive derivatives cost $CV$ by the first two inverse moments on the shifted grid. The factors $1+m$ in the chain rule are bounded, giving $|f''|\le CV$.

Take $u=|m|\in[(\log\beta)/\sqrt\beta,1/1000]$ and $|x-m|\le u/4$. For $m<0$ on $8\mid N$, the fixed $R=u/4096$ satisfies $R\le|x|/2048$, $N|x|\ge1$ and $\beta R^2\ge(\log\beta)^2/4096^2\ge128$ eventually. The restricted orientation is positive with gap at least $|x|-60R>u/4$. Comparing first the two restricted seams, then the two all-antiperiodic kernels, finally the two original seams gives (3). The middle log cost per site is at most $C\beta^{1536}\exp[-c(\log\beta)^2/4096^2]$, smaller than every fixed inverse power eventually. For $m>0$ the original field has gap at least $3u/4$ by accretivity.

The zero-height negative estimate requires a separate check. On the restricted support $A=\mathrm{chir}\,D_W(x)$ is invertible. For $G=A^{-1}$ and $L=AK-1$ with $K$ the transported free inverse,

$$
 K=G+GL,\qquad K^*=G+L^*G,\qquad
 G=K-K^*L+L^*GL .
$$

The free grid, ordered paths and common-column color trace apply at either mass sign. The linear error tested by $\mathrm{chir}$ costs $C_BV/\beta$. The projected bound at $|A|\le q$ costs $C_BVq/\beta=C_BVq^4$ in squared residual norm. Multiplication by $G$ costs at most $4/u$ there. A band $v<|A|\le2v$ costs $C_BV(v/\beta)/v$. Summing from $q$ through the bounded stencil norm and using $\partial_x\log P_x=\operatorname{Tr}(G\,\mathrm{chir})/2$ proves (4). The unrestricted positive case uses the original trace theorem at height zero.

The same pure event works across the mass interval. By the all-period transported determinant at floor $\beta^{-1}$, the log second moment of the clipped product divided by $P_x(1)$ costs at most $CV(1+\log\beta)^2/\beta=o(Vq^2)$ using the pure half-coupling bound. Compact pressure (1) and joint pressure (6) give a bounded correction times $V/\beta$ for the original normalization. Equation (3) transfers this estimate to the fixed restriction. Cauchy–Schwarz with $0\le w_R\le1$ bounds the exceptional probability in the positive integrals by $e^{-BVq^2/3}$. The crude slope cost $CV/u$ there is harmless. The multiplier is independent of $x$.

For $n=8\lceil N/8\rceil$ keep $\beta$ and the masses unchanged. The signed surface bound and both free grid errors together cost $C/N$ in density. Combining this with (3) gives density error below $\beta^{-K}$ for each fixed $K$ eventually. On the original side take left and right secants of width $\beta^{-3}$ in $\tau$. Their additive endpoints change by at most $2(1+m)\beta^{-3}<u/4$. The density errors divided by the width and the free curvature cost $C\beta^{-3}$ or less upon taking $K>6$. Convexity now gives the second bound in (1) without differentiating (3).

## The disk below the original quartic scale

Set $a=q/(1+\log\beta)$. Then $Na\to\infty$ and $a\sqrt\beta/\log\beta\to\infty$. The earlier quartic theorem assumes $a\ge q$. Here the projected event stays at $q$. At positive mass $a$, the inverse $G=D_W(a)^{-1}$ has norm at most $1/a$. With $K_h$ counting all singular slots through $h$, dyadic summation gives

$$
 \begin{aligned}
 a^5\operatorname{Tr}|G|^5
 &\le \sum_{\substack{j\ge0\\\mathrm{dyadic\ bands}}}2^{-5j}K_{2^{j+1}a}
 \le C_B V(32a^4+32q^4/31),\\
 K_{34a}&\le C_B V((34a)^4+q^4).
 \end{aligned}
$$

The positive trace bound integrated from $a$ to $3a/2$ costs at most $C_BV[a(1+\log\beta)/\beta+q^4\log(3/2)]$, with the first term in brackets exactly $q^4$. This is the cancellation of the logarithmic loss.

For $|z|\le32a$, skew filling changes the matrix by norm at most $a$ and rank at most $K_{34a}$ since $|z-a|\le33a$. After right multiplication by $G$ the filled matrix minus identity has norm at most $34$ and fifth singular moment at most $34^5 a^5\operatorname{Tr}|G|^5$. The scalar Taylor upper bound for $\log|1+w|$, Schur triangularization and diagonal contraction pay this fifth moment. Removing the filling from each of the four traced powers costs at most a constant times its rank. The log determinant carries the Pfaffian factor $1/2$. At the five real nodes the unfilled series converges with norm parameter at most $1/2$. Its polynomial has real coefficients by chirality Hermiticity. Interpolation on the fixed scaled disk $|(z-a)/a|\le33$ proves the claimed bound centered by the additive Taylor polynomial $f_a$.

On all fields the real floor $a^2<a$ is inactive throughout the interpolation interval. The transported log bound costs $C[(1+E)(1+\log\beta)^2+Va^8]$ with $E=S_W/4$. The third-difference trace bounds $K_h$ for $h\ge a$ with error $C(1+E)(1+\log\beta)^2$. Repeating the dyadic calculation and interpolation gives log cost $C[Va^4+(1+E)(1+\log\beta)^2]$. The doubled exponential has pure log mean $o(Vq^2)$. The normalization has the same allowance. Thus the exceptional contribution is at most $e^{-BVq^2/3}$. This proves (5) using no Ward witness or original restriction $a\ge q$.

## Zeros and the signs of the two averages

The disk $|z-a|\le24a$ lies inside (5) and $F(a)=1$. Jensen gives at most $CVq^4$ zeros through $12a$. Remove the Blaschke factors inside a zero-free boundary at radius $r\in(10a,12a)$. Their moduli are one on that boundary and at most one at $a$. Harnack applied to the upper bound minus the harmonic log modulus of the quotient gives absolute log cost $CVq^4$ through $5a$. Each denominator lies between $r^2/2$ and $3r^2/2$ in modulus. The free low waves contribute at most $CVa^4$ by dyadic summation of $1+|\log(|k|/a)|$ with count $CVh^4$, and the free fifth moment controls the remaining waves. For $x=e^y-1$ and $y_j=\log(1+z_j)$, the ratio $(x-z_j)/(y-y_j)$ is the segment average of the exponential, uniformly within $Ca$ of one. This proves (6) on $|x|\le3a$.

With $d=q^2$ and $|m|\le a$, the endpoints $\tau\pm2d$ stay inside (6) since $d/a\to0$. For a primitive $U$ of the tested function $H$, direct integration gives

$$
 \begin{aligned}
 d^2D_+H&=U(\tau+2d)-2U(\tau+d)+U(\tau),\\
 d^2D_-H&=U(\tau)-2U(\tau-d)+U(\tau-2d).
 \end{aligned}
$$

Both give $D_\pm H=1$ for $H(y)=y$. Every left increment is forward in $y$ and ends at or before $\tau$. Every right increment starts at or after $\tau$. Thus $D_-p\le p'(\tau)\le D_+p$ and $|D_\pm f-f'(\tau)|\le2CVd$.

For $H(y)=\log(|y-y_j|/a)$ put $b=\pm(y_j-\tau)/d$ with the corresponding direction. After the equal-length constants cancel,

$$
 dD_\pm H
 =\pm\left(\int_1^2\log|s-b|\,ds-\int_0^1\log|s-b|\,ds\right).
$$

For $|b|\ge4$ subtract $\log|b|$, leaving modulus bounded by $\log2$. Otherwise the positive part integrates to at most $2\log6$ and the negative part to at most $\int_{-1}^1-\log|s|\,ds=2$ by projection onto the real axis. The bound is uniform as zeros approach the axis. The error in (6) costs at most $CVq^4/d$ after averaging. Consequently

$$
 V^{-1}|p'(\tau)-f'(\tau)|
 \le C(d+q^4/d)=2Cq^2 .
$$

For $|m|\ge a$ the outer estimate costs at most $2Cq^3(1+\log\beta)\le C'q^2$. Finally the endpoint difference of $p'$ equals the integral of $p''$. Convexity gives its sign, and subtracting the free endpoint difference gives (2), including the refined endpoint costs across zero.

## Executed checks and limits

```sh
base=36ce74a7a737778b05084f694b233a6ea264ac56
rev=de376605897a5095b8678daaaafe5329297200ce
sub=n1/research/november_majorana_transfer_20261201
jt=n1/research/joint65_20261211
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_wilson_cap_slopes_dec13.py "$sub"/check_wilson_{gaussian_restriction,restricted_sign,compact_pressure}_dec12.py "$sub"/check_wilson_physical_zeros_dec13.py "$jt"/check_{joint_projected_residual,joint_two_sided_trace,thermal_mass_response,transported_resolvent,wilson_signed_comparison,wilson_quartic}_dec12.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. The immutable programs passed **31,158**, **104,330**, **25,218**, **18,036**, **53,590**, **27,015**, **6,282**, **97,803**, **124,318**, **10,164** and **8,264** checks in order.

I independently integrated 2,200 convex piecewise linear functions by exact trapezoids split at their corners. All **6,600** assertions passed. An extra minus on the left primitive would fail 2,196 cases. I also ran **4,788** exact reflection and distance checks through scaled imaginary height $2^{-1000}$, **1,050** scale checks and **2,940** nonnormal quartic, interpolation and rank checks. On $8^4$ two noncommuting rational links repeated by translation satisfy the support bound at $u=1/4096$. For both spin choices and $x/u=-3/4,-1,-5/4,1$, **131,095** rational and modular checks covered 32,768 Fourier blocks. Arithmetic modulo $786433$ tested the inverse identities. The gap and orientation use the analytic argument.

The bounds leave pointwise curvature at a specified signed Ward zero and physical tuning open. No interacting Haar integral was evaluated.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
