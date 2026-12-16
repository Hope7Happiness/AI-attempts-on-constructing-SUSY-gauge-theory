# Independent review of the lower spectral height in the Wilson mass comparison

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(5) at `990fae6c609b0439a9e66ec1758216051ed80b04` given the pinned pure-gauge estimates.** No blocking defect found. The event is for a deterministic mass modulus and the pure Wilson probability. The conclusion compares two regularized log determinants on the same links. A lower bound on the actual signed negative-mass integral remains separate.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the full cells, logarithmic supports, reflected sign and sparse penalty estimates and contributed upstream geometric transport to the separate adjoint overlap workstream. This review covers the two files added at the head. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

I checked the sole-parent chain from input main. Each listed project input agrees at input main, parent and head. The local center, strip and projected residual also match the blobs at the historical revisions `5891c1ac611f49f0e2107f53f67dbdea5214dbe5`, `6e5b6762b4bffa3de8b90c625bcbe481766b7842` and `4c2e1fa2ab6ae98d240138b217c1178c38273a70` respectively. Paths are relative to `n1/research/november_majorana_transfer_20261201`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reflected sign | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Products | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |
| Penalty | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `00c89988a1a9bf46f61f7183b6607bad997737c0` | `8866f21e591c38bbfc4318b8866e41f6a24348b687c475cb2d974d32942326dd` | `5200a2af613b20fe1a3bff4144de56e6a5291b913787f6a08843f4153c3cecc7` |
| Larger chart | `5874bea49aa2bddbbb845a487aa71e9b32dae49f` | `8e3f32294f60f9fe6ca1e6f13a5210452e6f69e7` | `46e3f0932f1275a18eda6de1ad89f1641ff59efd4365ff27bd5ae13e3aac6325` | `58b22b52600c0319b119fb5f7a698bf0bca5f06e3b8426f4b44da0e13529351d` |
| Sole parent | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `b5cff35b2ea25a581524ca5c645d93d226da0220` | `ef97a5ef04bb75a085ca790c2405c36c8230013f15b834c559fe49a8eb26447f` | `7e78d9804dca56363c64bf7e81f5b78cc31cfcacf18d77e7db7e3dbdc3ecba6a` |
| Reviewed | `990fae6c609b0439a9e66ec1758216051ed80b04` | `3bd27ba55d09b721aee278d6776f226f006dfa1c` | `33c749ed2a5215de47efba8d8a5c5457d8c4a12711102940a9e51869437a2038` | `3a210e1449d9180ca01350a7885f297824a850bde0adb0e015c16b0f32855d3f` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `wilson_lower_height_dec16.md` | `54b218aff244349d132f813600bd207c6e2c00be` | `2a729bba3fcd72c2e5b80f33ee7c6e7037a7c1e0e29d8bd3944ad13c893c63ad` |
| `check_wilson_lower_height_dec16.py` | `b676aabbaa6e325aa8de1f2815f37a246c171a2a` | `1ad45b367cb2b4ff540aaf56d7dfb75e50a392a632a20c6313a7c7beaf3ce586` |
| `wilson_mass_trace_dec15.md` | `0fc7b7a8a967e4ac13c6c030baf30553f5145ee3` | `ef0f8752ba21173dee6291d6362052e501ac49674f511dfa960de962e261cb3d` |
| `wilson_local_center_dec15.md` | `51e17f52aaef7d0486a1ebd387c1d9c6d1f30085` | `640a24c044530fff96c954f19dbb4807775fe5cebadf7666774d5fe6a562a695` |
| `wilson_wide_rectangles_dec13.md` | `2dfba55654652d65de6c681298b380dbd0a97a09` | `85db4c705a7e279a3b4df8f03f703721726bde4991a4990efcd4baf3a226eeac` |
| `wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` | `fd768fafd0701e09aa7f945690eb35ef46d0d2edfea2fc1b1915c0bd57ac1f79` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `wilson_opposite_masses_dec13.md` | `9d4d97b85562a49846040a8cabb13fce82035a99` | `fe4c566de28f76a9c2482da21a0eed314fb0ba00d581062c8e718e6e39972017` |
| `../joint65_20261211/joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` | `e938167fee5e3139745f3efd67abbdfa90109fa78f13003834d299972a6440fa` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `../joint65_20261211/joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` | `baf13945d0e34495a8abbced75e5cf781ab1a85d0f805d92de28521050cf2f07` |
| `wilson_conditional_cell_dec13.md` | `ae12745cb80c2d26aa15180f94f03dff62f90fa7` | `a7d23bd98338cdd951dc413b7ded9755c1451a53dc1f3f42b05388e19d5de7ec` |
| `wilson_moving_cell_dec15.md` | `3a58b80703adf9c674d98fb9234ec21567b33d32` | `cf67c63fc2abe311e9978907e23986812df31dea3a1956f18b2c97889fea0c8a` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Thermal normalization and signs

The measure uses periodic $SU(2)$ gauge links, Haar probability and $\beta=4/g^2$. The spin signs are periodic in space and antiperiodic in time. On the thermal grid $k$ of either parity of $N$, the temporal component is an odd multiple of $\pi/N$ and spatial components are multiples of $2\pi/N$. Use principal representatives. For the free Wilson singular value $q_m(k)$ and $w_i=1-\cos k_i$ of thermal mass response (2),

$$
 q_m(k)^2=m^2+2(1+m)\sum_{i\ {\rm axes}}w_i
 +2\sum_{i<j\ {\rm axis\ pairs}} w_i w_j
 \ge m^2+\frac{4(1-1/2592)}{\pi^2}|k|^2 .
$$

Thus the free sign continues from large positive mass without a zero. Indeed for the charge $C$, the large mass sign of $\operatorname{Pf}(-CD_W(m))/\operatorname{Pf}(C)$ is $(-1)^{6V}=1$ with $V=N^4$. The adjoint transports and seams are real. Chirality times $D_W(m)$ is Hermitian and $CD_W(m)$ is skew, with real normalized Pfaffian by the charge congruence. For $A=\mathrm{chir}\,D_W(m)$, $A^2=D_W(m)^\dagger D_W(m)$. At free links,

$$
 f(m)=F_{m,\mathrm f}(0)
 =\frac14\operatorname{Tr}\log A_{\mathrm f}^2
 =3\sum_{k\ {\rm thermal\ momenta}}\log q_m(k)^2
 =\log\frac{\operatorname{Pf}(-CD_W(m)_{\mathrm f})}{\operatorname{Pf}(C)} .
$$

The multiplicity is twelve complex slots, six skew pairs per momentum in the product. The thermal grid argument here uses neither the sequence restriction of the pressure result nor an interacting sign assumption.

For $t>0$, write $G_t=(A-\mathrm i t)^{-1}=(A+\mathrm i t)(A^2+t^2)^{-1}$. Differentiating $F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$ under the trace gives

$$
 \begin{aligned}
 \partial_mF_m(t)
 &=\tfrac14\operatorname{Tr}(A^2+t^2)^{-1}
    (A\,\mathrm{chir}+\mathrm{chir}\,A)
 =\tfrac12\operatorname{Re}\operatorname{Tr}G_t\mathrm{chir},\\
 \partial_tF_m(t)
 &=\tfrac t2\operatorname{Tr}(A^2+t^2)^{-1}
 =\tfrac12\operatorname{Im}\operatorname{Tr}G_t.
 \end{aligned}
$$

Cyclicity suffices for the first identity. This also holds on an interacting field with a kernel.

## 2. Uniform estimates before choosing the height

Use the event of wide rectangles (1) at allowance $2B$, with $B>0$ fixed. Its complement has pure probability at most $\exp(-2BVq^2)$ for $q=\beta^{-2/5}$. The crossing deficit is $|X-Y|^2/2$ for the two unit quaternions, so the crossing kernel and the local center use the same Wilson weight. For graph distance $r-1$ from a base site $y$, the smoothed transport has $T=\beta^{4/5}$, $w(r)=\min(\sqrt r,(\beta/r)^{1/3})$. Its strips and rectangles meet $w^3r\le\beta$ and $4T<N/2$ eventually since $\beta/\log N$ stays in a fixed compact positive interval. A fixed enlarged width constant covers all swaps and displaced endpoints. The rectangle event is simultaneous in shapes and thresholds.

In mass trace §2, $Q_y$ is the averaged adjoint transport and $\chi_y$ the scalar cutoff. With $K_t(\cdot,y)=Q_y\chi_yG_{\mathrm f,t}(\cdot,y)$, $L_t=(A-\mathrm i t)K_t-1$, the two residual contributions in this column are exactly

$$
 Q_y[A_{\mathrm f},\chi_y]G_{\mathrm f,t}(\cdot,y),\qquad
 (A Q_y-Q_yA_{\mathrm f})\chi_yG_{\mathrm f,t}(\cdot,y).
$$

Brackets denote a commutator. The scalar shift cancels, and $Q_y(y)=1$ since $w(1)=1$. The free input of projected residual (4) applies at either sign through zero for $|m|\le1/2592$. Indeed the free symbol has inverse norm at most $C/(|k|+|t|)$ off zero by §1. On each dyadic momentum scale $h'$ down to $\max(|t|,1/N)$, the localized derivatives of order $l$ cost $C_l(h')^{-1-l}$. Below grid scale the excluded ball of radius $\pi/(2N)$ contains no sample. Summation by parts on the shifted grid gives $C_l(h')^3(1+h'(r-1))^{-l}$ per scale, summing to $Cr^{-3}$ for $l>3$. Only this free bound is imported from the older count.

On a dyadic shell $R\le r<2R$, put $w=w(R)$ there. The two free factors cost $CR^{-6}$ and there are at most $CR^4$ displacements. In the traced product $K_{-t}^*L_t$ the color estimate of smoothed transport (4) uses the difference of real orthogonal traces from the color dimension, equal to minus half the squared Hilbert–Schmidt difference for each pair of paths. Thus for spin test $\Gamma=1$ or $\mathrm{chir}$ the absolute cost per volume is at most

$$
 C_B\big(w/(R\beta)+w^2\beta^{-9/5}\big)
$$

plus a total cutoff cost $CT^{-2}$. Since $w\le\sqrt R$ and $w^2\le\beta^{2/5}$, the total is at most $C_B/\beta$ and the tail beyond $J=\lfloor\beta^{1/500}\rfloor$ costs at most $C_B\beta^{-1}J^{-1/2}$. This uses absolute bounds on the boundary shell too. For either residual restricted to $r\le J$,

$$
 \frac{\|L_t-L_t^{(J)}\|_{\rm HS}^2}{V}
 \le C_B\left(T^{-4}+
 \sum_{\substack{J/2<R\le4T\\{\rm dyadic\ shells}}}
 \left[\frac{w(R)+R/w(R)}{R^2\beta}+\beta^{-9/5}\right]\right)
 \le C'_B\beta^{-1}J^{-3/2}.
$$

Through $1/q$ the leading summand is $2R^{-3/2}/\beta$. Above it one can use $2/(\beta R)$.

For an orthogonal projection $P$ of rank at most $Vv^4$ with $q\le v\le4$, the projected cost through $R\le1/q$ in smoothed transport (7) is bounded by

$$
 C_B\sqrt{V/\beta}\sum_{\substack{1\le R\le 1/q\\{\rm dyadic\ shells}}}
 R^{-3/4}\min(1,vR)+C_B\sqrt V\,\beta^{-9/10}(1+\log\beta).
$$

Splitting at $1/v$ gives a leading bound $C_B\sqrt{V/\beta}\,v^{3/4}$. Above $1/q$ the leading shell costs sum to at most $C_B\sqrt V\,\beta^{-2/3}q^{1/3}=C_B\sqrt V\,q^2$. The additive and cutoff terms fit because $q^2=\beta^{-1/2}q^{3/4}$. Hence $\|P L_{\pm t}\|_{\rm HS}\le C_B\sqrt{V/\beta}\,v^{3/4}$, including the full norm by $v=4$.

For the spectral count one can use $A K_0=1+L_0$ at zero **free** shift. If the rank of the projector through modulus $v'$ is $V v^4$ with $v\ge q$, then $\|P K_0\|_{\rm HS}\le C\sqrt V\,v$ by summing $C\sqrt V\min(R^{-1},v^2 R)$. Thus $v^2\le C v'v+C_B\beta^{-1/2}v^{3/4}$, implying $v\le C_B(v'+q)$. When $v<q$ the count is immediate. This proves the needed rank bounds simultaneously. The cutoff $q$ enters the projection estimate independently of the imaginary shift.

## 3. Two shifts and the direction of integration

The inverse identities for either nonzero shift are
$K_t=G_t(1+L_t)$ and $K_{-t}^*=(1+L_{-t}^*)G_t$.
Consequently

$$
 K_t-G_t=K_{-t}^*L_t-L_{-t}^*G_t L_t .
$$

This verifies (2) in the noncommuting order. The diagonal of $K_t$ is free. For a spectral projector $P$ the last trace obeys

$$
 |\operatorname{Tr}\Gamma L_{-t}^*P G_t P L_t|
 \le\|P L_{-t}\|_{\rm HS}\,\|P G_t P\|\,\|P L_t\|_{\rm HS}.
$$

This places both projections on the output side. On $|A|\le q$ take a fixed large multiple of $q$ for $v$. The cost per volume is $C_B q^{3/2}/(\beta |t|)=C_B q^4/|t|$. For a dyadic band $v<|\lambda|\le2v$ of eigenvalues $\lambda$ above $q$, use a fixed multiple of the lower endpoint as the rank parameter, or $4$ if it exceeds $4$. This costs $C_B v^{1/2}/\beta$ per band. The sum is at most $C'_B/\beta$ because the Wilson norm is at most $8+|m|<9$. The previous traced tail bound and §1 now give (3).

For $\beta^{-5/9}\le u\le1/2592$, put $z=\min(q,u\beta^{-1/2000})$ and $h=J^{-1/2}$. Eventually

$$
 \beta^{-1}<\beta^{-5/9-1/2000}\le z\le q<h\le1 .
$$

In the middle factor alone the resolvent identity gives
$G_z-G_h=\mathrm i(z-h)G_zG_h$. On $|A|\le q$ use $2/z$. On the dyadic bands with lower endpoint $v\ge q$ the respective costs per volume are bounded by

$$
 \frac{C_B}{\beta}\min(v^{1/2},h v^{-1/2}) .
$$

Summing up to and above $h$ costs $C'_B\sqrt h/\beta$, including a crossing band. Restrict the two residuals after this change. The Hilbert–Schmidt cost per volume is at most $C_B J^{-3/4}/(h\beta)$ by the tail and full norms of §2. Together with the earlier traced tail this proves (4), since

$$
 \sqrt h=J^{-3/4}/h=J^{-1/4}\le2\beta^{-1/2000},\qquad
 \frac85-\frac59-\frac1{2000}-\left(1+\frac1{2000}\right)
 =\frac{391}{9000}>0 .
$$

In particular a count of order $V z^4$ for the low band would be unjustified and is unnecessary.

The oriented difference at height $z$ satisfies the exact identity

$$
 \begin{aligned}
 &F_{-u}(z)-F_{+u}(z)-F_{-u,\mathrm f}(z)+F_{+u,\mathrm f}(z)\\
 &=\tfrac12\int_{-u}^{u}\operatorname{Re}\operatorname{Tr}
 \big[\mathrm{chir}(K_z-G_z)\big]\,dm.
 \end{aligned}
$$

The reversed mass limits supply the sign. Each diagonal block of the product is a pairing of columns at the same base site. Division by $2u$ and the two local replacements below therefore give precisely the sign, factor and order in (5).

## 4. Locality, gauge invariance and the common center

For the range-one Hermitian stencil, conjugating by multiplication by $\exp(c|t|\,d)$ for a distance function $d$ changes at most eight unit hops, by norm at most $8(e^{c|t|}-1)\le |t|/2$ with fixed small $c$. The weighted inverse costs at most $2/|t|$. This holds also after removing crossing hops and retaining the same diagonal. In the resolvent identity for this removal the differing stencil is supported on the boundary. The free comparison, including one extra hop before restricting the residual, costs $C z^{-2}\exp(-c z\beta^2/2)$. For the middle inverse compressed to the retained sites inside the radius-$3J$ ball it costs $C h^{-2}\exp(-c hJ)$. Both beat each fixed power of $\beta^{-1}$ since $z\beta^2\ge\beta^{2-5/9-1/2000}$ and $hJ=\sqrt J$.

The free ball of radius $\lceil\beta^2\rceil$ and all local paths lift to a common short chart. The spin seam is removed by a scalar site phase normalized to one at the base. On intersecting supports the same phase can be used for both balls, and every column pairing cancels the output phases. Under a gauge transformation each transported column transforms by the adjoint rotation at its output and the inverse at its base. The middle inverse transforms at its two arguments. Hence the trace at $y$ is invariant. On identity links, $Q_y=1$ and $\chi_y=1$ on every needed stencil site. Forming the residual before restricting its output makes it exactly zero there.

The free column norm through one extra hop is bounded by the convergent sum of the squared $Cr^{-3}$ bound over shells and the free comparison. All gauge dependence lies within a fixed radius $C_0J$ since the relevant ordered paths have lengths at most $C J$. In the maximum Euclidean angle norm in the fundamental generators $-\mathrm i\sigma_j/2$ of local concentration, differentiating any such path $j$ times costs $C_j J^j$ through order three by unitarity and the product rule. Convex averaging and the fixed hopping range preserve these bounds on both columns. The middle inverse differentiated $i$ times costs $C_i h^{-1-i}$. For any term of total order $j\le3$ the product therefore costs

$$
 C_j J^{j-i} h^{-1-i}=C_j J^{j+1/2-i/2}\le C_j J^{j+1/2}.
$$

The integral normalized by $2u$ preserves these bounds, including the global order-zero bound. Choose a common fixed admissible $C_0$ for both volumes. The free ball is independent of the gauge field. Thus at fixed $\beta,u$ the rule is a translate of one function independent of $N$, even if $z<q$. When changing $N$ one must keep the same $u$ and hence the same $z$.

In local concentration take $L=\lfloor\beta^{1/22}\rfloor$, with $I$ the sites at distance at least $\lceil C_0J\rceil+2$ from the boundary of the open $L$-cube. For its nontree angles $x$ the fundamental deficit has quadratic term $Q(x)=\|\mathrm d x\|^2/8$ summed over internal faces, since a small angle has chord one half its length to first order. The linear term of each observable vanishes by adjoint invariance. Denoting by $F_I^{(2)}$ the quadratic Taylor term of the interior sum, the center in the Gaussian with density proportional to $\exp(-\beta Q)$ is

$$
 a(\beta,u)=\frac{\beta}{|I|}\mathbb E_Q F_I^{(2)} .
$$

There is no $N$ or allowance $B$ in this expression. In the translation average over the torus, $M=\lfloor N/L\rfloor^4$ cubes retain a fraction $p=M|I|/V$. The linear terms cancel exactly because $M|I|/p=V$. The input's open-cell and quadratic log errors per volume are bounded by $C(L^{-1}\log\beta+J^{-38}J^{18})$. Both are $o(J^{-77/4})$ by $1/22>77/2000$ and $20>77/4$. This verifies the concentration scale after the tilt $J^{-19}$ at threshold $J^{-1/4}$. The stated local theorem applies to this deterministic mass average directly.

## 5. Exceptional probability and the two descents

The union of the two exceptional events has probability at most

$$
 e^{-2BVq^2}+2e^{-cVJ^{-77/4}}\le e^{-BVq^2}
$$

eventually, since $J^{-77/4}/q^2\ge\beta^{1523/2000}$ and $Vq^2\to\infty$. On the intersection the site mean differs from $a/\beta$ by at most $J^{-1/4}/\beta$. Applying (3) at $t=z$ and (4) at one fixed allowance, for example $B=1$, gives

$$
 \frac{|a|}{\beta}\le
 C\left(\beta^{-1}+\frac{q^4}{z}+\frac{J^{-1/4}}{\beta}\right)
 \le C'\beta^{-1}.
$$

The intersection is nonempty and the center does not change with the allowance. At any fixed $B>0$ the horizontal error per volume after subtracting $2ua/\beta$ is at most $C_B u\beta^{-1-1/2000}$.

At each endpoint integrate (3) over $[\beta^{-1},z]$. The free-subtracted cost per volume is at most

$$
 C_B\big(z/\beta+q^4\log(z\beta)\big)
 \le C'_B u\beta^{-1-1/2000},
 \qquad \frac85-\frac59-1-\frac1{2000}=\frac{791}{18000}>0.
$$

Here $z\le u\beta^{-1/2000}$, $z\beta\to\infty$ and $\log(z\beta)\le\log\beta$. Finally by §1 the number of thermal momenta of norm at most $s$ is at most $C V s^4$, zero below $\pi/N$. Summation over dyadic momentum shells gives

$$
 0\le\frac{F_{m,\mathrm f}(\beta^{-1})-f(m)}V
 \le\frac{3\beta^{-2}}V
 \sum_{k\ {\rm thermal\ momenta}}q_m(k)^{-2}
 \le C\beta^{-2}.
$$

Since $2>1+5/9+1/2000$ this fits the same bound. The endpoint signs now give (1). The only descent to zero is free.

## Submitted checker

I ran this shell block from the repository root with Python 3.13.2. All 6,797 checks passed. The pinned manuscript passed strict KaTeX parsing of nine displays and 112 inline expressions.

```sh
rev=990fae6c609b0439a9e66ec1758216051ed80b04
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~7"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_lower_height_dec16.md check_wilson_lower_height_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_wilson_lower_height_dec16.py" | python3 -I -B -
```

```text
990fae6c609b0439a9e66ec1758216051ed80b04 3bd27ba55d09b721aee278d6776f226f006dfa1c 440eb32ca922a95ef21a5dc071ba38b8eb56fafd
440eb32ca922a95ef21a5dc071ba38b8eb56fafd b5cff35b2ea25a581524ca5c645d93d226da0220 5874bea49aa2bddbbb845a487aa71e9b32dae49f
663477021a165941173251130af3282fbbb93757 30497a304a520c2f676bada9f954cf9141f4586e 8609bef29759ff6a5b72832e53b27aed12bca160 04f26cc20568aaee6af159ef6d389354aa34087f
A n1/research/november_majorana_transfer_20261201/check_wilson_lower_height_dec16.py
A n1/research/november_majorana_transfer_20261201/wilson_lower_height_dec16.md
54b218aff244349d132f813600bd207c6e2c00be
2a729bba3fcd72c2e5b80f33ee7c6e7037a7c1e0e29d8bd3944ad13c893c63ad  -
b676aabbaa6e325aa8de1f2815f37a246c171a2a
1ad45b367cb2b4ff540aaf56d7dfb75e50a392a632a20c6313a7c7beaf3ce586  -
{'mass trace': 27, 'height trace': 27, 'two sides': 81, 'reversed integral': 81, 'middle': 81, 'kernel': 3, 'low band': 1, 'resolvent': 1, 'tail': 1, 'previous descent': 1, 'ordered': 1001, 'lowest': 1001, 'descent': 1001, 'free': 1001, 'width': 1001, 'band': 744, 'low shift': 744}
6797 exact checks passed
```

## Independent diagnostic

I ran this block under `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 2,836 checks passed.

The thermal cycles of lengths three and four use a two-spin Wilson reduction with the second identical spin copy accounted for in the trace. Noncommuting color links have product $\operatorname{diag}(1,-1,-1)$, so two colors cancel the temporal minus sign and produce an exact kernel at zero mass. For scalar cyclic shifts of signs $+1,-1$, the respective determinant polynomials in the code are indexed by these signs. The difference of log determinants uses twice their log ratio. Independent derivatives test both trace signs. The convex average uses both paths around the cycle. I test the ordered residual, boundary removal, gauge covariance with a moved seam and the base trace using the full color and spin blocks.

The open-square diagnostic uses one color component and a plaquette quadratic to check the Gaussian factor. Translation counts are taken to the fourth power to test the four-axis averaging identity including leftover sites. The band and scale checks use exact fractions. Finite examples test the algebra and do not replace the probability or uniform bounds.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
import sympy as sp

checks = Counter()
def test(key, ok):
    assert ok, key
    checks[key] += 1

def eq(key, A, B):
    test(key, (A-B).expand().is_zero_matrix)

I, eye, tensor, rat = sp.I, sp.eye, sp.kronecker_product, sp.Rational
Rx = sp.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
Ry = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
test("color", Rx*Ry != Ry*Rx)
m, t = sp.symbols("m t", real=True)
z, h = rat(1, 16), rat(1, 2)
for N in (3, 4):
    cyc = sp.zeros(N)
    for j in range(N):
        cyc[j, (j+1) % N] = 1
    pol = {}
    for sign in (-1, 1):
        S = cyc.copy()
        S[N-1, 0] = sign
        pol[sign] = (((1+m)**2+1+t*t)*eye(N)-(1+m)*(S+S.T)).det().expand()
        test("winding determinant",
             (pol[sign].subs(t, 0)-((1+m)**N-sign)**2).expand() == 0)
    links = [Rx, Ry] + [eye(3)]*(N-3) + [(Rx*Ry).T*Rx**2]
    link = sp.diag(*links)*tensor(cyc, eye(3))
    eq("holonomy", (link**N)[:3, :3], sp.diag(1, -1, -1))
    phases = sp.diag(*([1]*(N-1)+[-1]))
    ID = eye(6*N)
    chir = tensor(eye(3*N), sp.diag(1, -1))
    gamma = tensor(eye(3*N), sp.Matrix([[0, 1], [1, 0]]))
    def operator(H):
        T = tensor(tensor(phases, eye(3))*H, eye(2))
        return chir*((1+m)*ID-(T+T.T)/2+gamma*(T-T.T)/2)
    A, A0 = operator(link), operator(tensor(cyc, eye(3)))
    eq("Hermitian", A, A.T)
    test("kernel", A.subs(m, 0).rank() == 6*N-4 and A0.subs(m, 0).rank() == 6*N)
    Q = sp.zeros(3*N)
    for i, j in product(range(N), repeat=2):
        row, col = slice(3*i, 3*i+3), slice(3*j, 3*j+3)
        Q[row, col] = (2*(link**((j-i) % N))[row, col]+
                       (link.T**((i-j) % N))[row, col])/3
    test("averaged", Q != Q.T and Q[:3, :3] == eye(3))
    def transport(frame, inverse):
        K = sp.zeros(6*N)
        for i, j in product(range(N), repeat=2):
            C = frame[3*i:3*i+3, 3*j:3*j+3]
            K[6*i:6*i+6, 6*j:6*j+6] = tensor(C, inverse[6*i:6*i+2, 6*j:6*j+2])
        return K
    for mass in (-rat(1, 4096), 0, rat(1, 4096)):
        a, free = A.subs(m, mass), A0.subs(m, mass)
        G = (a-I*z*ID).inv()
        Gh = (a-I*h*ID).inv()
        Gf = (free-I*z*ID).inv()
        K = transport(Q, Gf)
        L = ((a-I*z*ID)*K-ID).expand()
        Lminus = ((a+I*z*ID)*K.conjugate()-ID).expand()
        diff = (Gh-G).expand()
        eq("middle change", diff, I*(h-z)*G*Gh)
        reverse = (K.T*L-Lminus.H*G*L).expand()
        eq("reverse", reverse, K-G)
        subs = {m:mass, t:z}
        for variable, gamma0 in ((m, chir), (t, ID)):
            response = 2*sum(s*pol[s].diff(variable).subs(subs)/pol[s].subs(subs)
                             for s in (-1, 1))
            tr = (gamma0*(G-Gf)).trace().expand()
            test("log determinant", response == (sp.re(tr) if variable == m else sp.im(tr)))
            test("diagonal", (gamma0*reverse).trace().expand() == -tr)
        P = tensor(sp.diag(*([1, 0]+[1]*(N-2))), eye(6))
        cut = P*a*P + (ID-P)*a*(ID-P)
        local = (cut-I*h*ID).inv()
        eq("boundary", Gh-local, Gh*(cut-a)*local)
        R = (K.T*P*L-Lminus.H*P*local*P*L).expand()
        U = tensor(sp.diag(Ry, *([eye(3)]*(N-2)), Rx), eye(2))
        D = tensor(sp.diag(-1, *([1]*(N-1))), eye(6))
        W = U*D
        Uc = U[::2, ::2]
        K1 = transport(Uc*Q*Uc.T, D*Gf*D)
        eq("column covariance", K1, W*K*W.T)
        L1 = ((W*a*W.T-I*z*ID)*K1-ID).expand()
        Gh1 = (W*cut*W.T-I*h*ID).inv()
        R1 = (K1.T*P*L1-L1.T*P*Gh1*P*L1).expand()
        eq("gauge and seam", R1, W*R*W.T)
        test("base trace", (chir*(R1-R))[:6, :6].trace() == 0)
for size in (5, 6, 7):
    edges = [(i, j) for i in range(size-1) for j in range(1, size)]
    curl = sp.zeros(len(edges))
    for k, (i, j) in enumerate(edges):
        curl[k, k] = -1
        if j > 1:
            curl[k, edges.index((i, j-1))] = 1
    H = curl.T*curl/4
    test("tree", abs(curl.det()) == 1)
    retained = [int(0 < i < size-1 and 0 < j-1 < size-1) for i, j in edges]
    S = curl.T*sp.diag(*retained)*curl/4
    test("quadratic center", (H.inv()*S).trace()/2 == rat((size-2)**2, 2))
    for N in range(4*size, 6*size+2):
        count = Counter((a+size*j+i) % N for a in range(N)
                        for j in range(N//size) for i in range(1, size-1))
        M = (N//size)**4
        p = F(M*(size-2)**4, N**4)
        for i in range(N):
            test("translate", F(count[i], N)**4 == p)
        test("cancellation", M*(size-2)**4/p == N**4)

q, j, gain = F(2, 5), F(1, 500), F(1, 2000)
test("low rank", F(3, 2)*q+1 == 4*q)
test("exception", 2*q-F(77, 4)*j == F(1523, 2000))
test("open correction", F(1, 22) > F(77, 4)*j)
test("middle loss", j/4 == gain == 3*j/4-j/2)
for a in range(4):
    for i in range(a+1):
        test("derivative", (1+i)*j/2+(a-i)*j <= (F(1, 2)+a)*j)
for power in (F(0), q-gain, q, F(5, 9)):
    zpower = max(q, power+gain)
    test("height", j/2 < q <= zpower < 1)
    test("margin", 4*q-zpower-1-gain >= F(391, 9000))
    test("vertical", 1+zpower >= 1+power+gain)
    test("vertical log", 4*q-1-power-gain >= F(791, 18000))
    test("thermal", 2-1-power-gain > 0)
for k in (1, 2, 5, 11, 19):
    Q = F(1, 2**(4*k))
    H = F(1, 4)
    for Z in (Q, Q/3, Q**2):
        for n in range(2*k+3):
            V = Q*4**n
            for g in (V, 2*V, -V, -2*V):
                norm2 = (H-Z)**2 / ((g*g+H*H)*(g*g+Z*Z))
                test("compression", V**3*norm2 <= min(V, H**2/V))
            test("kernel cost", Q**3*(1/Z-1/H)**2 <= Q**3/Z**2)
        low = sum(F(2**n, 2**(2*k)) for n in range(2*k-1))
        high = sum(H*F(2**(2*k), 2**n) for n in range(2*k, 2*k+8))
        test("geometric bands", low**2 <= 4*H and high**2 <= 4*H)
print(dict(checks))
print(sum(checks.values()), "independent checks passed")
```

```text
{'color': 1, 'winding determinant': 4, 'holonomy': 2, 'Hermitian': 2, 'kernel': 2, 'averaged': 2, 'middle change': 6, 'reverse': 6, 'log determinant': 12, 'diagonal': 12, 'boundary': 6, 'column covariance': 6, 'gauge and seam': 6, 'base trace': 6, 'tree': 3, 'quadratic center': 3, 'translate': 1301, 'cancellation': 42, 'low rank': 1, 'exception': 1, 'open correction': 1, 'middle loss': 1, 'derivative': 10, 'height': 4, 'margin': 4, 'vertical': 4, 'vertical log': 4, 'thermal': 4, 'compression': 1092, 'kernel cost': 273, 'geometric bands': 15}
2836 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
