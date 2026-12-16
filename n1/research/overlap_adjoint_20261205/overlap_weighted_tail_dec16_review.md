# Independent review of the high spectral marks at all overlap degrees

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(3) and the stated consequences at `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` under the pinned inputs.** No blocking defect found. The exceptional coefficients are common to all cutoffs. The ratio estimate is uniform in the degree cutoff at each fixed nonnegative generating argument. It supplies no relative estimate for individual coefficients. The interacting low interval, including zeros, remains open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the fourth moment, threshold erasure, cubic differences, the mixed centered minor and soft minors, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This internal technical review covers the two additions at the head and assigns no grade.

## Immutable sources

I verified every sole-parent link from input main through the head. Every manuscript pin matches. Each listed project dependency has the same blob from its input main or listed branch revision through the head. Project paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Cubic differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Weighted marks and sole parent | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |
| Reviewed | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `3334ed45b6489b3a38cf545411385e22c0515231` | `de1671ccbb418dd403ae86c30532433b5f15409874627f5dc4e8a3b139ea27a1` | `f984893b85c70a29d92bd1618f7368cc4e2873ec73a2e80d73c371350eadbe49` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_weighted_tail_dec16.md` | `8e318cdd64ab406c5373b8433e192205900c0f6f` | `febbcc899a3146a38057d80f57657b72d7d4cf44ea7e934c1993ad21736dbaa8` |
| `check_overlap_weighted_tail_dec16.py` | `5947951c9546d1ce50da9d2f9553b2789df3903b` | `4a3dd549863b7b8bc5cf343cff65f33f83d8a33ed3ccb9a30388e6af47f74816` |
| `overlap_weighted_marks_dec16.md` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` |
| `overlap_spectral_windows_dec13.md` | `3297f2f010255e1e4d81b460b17a854f1e6c18b4` | `c5f490251a213877906cc50c4ffecdde1dbcf74f3e97bfd6d2a1fa4bbe6e02b6` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_soft_minors_dec16.md` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `overlap_screened_pair_dec16.md` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `overlap_chord_differences_dec16.md` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_variational_counts_dec13.md` | `1af1e364563d6ac58782112b98aec6d471d609f7` | `c55ef9b36fedfce4a600f8236663cee996a47472bd2effa838013110e8a701d2` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `overlap_tree_moments_dec15.md` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_high_erasure_dec13.md` | `fbafc722157f96245a0c4b78a89f1f9b0b1594cf` | `36c2496e12eb48b47e19ab065ae3c803758907ff2e6939564bf04558ea6cab6f` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `../joint65_20261211/overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` | `21b7a43d47e3e8c642b0c35f5fd56cb3e018b7c77b4daa292a3bd852564b8962` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Original coefficients and common event

Use $N=32b$ with $b=3^i\ge3$, $V=N^4$ and $\beta/\log N$ in a fixed compact positive interval. Keep the periodic gauge and spatial spin, antiperiodic time, smooth gauge collar $d\mu_\beta$, adjoint half overlap $D$, charge $C$ and positive Majorana exponent. For $D_m=D+m(1-D)$ write $Z_m=\int\operatorname{Pf}(CD_m)\,d\mu_\beta$. Spectral mass §2 and the untwisted index give

$$
 \operatorname{Pf}(CD_m)
 =\prod_{l\ {\rm quartets}}[v_l+m^2(1-v_l)],\qquad
 0\le v_l\le1 .
$$

The squared singular values $v_l$ occur once per quartet. The nonreal eigenvalues have conjugate partners of equal even complex multiplicity. The two chiral nullities are even and differ by a multiple of four, so the total nullity is a multiple of four. The remaining unit modes then also occur in quartets, giving $3V$ labels in all. A zero quartet forces a mark and a unit quartet cannot be marked.

Put $x_b=2/(b+1)=64/(N+32)$. Set $\chi(z)=1$ for $0\le z\le1$ and $\chi(z)=z^{-4}(1+\log z)^2$ above one. Taking the coefficient of $y^j$ in (1) selects each $j$-element subset once, with weights $x_b^2(1-v_l)\chi(N\sqrt{v_l})$ only at the marked labels satisfying $\sqrt{v_l}\le d$. Every unmarked label, including those above $d$, keeps $v_l$. This is precisely weighted marks (1) after multiplying out its joint law. In vacuum units $M_j(1)=M_j$ and $M_0(d)=1$ even though some fields have vanishing vacuum density.

Use $u_0=\sqrt{\log\beta/\beta}$ and $\sigma=1/[\beta(\log\beta)^2]$ from threshold erasure §2. I checked the change of exponent in the common-event input. Rectangle moments §1 takes a union over lengths, orientations and rounded thresholds at the pure gauge law. The $8V\sigma$ allowance still leaves failure probability at most $e^{-7V\sigma}$ since

$$
 \frac{N^3(1+\log\beta)}{V\sigma}
 =\frac{\beta(\log\beta)^2(1+\log\beta)}N\longrightarrow0,\qquad
 \frac{\beta^{-221/220}}{\sigma}
 =\frac{(\log\beta)^2}{\beta^{1/220}}\longrightarrow0 .
$$

For the physical probability $\mathbb P_m$ of density $\operatorname{Pf}(CD_m)/Z_m$ against $d\mu_\beta$, coefficient laws (3) and Cauchy–Schwarz give for the same exceptional set

$$
 \mathbb P_m(\mathrm{exception})
 \le \exp\!\left(\tfrac12 CV\beta^{-221/220}-\tfrac72V\sigma\right)
 \le e^{-V\sigma},\qquad 0\le m\le1.
$$

The set is fixed before varying $m$. The restricted range of the individual coefficient probabilities in threshold erasure places no restriction on this statement.

For the deterministic count on that event, binary averages §2 tiles the longer rectangles. On pieces with sides $d',l\le\sqrt\beta/\log\beta$ the area parameter $a=d'l/\beta$ obeys $a\le(\log\beta)^{-2}$. The revised fourth-moment split of threshold erasure uses $(\sqrt{\log\beta})^4=(\log\beta)^2$ against the exceptional denominator. In the other term, $a^2(a\log\beta)^3/(\log\beta)^2=a^4(a\log\beta)\le a^4$. The final level sum costs a bounded multiple since there are at most $C\log\beta$ levels. This is the event used in spectral windows §1 and (3). From all-rank inverse §4, for the complex rank $k$ through singular value $t$,

$$
 \sqrt k\le C(t+u_0)(kV)^{1/4}
 \quad\Longrightarrow\quad
 \#\{l:\sqrt{v_l}\le t\}=\tfrac14 k\le C'V(t^4+u_0^4).
$$

Equivalently extend the window bound at $u_0$ downward by monotonicity and upward beyond the fixed window by dimension. The count includes every zero. It is simultaneous in $t$ and uses the massless operator even when the event is measured under $\mathbb P_m$.

## 2. The high factors and their factorial

For $1/N\le d\le1$ each $\sqrt{v_l}>d$ gives a strictly positive divisor. Its factor in the uncut polynomial divided by its **own** unmarked factor is $1+ya_l$ with $a_l=x_b^2(1-v_l)\chi(N\sqrt{v_l})/v_l$. This yields the product identity before integration even if another label is zero. Labels exactly at $d$ belong to the low polynomial. For $z>1$,

$$
 \chi'(z)=-2z^{-5}(1+\log z)(1+2\log z)<0 .
$$

On $t<\sqrt{v_l}\le2t$, $t=2^q d\le1$, the total high weight in that band on the common event is at most

$$
 CV[(2t)^4+u_0^4]\frac{64^2(1+\log(Nt))^2}{N^6t^6}
 \le \frac{C'}{N^2}(1+\log(Nt))^2(t^{-2}+u_0^4t^{-6}).
$$

This also covers a final band crossing one. Since $1+\log(Nd)\ge1$,

$$
 \begin{aligned}
 1+\log(Nt)&\le(1+\log(Nd))(1+q),\\
 \sum_{\substack{q\ge0\\\mathrm{dyadic\ levels}}}(1+q)^2\,4^{-q}
 &=\frac{1+1/4}{(1-1/4)^3}=\frac{80}{27}.
 \end{aligned}
$$

The $64^{-q}$ series is smaller. Therefore the sum of the $a_l$ above the cutoff is at most $C\eta_N(d)$ for

$$
 \eta_N(d)=\frac{(1+\log(Nd))^2}{N^2d^2}
                  \left(1+\frac{u_0^4}{d^4}\right).
$$

In the $p$th power of the sum, each distinct $p$-element set occurs in $p!$ orders. Repeated labels have nonnegative weight. Thus

$$
 [y^p]\prod_{\substack{\sqrt{v_l}>d\\\mathrm{quartets}}}(1+ya_l)
 \le\frac{(C\eta_N(d))^p}{p!}.
$$

The low coefficient already sums over unordered subsets on disjoint labels. There is no extra choice of the $p$ positions among $j$. Cancel $p=0$ in the difference and integrate the other terms on the common event. Each remaining low integral is bounded by $M_{j-p}(d)$ by nonnegativity. This proves the convolution part of (2) for every $j$, including the empty sum at zero.

## 3. Exceptional cost in vacuum units

For $\epsilon_{N,j}$ take the exceptional part of the **uncut** $M_j$, independent of $d$ and $y$. It bounds the exceptional difference since the cut only removes nonnegative terms. At fixed $y\ge0$ let $m=x_b\sqrt y$. Eventually $m\le1$. The inequality $\chi\le1$ on every mark gives

$$
 \sum_{\substack{0\le j\le3V\\\mathrm{mark\ counts}}}
         y^j\epsilon_{N,j}
 \le \frac1{Z_0}\int_{\mathrm{exception}}\operatorname{Pf}(CD_m)\,d\mu_\beta
 =\frac{Z_m}{Z_0}\mathbb P_m(\mathrm{exception}).
$$

This uses the full positive mass polynomial, so no reciprocal of a small individual coefficient or fixed-field vacuum appears.

In the overlap part of joint pressure (1), (2), (6) and coefficient laws (3), $p_{m,\rm f}$ is the free thermal Pfaffian and $a(m)$ the first pressure correction. Subtracting the two original pressures cancels the pure gauge partition. The thermal grid bound gives a uniform inverse square sum because the free singular value at momentum $k$ is at least $c|k|$ and the shifted grid misses zero. Hence

$$
 \begin{aligned}
 \log\frac{p_{m,\rm f}}{p_{0,\rm f}}
 &=\sum_{l\ {\rm free\ quartets}}
     \log\left(1+m^2\frac{1-v_{l,\rm f}}{v_{l,\rm f}}\right)
 \le m^2\sum_{l\ {\rm free\ quartets}}v_{l,\rm f}^{-1}\le CVm^2,\\
 \log\frac{Z_m}{Z_0}
 &\le CVm^2+\frac V\beta|a(m)-a(0)|+CV\beta^{-221/220}\\
 &\le C'V(m^2+m/\beta+\beta^{-221/220}).
 \end{aligned}
$$

The Lipschitz difference is necessary in this use of the error budget. Since $m\le64\sqrt y/N$, division by $V\sigma$ leaves at most

$$
 C_y\left[\frac{\beta(\log\beta)^2}{N^2}
 +\frac{(\log\beta)^2}{N}
 +\frac{(\log\beta)^2}{\beta^{1/220}}\right]\longrightarrow0 .
$$

Thus the weighted exceptional sum is at most $e^{-V\sigma/2}$ eventually for each fixed $y$, including $y=0$ and $y=1$. The threshold may depend on $y$. This controls all degrees simultaneously without an additional factor $3V$.

## 4. Truncation and consequences

For $F_{j_*}(y,d)$ the sum through degree $j_*$, the convolution summed through that same degree is

$$
 \sum_{\substack{1\le p\le j_*\\\mathrm{high\ mark\ counts}}}
 \frac{(Cy\eta_N(d))^p}{p!}F_{j_*-p}(y,d)
 \le (e^{Cy\eta_N(d)}-1)F_{j_*}(y,d).
$$

The coefficient of degree zero is exactly one after integration, giving $F_{j_*}(y,d)\ge1$. Positivity bounds the truncated exceptional sum by the full one. These two facts give (3) for $0\le j_*\le3V$ uniformly in $d$, including $j_*=0$. No lower bound for a positive-degree term enters.

For $d_N=L_N N^{-1/3}(\log\beta)^{1/3}$, $L_N\ge1$, $d_N\le1$, we have $d_N\ge N^{-1}$ eventually. Direct substitution gives

$$
 \begin{aligned}
 N^2d_N^2&=L_N^2 N^{4/3}(\log\beta)^{2/3},&
 N^2d_N^6&=L_N^6(\log\beta)^2,\\
 \eta_N(d_N)
 &=(1+\log(Nd_N))^2
 \left[\frac1{L_N^2N^{4/3}(\log\beta)^{2/3}}
              +\frac1{L_N^6\beta^2}\right].
 \end{aligned}
$$

The first contribution vanishes uniformly and the second is at most $C/L_N^6$ because $\beta/\log N$ stays bounded away from zero. At $L_N=1$ this proves equivalence of boundedness. For $L_N\to\infty$ the ratio tends to one uniformly in $j_*$. The result makes no claim for unbounded $y$.

At terminal complex rank $r=12\cdot32^4$ there are $r/2$ line labels, so weighted marks (2), (6) use only $j\le r/4=3\cdot32^4\le3V$. A bound on the proposed low sum at $y=1$ would therefore suffice for the indicated moments and the fixed terminal source algebra with bounded spectators. On free links the thermal grid has no momentum of length below $\pi/N$, and singular values through $t$ require length at most $Ct$. Counting the shifted grid and retaining three quartets per momentum gives at most $C'Vt^4$ even at the bottom. The same proof then has no $u_0^4$ term or exceptional contribution. Neither this free calculation nor the interacting comparison estimates the surviving interacting low sum.

## Submitted checker

I ran this shell block at the repository root with Python 3.13.2. All 22,848 checks passed. The submitted manuscript passed strict KaTeX parsing of 11 displays and 72 inline expressions.

```sh
rev=7ad78757416aab1bef61e70e8a5f9e8f73ad4437
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~5"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_weighted_tail_dec16.md check_overlap_weighted_tail_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_weighted_tail_dec16.py" | python3 -I -B -
```

```text
7ad78757416aab1bef61e70e8a5f9e8f73ad4437 3334ed45b6489b3a38cf545411385e22c0515231 785c928dcaafd23dbe55e6ac671ba8231698dba1
785c928dcaafd23dbe55e6ac671ba8231698dba1 d9a6980b20a184c5a89abf9b8e804eef4540149d 81172d0b2c9c086726552e0c70bc2ec5cf4c4784
9cb19ba623008afe624e87358c7712ce1859dd82 5acee41465353654930f6aa594147471e5031390 663477021a165941173251130af3282fbbb93757 f09dc450fd5b4bbb11179385b6007b544258d1b8
A n1/research/overlap_adjoint_20261205/check_overlap_weighted_tail_dec16.py
A n1/research/overlap_adjoint_20261205/overlap_weighted_tail_dec16.md
8e318cdd64ab406c5373b8433e192205900c0f6f
febbcc899a3146a38057d80f57657b72d7d4cf44ea7e934c1993ad21736dbaa8  -
5947951c9546d1ce50da9d2f9553b2789df3903b
4a3dd549863b7b8bc5cf343cff65f33f83d8a33ed3ccb9a30388e6af47f74816  -
{'positive sea': 1470, 'forced zeros': 1470, 'exact factorization': 840, 'factorial': 2352, 'cut coefficient': 5880, 'total cutoff': 6720, 'constant': 48, 'positive tail': 2880, 'threshold power': 297, 'pressure ratios': 891}
22848 exact checks passed
```

## Independent diagnostic

I ran this block with `python3 -I -B -`, Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 1,517 checks passed.

I enumerated distinct labeled subsets in six synthetic spectra at $N=96$ with seven explicit quartets each. Extra unit quartets would multiply every polynomial by one. The examples include exact zeros, repeated values, a cutoff tie, an exceptional field of zero vacuum weight and a positive full degree-six coefficient with vanishing restricted coefficient. These are algebraic tests without any assumption of gauge realizability or of a finite-model large deviation exponent.

To retain the logarithm exactly at $N\sqrt v=2^e$ with integer $e\ge0$, use $\log 2=z/(1+z)$ at $z=\log 2/(1-\log 2)>0$. The screening weight is then $(1+(e+1)z)^2/[16^e(1+z)^2]$. The code stores each degree $j$ over the common denominator $(1+z)^{2j}$ and checks coefficientwise positivity after clearing denominators. It uses a crude finite bound from seven explicit quartets for the regular examples, with the factor $3>80/27$. The exceptional estimate tests the exact change to physical mass and the pressure powers separately. The probability input is the analytic estimate of §§1 and 3.

```python
from collections import Counter
from itertools import combinations
from math import factorial, prod
from sympy.polys.rings import ring
from sympy.polys.domains import QQ as Q

counts = Counter()
def test(name, ok):
    assert ok, name
    counts[name] += 1

R, z = ring("z", Q)
D = (1+z)**2
def positive(f):
    return all(c >= 0 for c in f.coeffs())

# A degree-j reading is stored with the common denominator D**j.
# The substitution log(2) = z/(1+z) allows every value in (0,1).
N = 96
x = Q(64, N+32)
def singular(e):
    if e == "zero":
        return Q.zero
    if e == "unit":
        return Q.one
    return Q(2)**e/N

def mark(e):
    if e in ("zero", "unit") or e <= 0:
        return D
    return (1+(e+1)*z)**2/16**e

fields = [
    (2, False, (-1, 0, 1, 1, 3, 5, "unit")),
    (3, False, ("zero", -1, 0, 2, 4, 5, 6)),
    (4, False, ("zero", "zero", 0, 2, 2, 3, 6)),
    (7, False, (0, 1, 2, 3, 4, 5, 6)),
    (5, True, ("zero",)*7),
    (1, True, (1, 1, 1, 1, 5, 6, "unit")),
]
n = 7
Z0 = sum(w*prod(singular(e)**2 for e in S) for w, _, S in fields)
test("vacuum", Z0 > 0)
def coefficients(S, d):
    out = [R.zero]*(n+1)
    for bits in range(1 << n):
        term = R.one
        for i, e in enumerate(S):
            s = singular(e)
            if bits >> i & 1:
                term *= mark(e)*x**2*(1-s*s)*int(s <= d)
            else:
                term *= s*s
        out[bits.bit_count()] += term
    return out

def add(total, row, w):
    for j, a in enumerate(row):
        total[j] += w*a/Z0

def evaluate(row, k, y):
    return sum(row[j]*y**j*D**(k-j) for j in range(k+1))

M, eps = [[R.zero]*(n+1) for _ in range(2)]
for w, bad, S in fields:
    cf = coefficients(S, 1)
    add(M, cf, w)
    if bad:
        add(eps, cf, w)
    test("forced zeros", next(j for j, a in enumerate(cf) if a) == S.count("zero"))
    for e in S:
        test("screen", positive(mark(e)) and positive(D-mark(e)))
test("integrated vacuum", M[0] == R.one)
test("exception contains kernel", eps[n] and not coefficients(("zero",)*n, 1)[0])

for r in range(8):
    d = min(Q.one, Q(2)**r/N)
    bound = (1+(r+1)*z)**2*(64**2*16*3*n)/(N*d)**2
    low = [R.zero]*(n+1)
    for w, bad, S in fields:
        cf = coefficients(S, d)
        add(low, cf, w)
        high = [mark(e)*x**2*(1-s**2)/s**2
                for e in S for s in (singular(e),) if s > d]
        T = sum(high, R.zero)
        if not bad:
            test("band bound", positive(bound-T))
        e = [sum((prod(U, start=R.one) for U in combinations(high, p)), R.zero)
             for p in range(n+1)]
        for p in range(n+1):
            test("factorial", positive((T**p if p else R.one)-e[p]*factorial(p)))
        full = coefficients(S, 1)
        for j in range(n+1):
            test("high and low", full[j] == sum(cf[j-p]*e[p] for p in range(j+1)))
    test("cut vacuum", low[0] == R.one)
    for j in range(n+1):
        gap = M[j]-low[j]
        loss = sum((low[j-p]*bound**p/factorial(p) for p in range(1, j+1)), R.zero)
        test("exception independent of cut", positive(gap) and positive(eps[j]+loss-gap))
    for y in (0, 1, 4):
        sea = bad_sea = Q.zero
        for w, bad, S in fields:
            mass = prod(s**2+y*x**2*(1-s**2) for e in S for s in (singular(e),))
            sea += w*mass
            bad_sea += int(bad)*w*mass
        test("sea transfer", positive(D**n*(bad_sea/sea)*(sea/Z0)-evaluate(eps, n, y)))
        for k in range(n+1):
            full = evaluate(M, k, y)
            cut = evaluate(low, k, y)
            exc = evaluate(eps, k, y)
            exp = sum(((y*bound)**p if p else R.one)*D**(k-p)/factorial(p) for p in range(k+1))
            test("partial ratio", positive(cut-D**k) and positive(full-cut)
                 and positive(exp*cut+exc*D**k-full*D**k))
            test("exceptional partial", positive(D**k*(bad_sea/Z0)-exc))
    if d == 1:
        test("full endpoint", M == low)
    if r == 0:
        test("individual failure", not low[n-1] and M[n-1] != R.zero)

def powers(*terms):
    return tuple(sum(c*e[i] for c, e in terms) for i in range(3))
# Exponents of N, beta and log(beta), in order.
N1, beta, ell = (1, 0, 0), (0, 1, 0), (0, 0, 1)
sig = (0, -1, -2)
u4 = (0, -2, 2)
d = (Q(-1, 3), 0, Q(1, 3))
test("critical scale", powers((2, N1), (6, d)) == (0, 0, 2))
test("second part", powers((1, u4), (2, beta), (-2, N1), (-6, d)) == (0, 0, 0))
test("first part", powers((-2, N1), (-2, d)) == (Q(-4, 3), 0, Q(-2, 3)))
test("pressure", powers((-2, N1), (-1, sig)) == (-2, 1, 2)
     and powers((-1, N1), (-1, beta), (-1, sig)) == (-1, 0, 2)
     and powers((Q(-221, 220), beta), (-1, sig)) == (0, Q(-1, 220), 2))
test("event transfer", (Q(-7)+1)/2 <= -1)
for t in (Q(1, 4), Q(1, 64)):
    total = (1+t)/(1-t)**3
    test("infinite series", total <= Q(80, 27))
    partial = Q.zero
    for j in range(60):
        partial += (1+j)**2*t**j
        tail = t**(j+1)*((j+2)**2/(1-t)+2*(j+2)*t/(1-t)**2+t*(1+t)/(1-t)**3)
        test("dyadic remainder", tail > 0 and partial+tail == total)
for h in range(1, 20):
    side = 32*3**h
    x = Q(2, 3**h+1)
    test("physical strength", x == Q(64, side+32) < Q(64, side))
    test("terminal count", 12*32**4//4 <= 3*side**4)
    test("fixed y", x*x*4 <= 1)
print(dict(counts))
print(sum(counts.values()), "independent checks passed")
```

```text
{'vacuum': 1, 'forced zeros': 6, 'screen': 42, 'integrated vacuum': 1, 'exception contains kernel': 1, 'band bound': 32, 'factorial': 384, 'high and low': 384, 'cut vacuum': 8, 'exception independent of cut': 64, 'sea transfer': 24, 'partial ratio': 192, 'exceptional partial': 192, 'individual failure': 1, 'full endpoint': 1, 'critical scale': 1, 'second part': 1, 'first part': 1, 'pressure': 1, 'event transfer': 1, 'infinite series': 2, 'dyadic remainder': 120, 'physical strength': 19, 'terminal count': 19, 'fixed y': 19}
1517 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
