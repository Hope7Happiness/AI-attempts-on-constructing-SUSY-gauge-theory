# Analytic review of opposite Wilson masses in the positive-mass probability

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted both lines of (1), with (2)–(4) in their stated domains.** The anchor is the full all-antiperiodic probability at $+u$. At $-u$ the denominator keeps its original signed integration.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `36ce74a7a737778b05084f694b233a6ea264ac56` | `04557a0d8271be56552d6894259b27e5ddb46609` |
| Direct parent | `989566ca87608fd94b544f00b5bc3540cbbcd8e9` | `393f6878748dcff1b62139aec2681fe19b5735ef` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/51a7570ac633917022f47c6db32f93ea30908246) | `51a7570ac633917022f47c6db32f93ea30908246` | `bb13f574e5b342f1f6e102313b39dcdf72e79eed` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_opposite_masses_dec13.md` | `9d4d97b85562a49846040a8cabb13fce82035a99` |
| `check_wilson_opposite_masses_dec13.py` | `3cdef53e37e53f76761d54425ea8326eda4806c1` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `../joint65_20261211/joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/wilson_signed_comparison_dec12.md` | `1b60d1049d5084f067b900aaf554094ca3f539dd` |
| `simultaneous_spatial_tilt.md` | `3bf5c2fbd484382f8429b21eb852b336803b5820` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |

## Shifted trace and the two endpoints

Keep $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, $q=\beta^{-1/3}\le u\le1/2592$. The canonical transfer gives $Z_i(m)>0$ for $i=1,4$ throughout this compact interval of masses in $(-1,\infty)$. The original thermal and all-antiperiodic spin choices both retain the gauge holonomy. At positive mass the Wilson real part is at least $u$ on every field, and the normalized Pfaffian has positive leading sign since $(-1)^{6V}=1$. This gives the positive anchor without a pointwise assumption on the other sign.

The projected estimate supplies a single thermal event $\mathcal A$ for all real masses in the interval and both period parities, with $\mathbb P_{\rm g}(\mathcal A^c)\le e^{-BVq^2}$. For $A=\mathrm{chir}\,D_W(m)$ and $G_t=(A-it)^{-1}$ at $t>0$, cyclicity gives

$$
 \begin{aligned}
 4\partial_m F_m(t)
 &=\operatorname{Tr}(A^2+t^2)^{-1}
                  (A\,\mathrm{chir}+\mathrm{chir}\,A)
 =2\operatorname{Re}\operatorname{Tr}G_t\,\mathrm{chir},\\
 4\partial_t F_m(t)&=2t\operatorname{Tr}(A^2+t^2)^{-1}
 =2\operatorname{Im}\operatorname{Tr}G_t .
 \end{aligned}
$$

Here $F_m(t)=\operatorname{Tr}\log(A^2+t^2)/4$ uses all complex slots. The first trace test permits the spin contraction $\mathrm{chir}$, with $d=\max(q,m,0)\ge q$ at height $q$. Integrating over length at most $2u$ costs $C_BVu[(1+\log\beta)/\beta+q^3]$ after free subtraction. The second test at each end costs

$$
 C_B V[(q-\beta^{-1})/\beta+q^4\log(q\beta)]
 \le C_B Vu(1+\log\beta)/\beta .
$$

For the free thermal grid the squared symbol is at least $m^2+c|k|^2$ and the smallest temporal momentum magnitude is $\pi/N$. The count through height $h$ is at most $CVh^4$, giving inverse second moment at most $CV$ on either parity. Hence $0\le F_{m,\mathrm f}(\beta^{-1})-f(m)\le CV\beta^{-2}$ for $f(m)=\log P_m^{(1)}(1)$. This proves (2). The negative-mass interacting inverse is used only with positive shift.

## Seams, clipping and the reciprocal moment

Across any of the sixteen spin choices at most $8N^3$ sites change, so the rank change in $D_W$ is at most $96N^3$. Interlacing costs $CN^3\log\beta$ in both the regularized and clipped logs. Here and below this fits $CVu(1+\log\beta)/\beta$ since $\beta^{4/3}/N\to0$. The clipped factor $C_m^\eta(\beta^{-1})$ counts one value per skew pair. Each clipped value is at most the regularized square root. With singular gap at least $u/2>\beta^{-1}$ the floor is inactive and dyadic summation of the event count with the rank correction gives

$$
 \operatorname{Tr}(A^2)^{-1}
 \le C_B[V(1+q^4/u^2)+N^3/u^2]\le C'_B V .
$$

The regularization then adds at most $C_BV\beta^{-2}$ to $\log|P_m^\eta|$. This proves (3) using the gap at $+u$ and proves its reverse when the stated gap and positive orientation hold at $m$.

The all-period extension in §2 of the signed comparison applies to the fieldwise transported determinant on the full compact real interval. Its small-mass source theorem is unnecessary here. The shifted grid, centered paths and range-one stencil permit either parity. With $E$ the sum of face deficits, that estimate plus rank interlacing bounds both centered logs in absolute value by

$$
 C[(1+E)(1+\log\beta)^2+V\beta^{-4}+N^3\log\beta].
$$

The pure half-coupling moment costs at most $9V\log2$ in log by halving each orientation once. Hölder gives $C_pV(1+\log\beta)^2/\beta=o(Vq^2)$ for the log moment of every fixed positive multiple of this bound. At $+u$ the floor is inactive. The same bound therefore controls the reciprocal, and Cauchy–Schwarz gives the lower normalization from the reciprocal upper moment.

More explicitly the left side of (4) equals

$$
 \frac{\mathbb E_{\rm g}\!\left[
 \mathbf1_{\mathcal A^c}
 (e^{-f(m)} C_m^\eta(\beta^{-1}))^p
 (e^{-f(+u)} P_{+u}^{(4)})^{1-p}\right]}
 {\mathbb E_{\rm g}[e^{-f(+u)}P_{+u}^{(4)}]} .
$$

Cauchy–Schwarz with the pure indicator bounds its log by $-BVq^2/2+o(Vq^2)\le-BVq^2/3$, including $p=0$ and $p>1$. Together with (3) at $p=1$ and $|P_m^\eta|\le C_m^\eta$, this proves the upper pressure bound.

## Signed lower bound and period transfer

For $8\mid N$, put $R=u/2048$. Then $R\le1$, $\beta R^2\ge\beta^{1/3}/2048^2\ge128$ eventually. The Gaussian comparison retains the all-antiperiodic canonical trace at both masses. For the difference of face kernels the sign comes from taking a transfer direction transverse to the marked face and inserting its nonnegative spatial multiplier. In particular the integrated inequality $Z_4(-u;k)\ge Z_4(-u;k_R)$ precedes any deletion of configurations.

On the restricted support every fundamental face chord is at most $R<1/960$. The untwisted thermal index is divisible by four. The Wilson gap along seam interpolation at mass $-1$ preserves the inertia, and the segment to $-u$ has gap at least $\sqrt{1-60R}-(1-u)\ge u-60R\ge u/2$. The normalized sign is $(-1)^{(n_--6V)/2}=1$, since the complex negative rank $n_-$ differs from $6V$ by a multiple of four. This verifies the hypotheses of the restricted comparison for spin choice 4.

With the face multiplier $w_R$ and $D=C\beta^{1536}e^{-c\beta R^2}$, $D/q^2$ and $D\beta/u$ both tend to zero. The positive anchor and (4) yield

$$
 \mathbb E_{+u}^{(4)}[w_R\mathbf1_{\mathcal A}]
 \ge e^{-VD}-e^{-BVq^2/3}\ge\tfrac12 e^{-VD}.
$$

This uses $Vq^2\to\infty$ and allows $VD$ to grow. The restricted integrand is nonnegative. Its contribution on $\mathcal A$ and the reverse of (3) give

$$
 \log\frac{Z_4(-u;k)}{Z_4(+u;k)}
 \ge f(-u)-f(+u)-C_BVu(1+\log\beta)/\beta-VD-\log2 .
$$

For arbitrary $N$, take $n=8\lceil N/8\rceil$ at the same $u,\beta$. The ratio $\beta/\log n$ remains in a compact positive interval. The signed surface estimate compares both thermal log densities to the same infinite-volume density at cost $C/N$. At each side spin comparison adds at most $72/[(1+m)N]$ per site. The free shifted-grid error is at most $C/N$ by the integrable $C/|k|$ log gradient. Transferring the **densities** and multiplying by $V$ costs $CV/N$. For $m=+u$ the spin comparison alone suffices. This proves the first line of (1). Inserting that lower normalization to power $p$ in the sum of (3) on the event and (4) off it proves the second line.

## Executed checks and limits

```sh
base=36ce74a7a737778b05084f694b233a6ea264ac56
rev=51a7570ac633917022f47c6db32f93ea30908246
sub=n1/research/november_majorana_transfer_20261201
jt=n1/research/joint65_20261211
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_wilson_opposite_masses_dec13.py "$sub"/check_wilson_{gaussian_restriction,restricted_sign,signed_marks}_dec12.py "$jt"/check_{joint_projected_residual,joint_two_sided_trace,thermal_mass_response,transported_resolvent,wilson_signed_comparison}_dec12.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. The programs passed **57,668**, **104,330**, **25,218**, **36,686**, **27,015**, **6,282**, **97,803**, **124,318** and **10,164** checks in order. After matching the pressure checker and manifest to their immutable blobs, `python3 -I -B "$sub/check_wilson_signed_pressure_dec12.py" --source-root "$PWD"` passed **337** checks including nine source digests.

Independently, **255** modular checks at prime $65521$ tested both shifted trace derivatives on the full $972$-coordinate Wilson matrix. I used noncommuting links, thermal, all-antiperiodic and periodic seams, masses $0,\pm1/8192$ and heights $1/8192,1/8192^3$. Free Fourier inversion and a finite-rank determinant reduction checked the algebra. Rational checks covered **3,800** anchor assertions with 200 strict signed cancellations and 1,400 event moments including fractional powers, **1,122** scale and period assertions and **814** floor assertions. No interacting Haar integral was evaluated.

For $u=\beta^{-\alpha}$, the ratio of the new per-site cost to $\beta^{-221/220}$ is $(1+\log\beta)\beta^{1/220-\alpha}$, tending to zero for $1/220<\alpha\le1/3$. Joint face tails under the positive anchor and a cutoff-independent absolute-to-signed comparison remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
