# Independent technical review of relative high restoration in the overlap integral

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), reciprocal size comparisons and the stated sufficient growth ranges on the corrected successor. No scientific correction required.** A bounded endpoint suffices for the stated absolute convergence. This argument supplies no bound on the original low integral.

I found a 41-character high row trace identifier on line 12 of the original manuscript, Git blob `043f6ecce9e31140a2737344109ef76b53d7235b`, SHA-256 `80f766ef7f16f3d5ec3e0b6b27668e8ac435275f1920c860aaf63104c4541bb2`. The successor replaces that one identifier with the actual high row trace blob. The checker and every other byte agree. The exact change appears below.

I previously authored geometric transport §2, used transitively through high row trace §2, and reviewed saturated rows, complex high modes, weighted phase, degree phase and scalar difference. I use sparse carry and high row trace as separately reviewed estimates by reference to the reviews of `/root/scope`. I checked the compression, exceptional integral, real path, reciprocal comparisons and width exponents for this step independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `96d601d6f07390f0d1c848af32c4023ecf9e216e` | `ee2e83ccb2cb7daef58253aab5e55b4b92505dce` |
| Saturated rows | `4184fc8d8dab3e51dde1201efa76e87450bbc7fc` | `9299ba914d3fb237608a70804f1255421af9009f` |
| Quadratic scalar restoration | `3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4` | `f96fe740195c08132628ba031840a94502fb7e6e` |
| Complex high modes | `4ddf360bb9818ac302ef5bd71086872edf52b286` | `8e07f8430a651983ac835b2c0add5837bffbf81e` |
| Degree comparison | `64f4ce9767286042e7615fd73658cb36eda2b22c` | `80958af18e0c0c6d07e7123339a139166bcd22eb` |
| Weighted phase | `2ff6288984423f8d84a760f33e7499acd6667c48` | `0a58a9df5fba4c49acc62a9eae8def58b2109c6b` |
| Weight supremum | `ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5` | `3b1cef999b94d3b02232c752323976f1a6d51e91` |
| Degree phase | `8a05ef5e119595288d75be637266d2c619ef0b14` | `f80f1b3af866c1ccf413fdeddb5b962282630b22` |
| Scalar difference | `022ed03473978426b2253626ce1ea186118eb62e` | `bb35a1d1a1770698a8a4eeadae16fbd338b7d83e` |
| Sparse carry | `ad534c24702635ef02c30a0d9a925d87614678ca` | `9f4b018136b8cf6567064cd208cb6c7b100f1fc3` |
| High row trace | `301da460d156d94c65baea569ca243dfa3d4b7e7` | `5dd7fe277f96ae0beadde522d60c7dec3e6075d9` |
| Original relative restoration | `f5c0797199a59626c4e172aeaecaac0492854eae` | `cbbc756b8b6e34717260170051eedd2e6e42d5b2` |
| Corrected successor under review | `156572530fc0d866b7951735cf07677eb0ee716f` | `3180b158ea01507f101f97fe9a07698902c2521e` |

The rows form the consecutive chain from input main. Paths below are relative to `n1/research/overlap_adjoint_20261205`. The first two files were introduced in the original relative restoration commit. Only the first changed in the successor. From coefficient laws onward the blobs also agree with input main. All ten identifiers in the corrected manuscript match the input main commit and the nine cited blobs.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_relative_high_restoration_dec13.md` | `ca7313a6b2160d5936196c3b457aaf3ebc0aa319` | `ba8ab66f1b5e2cced088c2165b043605daa0fa3e00a32d5caf8c759ddb44fe60` |
| `check_overlap_relative_high_restoration_dec13.py` | `c565f99f3a9b1426a66bfd40b3ec494657a801f5` | `dca4e0e5bfc216d850728fb23a6b2e8a8e2aba82d047ddac6d09d266bdc90b3c` |
| `overlap_high_row_trace_dec13.md` | `01acb663e0ebae9e9586416a7209c520889d170a` | `5029aee4d32c9dfa37639578658eb0fcf571fa8d342997bf750e38722fb10565` |
| `overlap_sparse_carry_dec13.md` | `3294ac35bc172805bd4b5e6725e3c7c528970d4a` | `23405ba8386a010b3602b711ae653c3e6afac6c265f85b5adc0f743fa1e35012` |
| `overlap_scalar_difference_dec13.md` | `4a2d1efdc6bb0cde5e3aa816ab7e4533325f6a7d` | `e1291dc86839232a645f7a35394514c7b60d13779cacd4b1e20710931d81018f` |
| `overlap_degree_phase_dec13.md` | `e3cac9f9a499c07975781883066a28904b7003ec` | `33401fbbd71aca48712792f983d2709308da5ffa93e703bc4d2f64ee2c68d77e` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_weighted_phase_dec13.md` | `ffd95467b92ed25d5cc8d2b91951e63679ef0f14` | `23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879` |
| `overlap_quadratic_restoration_dec13.md` | `3884d7539f9c773d7aea2d245f5d59cf9ec483e9` | `db842f617acf45ebdd14caae1dae06a16936fc2df565aa040c54e5b68f69a5e7` |
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_ordinary_degrees_dec13.md` | `267cf8fcbc8ae51faf3076381eb5244caede2cf7` | `ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `onsite_axial_sources.md` | `39d638ac8608e7137b3beb9999f097246f63d3ce` | `1651163646a9004c0aa3f19a8eb456526a2d076461f925b6b65f055aa04bd6b5` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `two_sided_low_mode_count.md` | `d99972aa42c991a3c4990bc64b7ed5df99848bba` | `f982e1cfdb4a1f41908a8259c8fd010016ef997acee9e0c4724192a49ddc96fc` |
| `overlap_two_ended_decay_dec13.md` | `6a866324a375f8ae6569917aa83042b810381fd7` | `bd618406ebfba5cc6c0d19af563ea4794bbfcd07b396eaf98d3a4a4fb3e4be40` |

KaTeX 0.16.21 parsed all 11 displayed and 93 inline expressions in each manuscript revision in strict mode.

## Compression and exceptional integral

Use the full thermal adjoint half overlap $D$ on $N=32\cdot3^i$, $V=N^4$, with periodic links and spatial spin, antiperiodic time spin, original positive Majorana exponent, doubled auxiliary division and smooth collar $d\mu_\beta$. Keep $\beta/\log N$ in a fixed compact positive interval, $s=\beta^{-221/220}$ and ternary $\beta^{221/440}\le b\le N/32$. There are $R=6(N/b)^4$ terminal pairs. The tested rows $Q$ retain $2R'$ coordinates, $0<R'\le R$.

For threshold $0<h\le1$ the high compression $K_{\rm hi}$ of $D^{-1}-1$ above $h$ has operator norm at most $1/h$. At $\rho=b^{-1}+\beta^{-441/1100}$, high row trace (2) gives a full trace norm at most $C_B R\min(1,\rho/h)/h$ except on $\mathcal B$ of pure gauge probability at most $e^{-BVs}$. Compression contracts trace norm and the rank bound on tested rows gives $2R'/h$. Thus with $\theta=\min(1,R\rho/(R'h))$,

$$
 \begin{aligned}
 \min(R',R\min(1,\rho/h))&=\min(R',R\rho/h)=R'\theta,\\
 \|K_{\rm hi}\|_{\rm tr}&\le C_B R'\theta/h,\\
 \|K_{\rm hi}\|_{\rm HS}^2
 &\le\|K_{\rm hi}\|_{\rm op}\|K_{\rm hi}\|_{\rm tr}
 \le C_B R'\theta/h^2 .
 \end{aligned}
$$

This proves (3) on the same event for every subset. Here the trace norm sums singular values and the squared Hilbert–Schmidt norm sums their squares.

At $x_b=2/(b+1)$ write $p(x_b),p_h(x_b)$ for the two insertions at $x_b Q^TQ$ with the original high vacuum factors included in the low one. The vacuum is $p_0$. In a real frame extending the prescribed rows, exterior marks §§1–2 and massless visibility §2 give nonnegative coefficients in the independent block masses. Raise each omitted block mass from zero to $x_b$. On the low side the remaining high quartet of squared singular value $v_i$ contributes $v_i$. Raising it to $v_i+x_b^2(1-v_i)$ increases the product. With $1$ acting on the entire fine space,

$$
 p_0\le p(x_b),p_h(x_b)\le p(x_b\,1).
$$

For the ordinary degree $2a$ at unit weights the coefficient Hilbert norm $N_a$ is divided by $s_b^a\sqrt{\binom{R'}a}$, $s_b=(1+b^{-1})/2$. The ordinary degrees (1) multipliers are probabilities between zero and one, with the vacuum term retained. Each $N_a$ therefore lies between $p_0$ and its corresponding endpoint scalar. All-weight supremum (1) bounds each full source at finite nonnegative weights $W$ by that endpoint scalar times the contact norm $\|G(W)\|_1$. The latter is at least one. Both errors are bounded by $2p(x_b\,1)$, including at $p_0=0$. The weight supremum is measurable by continuity and a countable dense set of finite rational profiles.

Write $Z_x$ for the homogeneous mass integral at $x1$, $Z_{\rm g}$ for the pure gauge integral and $\mathbb P_{\rm g}$ for the latter probability. Coefficient laws (3) uses the homogeneous pressure and second moment uniformly in real mass. For free thermal quartets $v_{i,\rm f}$, the antiperiodic half-grid in thermal mass response §2 bounds the inverse squared singular value sum by $CV$. Hence for the free Pfaffian $p_{x,\rm f}$,

$$
 \log\frac{p_{x,\rm f}}{p_{0,\rm f}}
 =\sum_{\substack{1\le i\le3V\\\mathrm{free\ quartets}}}
   \log\left(1+x^2\frac{1-v_{i,\rm f}}{v_{i,\rm f}}\right)
 \le CVx^2 .
$$

The pressure coefficient obeys $|a(x)-a(0)|\le Cx$. At the required mass,

$$
 \begin{aligned}
 x_b^2&\le4s,&x_b/\beta&\le 2\beta^{-219/440}s,\\
 \log(Z_{x_b}/Z_0)&\le CV(x_b^2+x_b/\beta+s)\le C_1Vs,\\
 \mathbb E_{\rm g}\left[
  \left(\frac{Z_{\rm g}p(x_b\,1)}{Z_{x_b}}\right)^2
 \right]&\le e^{C_2Vs}.
 \end{aligned}
$$

Cauchy–Schwarz gives the exceptional bound without dividing by the fieldwise vacuum.

$$
 \frac{2}{Z_0}\int_{\mathcal B}p(x_b\,1)\,d\mu_\beta
 \le 2\frac{Z_{x_b}}{Z_0}
 e^{C_2Vs/2}\mathbb P_{\rm g}(\mathcal B)^{1/2}
 \le 2e^{(C_1+C_2/2-B/2)Vs}\le e^{-Vs}.
$$

Fix $B>2C_1+C_2+2$ after obtaining the two mass constants. Since $Vs\to\infty$, the strict slack absorbs the factor two. This proves (4) for both errors at fixed width even for field-dependent choices of subsets and weights. No counting factor or exact mass-order matching enters.

## Real path and individual degrees

Let $2r=\dim\ker D$. A deficient image under $Q$ forces both polynomials to vanish. At full image use the compressed low and high matrices $L,E$ of scalar difference on $(Q\ker D)^\perp$, both including $x_b$. For $X=L+tE$, $0\le t\le1$, the scalar $P(t)$ is a positive constant times $\det(1+X^\dagger X)^{1/4}$ with endpoints $p_h(x_b),p(x_b)$. Anti-Hermiticity and cyclicity make the trace in the derivative real. For $A=R'\theta x_b/h$,

$$
 \begin{aligned}
 |(\log P)'|
 &=\tfrac12\left|\operatorname{Tr}
   [(1+X^\dagger X)^{-1}X^\dagger E]\right|\\
 &\le\tfrac12\sup_{y\ge0}\frac{y}{1+y^2}\|E\|_{\rm tr}
 \le \tfrac14 x_b\|K_{\rm hi}\|_{\rm tr}\le CA .
 \end{aligned}
$$

Here $y$ ranges over possible singular values. The speed of the quotient $F(t,W)/(P(t)\|G(W)\|_1)$ is at most $\sqrt{e/2}\|E\|_{\rm HS}\le CA$ by scalar difference (2), with $e$ the natural exponential base. Each divided endpoint has norm at most one. Subtracting first with the smaller endpoint prefactor gives

$$
 \begin{aligned}
 \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}
 &\le |P(1)-P(0)|+CA\min(P(1),P(0))\\
 &\le(e^{CA}-1+CA)\min(P(1),P(0))\\
 &\le(e^{2CA}-1)\min(P(1),P(0)).
 \end{aligned}
$$

This bound is uniform in $W$. For common weights $W=w1$ the contact-divided lengths tend to the two scalars as $w\to\infty$. The reverse triangle inequality bounds their absolute difference by the supremum at each field. Integration bounds the absolute difference of their integrals as in (1). Fatou also gives the lower bound along any deterministic sequence $w\to\infty$ after taking the lower limit of integrated errors.

For $a<r$ the degree vanishes and for $a=r$ it is constant. For $r<a\le R'$ write $m=a-r$, $n=R'-r$. At each fixed real $t$ the compressed skew matrix $(1+X)C^{-1}$ with charge $C$ has positive pair sizes $d_i\ge1$. The complete pairs in the degree calculation carry weights $w_i=d_i^2$. With $e_m$ the elementary symmetric polynomial and a hat removing the indicated pair, the inclusion probability $p_i$ of pair $i$ satisfies

$$
 \frac{p_i}{d_i^2}=
 \frac{e_{m-1}(w_{\widehat i})}{e_m(w)}\le\frac mn,\qquad
 \sum_{i\ \mathrm{pairs}}p_i=m .
$$

Indeed $m e_m(w_{\widehat i})\ge(n-m)e_{m-1}(w_{\widehat i})$ by counting extensions with weight at least one. Adding the term $w_i e_{m-1}(w_{\widehat i})$ to $e_m(w_{\widehat i})$ gives the bound also at $m=n$.

Use the same fixed unitary skew congruence for the derivative $EC^{-1}$, whose complete-pair upper entries are $b_i$. The derivative parallel to the degree vector uses only complete pairs. Its real part is the log-length derivative after division by the squared length in the inner product. Counting both skew entries gives the first estimate below. For the second, pair the derivative with an operator of norm one formed of unit skew blocks with the phases of $b_i$, allowing any phase at zero. Trace duality gives

$$
 2\sum_{i\ \mathrm{pairs}}|b_i|^2\le\|E\|_{\rm HS}^2,
 \qquad 2\sum_{i\ \mathrm{pairs}}|b_i|\le\|E\|_{\rm tr}.
$$

Consequently,

$$
 \begin{aligned}
 |(\log N_a(F(t)))'|
 &\le\sum_{i\ \mathrm{pairs}}\frac{p_i}{d_i}|b_i|\\
 &\le\min\left(
  \sqrt{\sum_{i\ \mathrm{pairs}}p_i}
  \sqrt{\sum_{i\ \mathrm{pairs}}\frac{p_i}{d_i^2}|b_i|^2},
  \sqrt{\frac mn}\sum_{i\ \mathrm{pairs}}|b_i|\right)\\
 &\le\min\left(\frac{m}{\sqrt{2n}}\|E\|_{\rm HS},
      \frac12\sqrt{\frac mn}\|E\|_{\rm tr}\right).
 \end{aligned}
$$

This proves (5). Since $m/n\le a/R'$ and $m\le a$, (3) bounds these two costs by $C(x_b/h)a\sqrt\theta$ and $C(x_b/h)\sqrt{aR'}\,\theta$. The degree unit vector $u_a(t)$ has speed from degree phase (2)–(3),

$$
 \|u_a'(t)\|_1
 \le\sqrt{\frac{m}{2n}}\|E\|_{\rm HS}
 \le C\frac{x_b}{h}\min(\sqrt{a\theta},\sqrt{aR'}\,\theta).
$$

The second option uses $\|E\|_{\rm HS}\le\|E\|_{\rm tr}$. At $m=n$ the unit speed is zero. Thus the log length and unit speed both cost at most $C A_a$ with $A_a=(x_b/h)\min(a\sqrt\theta,\sqrt{aR'}\,\theta)\le A$. The identical smaller-prefactor subtraction works in the fixed degree since its contact divisor is independent of $t$.

## Physical sizes and width ranges

Write $T,T_h$ for the two integrated scalar sizes and $\mathcal N_a$ for the integrated degree norm, all against $d\mu_\beta/Z_0$. Each endpoint size is at least one. The integral of a minimum is bounded by the minimum of the integrals. Using (4) on the complement proves (1) and (2), with a common enlarged constant. The triangle inequality for the two degree lengths then gives

$$
 \begin{aligned}
 \max\left(T/T_h,T_h/T\right)-1
 &\le\frac{\int\sup_W\|F(W)-F_h(W)\|_1/\|G(W)\|_1\,d\mu_\beta}
             {Z_0\min(T,T_h)}
 \le e^{CA}-1+e^{-Vs},\\
 \max\left(\frac{\mathcal N_a(F)}{\mathcal N_a(F_h)},
           \frac{\mathcal N_a(F_h)}{\mathcal N_a(F)}\right)-1
 &\le\frac{\mathcal N_a(F-F_h)}
  {\min(\mathcal N_a(F),\mathcal N_a(F_h))}
 \le e^{CA_a}-1+e^{-Vs}.
 \end{aligned}
$$

Bounded exponent gives reciprocal boundedness. Vanishing exponent gives relative convergence in either denominator. A bounded endpoint suffices for absolute convergence under that same vanishing condition.

At fixed $0<h<1$ and $R'=R$, the width lower bound gives

$$
 \frac{221}{440}-\frac{441}{1100}=\frac{223}{2200},\qquad
 \beta^{-441/1100}\le\rho\le
 (1+\beta^{-223/2200})\beta^{-441/1100}.
$$

Eventually $\theta=\rho/h$. Using $1/b\le x_b\le2/b$,

$$
 \frac{6N^4\beta^{-441/1100}}{h^2 b^5}
 \le A=\frac{12N^4\rho}{h^2 b^4(b+1)}
 \le\frac{24N^4\beta^{-441/1100}}{h^2 b^5}.
$$

Widths between fixed positive multiples of $N^{4/5}\beta^{-\gamma}$ therefore give the exponent $5\gamma-441/1100$, negative for $\gamma<441/5500$. At $b=N/32$ the relative bound is at most $C_h\beta^{-441/1100}/N$, since $e^{CA}-1\le CAe^{CA}$ and $Vs$ dominates $\log N+(441/1100)\log\beta$.

For all weighted unit vectors, each unit-weight degree vector and the source divided by its own scalar and contact norm, the good-event difference is bounded by $C(x_b/h)\sqrt{R\theta}$ by weighted phase, degree phase and scalar difference. Its square costs at most $C_hN^4\beta^{-441/1100}/b^6$. Widths between fixed positive multiples of $N^{2/3}\beta^{-\gamma}$ give $6\gamma-441/1100<0$ for $\gamma<441/6600$. In either endpoint scalar probability (4) and the norm bound of two give an exceptional contribution at most $2e^{-Vs}$. These ranges are sufficient. They establish neither necessary thresholds nor an interacting continuum limit.

## Reproduction

Run this block at the repository root under Python 3.13.2.

```sh
set -e
rev=156572530fc0d866b7951735cf07677eb0ee716f
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
git diff --no-color --no-ext-diff --full-index --unified=0 "$rev^" "$rev" -- "$sub/overlap_relative_high_restoration_dec13.md"
git rev-parse "$rev:$sub/overlap_high_row_trace_dec13.md"
for f in overlap_relative_high_restoration_dec13.md check_overlap_relative_high_restoration_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_relative_high_restoration_dec13.py" | python3 -I -B -
```

```text
156572530fc0d866b7951735cf07677eb0ee716f 3180b158ea01507f101f97fe9a07698902c2521e f5c0797199a59626c4e172aeaecaac0492854eae
M n1/research/overlap_adjoint_20261205/overlap_relative_high_restoration_dec13.md
diff --git a/n1/research/overlap_adjoint_20261205/overlap_relative_high_restoration_dec13.md b/n1/research/overlap_adjoint_20261205/overlap_relative_high_restoration_dec13.md
index 043f6ecce9e31140a2737344109ef76b53d7235b..ca7313a6b2160d5936196c3b457aaf3ebc0aa319 100644
--- a/n1/research/overlap_adjoint_20261205/overlap_relative_high_restoration_dec13.md
+++ b/n1/research/overlap_adjoint_20261205/overlap_relative_high_restoration_dec13.md
@@ -12 +12 @@ Use [high row trace (1)–(2)](overlap_high_row_trace_dec13.md)
-**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba10**, the full thermal adjoint
+**01acb663e0ebae9e9586416a7209c520889d170a**, the full thermal adjoint
01acb663e0ebae9e9586416a7209c520889d170a
ca7313a6b2160d5936196c3b457aaf3ebc0aa319
ba8ab66f1b5e2cced088c2165b043605daa0fa3e00a32d5caf8c759ddb44fe60  -
c565f99f3a9b1426a66bfd40b3ec494657a801f5
dca4e0e5bfc216d850728fb23a6b2e8a8e2aba82d047ddac6d09d266bdc90b3c  -
Overlap relative high restoration: 22730 exact checks passed
```

The independent calculation uses SymPy 1.14.0. In a three-block example each eigenvalue $(1+i\kappa)^{-1}$ and its conjugate occur twice in a spin quartet. A missing parameter denotes an exact zero quartet. The positive mass insertion for real block mass $M$ is $|\det(D+(1-D)M)|^2$ on the three reduced slots. The high block has $\kappa=1$ and squared singular value $1/2$. At $h=1/2$ the other two blocks are low. Replacing the high eigenvalue by one and retaining its original scalar tests the low insertion.

In the code the real block matrix X represents the compressed skew contribution with four singular slots per block eigenvalue. P projects off the forced image. The determinant squared in the degree generator counts two skew pairs per remaining block. The test includes deficient images, noncommuting compressions, both endpoint laws at each width, sparse tests and exact threshold arithmetic.

```python
from collections import Counter
from itertools import combinations, product
from math import prod
from sympy import I, Matrix, Rational as Q, diag, eye, expand, symbols, zeros

hits = Counter()
def check(k,b):
    if not b:
        raise AssertionError((k,hits))
    hits[k] += 1

# Three four-spin blocks. The two conjugate eigenvalues in each
# block occur twice. None denotes an exact zero quartet.
t,y = symbols("t y",real=True)
O = Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3
def mass(k,M):
    D = diag(*(0 if a is None else 1/(1+I*a) for a in k))
    z = expand((D+(eye(3)-D)*M).det())
    return expand(z*z.conjugate())
def datum(k):
    return 0 if k is None else Q(1,1+k*k)

laws = []
noncommuting = 0
for b in (3,9):
    x = Q(2,b+1)
    for frame,k0 in product((eye(3),O),(None,2)):
        k = (k0,3,1)
        lo = (k0,3,0)
        vac = prod(datum(i) for i in k)
        hom = mass(k,x*eye(3))
        check("quartets",hom==prod(datum(i)+x*x*(1-datum(i)) for i in k))
        for size in (1,2,3):
            for S in combinations(range(3),size):
                U = frame[list(S),:]
                M = x*U.T*U
                p,h = mass(k,M),mass(lo,M)*datum(1)
                check("domination",vac<=p<=hom and vac<=h<=hom)
                laws.append((vac,hom,p,h))
                r = 2 if k0 is None else 0
                image = (U[:,0].T*U[:,0])[0]
                if r and not image:
                    check("lost",p==h==0)
                    continue
                P = eye(size)-U[:,0]*U[:,0].T/image if r else eye(size)
                scale = (x*image)**r*prod(datum(i) for i in k if i is not None)
                low = x*P*U*diag(k0 or 0,3,0)*U.T*P
                high = x*P*U*diag(0,0,1)*U.T*P
                noncommuting += int(low*high!=high*low)
                X = low+t*high
                gram = (P+X*X).applyfunc(expand)
                top = expand(scale*(eye(size)+X*X).det())
                check("top endpoints",top.subs(t,0)==h and top.subs(t,1)==p)
                gen = expand((eye(size)+y*gram).det()**2)
                n = 2*size-r
                check("degree",gen.as_poly(y).degree()==n)
                # The high block is nonnegative on block labels, with
                # four singular slots per eigenvalue of that block.
                tr = 4*high.trace()
                hs2 = 4*(high*high).trace()
                check("compression",0<=hs2<=tr*x<=4*x*x)
                for j in (Q(0),Q(1,2),Q(1)):
                    slope = top.diff(t).subs(t,j)/top.subs(t,j)
                    check("log top",abs(slope)<=tr/4)
                    for m in range(n+1):
                        coeff = gen.coeff(y,m)
                        g = coeff.diff(t).subs(t,j)/(2*coeff.subs(t,j))
                        if m==0:
                            check("kernel",g==0)
                        else:
                            check("HS",2*n*g*g<=m*m*hs2)
                            check("trace",4*n*g*g<=m*tr*tr)
                        if m==n:
                            check("top derivative",g==slope)
check("noncommuting example",noncommuting>0)

# Pure, massive and original massless units on a finite positive measure.
for group,shift in product((0,1),(0,2,7)):
    block = laws[28*group:28*(group+1)]
    weights = [1+((i+1)*(shift+1))%11 for i in range(len(block))]
    weights = [Q(i) for i in weights]
    expectation = lambda values: sum(q*x for q,x in zip(weights,values))/sum(weights)
    vac,massive,p,h = zip(*block)
    Z0,Z = expectation(vac),expectation(massive)
    T,H = expectation(p)/Z0,expectation(h)/Z0
    absolute = expectation([abs(a-b) for a,b in zip(p,h)])/Z0
    check("signed comparison",Z>=Z0>0 and T>=1 and H>=1)
    check("both directions",max(T/H,H/T)-1<=absolute/min(T,H))
    density = [a/Z for a in massive]
    for event in ([int(a==0) for a in vac],[int(bool(a>c)) for a,c in zip(p,h)],
                  [int(i%3==0) for i in range(len(block))]):
        exceptional = expectation([k*(a+c) for k,a,c in zip(event,p,h)])/Z0
        cost = expectation([a*a for a in density])*expectation(event)
        check("density transfer",exceptional**2<=4*(Z/Z0)**2*cost)

# Rank interpolation, including very sparse tests and tiny theta.
for R in (6,96,1536):
    for r0 in sorted({6,max(6,R//2),R}):
        for rho_h in (Q(1,10000),Q(1,5),Q(2)):
            theta = min(Q(1),R*rho_h/r0)
            check("subset",r0*theta==min(r0,R*min(1,rho_h)))
            for a in range(1,r0+1):
                bound = min(a*a*theta,a*r0*theta**2)
                check("relative",bound<=(r0*theta)**2)
                check("unit speed",min(a*theta,a*r0*theta**2)<=bound)
s = Q(221,220)
tau = Q(441,1100)
check("pressure margins",2*(s/2)==s and 1+s/2-s==Q(219,440))
check("trace margin",s/2-tau==Q(223,2200))
for alpha,k,floor in ((Q(4,5),5,Q(441,5500)),(Q(2,3),6,Q(441,6600))):
    check("rank threshold",4-k*alpha==0 and k*floor==tau)
    for shift in (-1,0,1):
        gamma = floor+Q(shift,10000)
        check("strict exponent",k*gamma-tau==Q(shift*k,10000))
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'quartets': 8, 'domination': 56, 'top endpoints': 50, 'degree': 50, 'compression': 50, 'log top': 150, 'kernel': 150, 'top derivative': 150, 'lost': 6, 'HS': 396, 'trace': 396, 'noncommuting example': 1, 'signed comparison': 6, 'both directions': 6, 'density transfer': 18, 'subset': 21, 'relative': 7398, 'unit speed': 7398, 'pressure margins': 1, 'trace margin': 1, 'rank threshold': 2, 'strict exponent': 6}
Independent exact checks 16320
```

The 22,730 submitted and 16,320 independent exact checks total 39,050. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
