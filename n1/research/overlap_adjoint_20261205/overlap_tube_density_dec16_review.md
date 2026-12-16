# Independent review of the weighted position density on the holonomy tube

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(8) and the stated consequences at `c883f21314f3a956e4eda0f0d36e41689e0f8cf3` under the pinned inputs.** No blocking defect found. The global convergence in (3) concerns the weighted cell densities at fixed order. Unweighted convergence is on sets uniformly separated from all diagonals. The limiting density is free and the full gauge ensemble remains open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the fourth moment, threshold erasure, cubic differences, the mixed centered minor, soft minors, the weighted tail, the coherent cutoff and tube marks, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This internal technical review covers the two additions at the head and assigns no grade.

## Immutable sources

I verified every sole-parent link from input main through the head. Every manuscript pin matches. Each listed project dependency has the same blob from its input main or listed branch revision through the head. Project paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L12-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Cubic differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Weighted marks | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |
| Weighted tail | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `3334ed45b6489b3a38cf545411385e22c0515231` | `de1671ccbb418dd403ae86c30532433b5f15409874627f5dc4e8a3b139ea27a1` | `f984893b85c70a29d92bd1618f7368cc4e2873ec73a2e80d73c371350eadbe49` |
| Smooth bands | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `7122e2608891e98f544bae352d76829e0aac7df8` | `444176e5442d1c08215181e6b4aa5ba1c068db6491d6621c1d8a9f478cc044a3` | `17d5893e86f44ffeec9d8becbf41fea5b9eaacc62345801aaae87238206707b1` |
| Coherent cutoff | `3e86590436618acd37556908fa28975b6b954e76` | `3246741b8eaaa0696786369c2ddc03d6631f8c9a` | `842243f1fa4c4abda6c3ff0f38eed5922ca3af51e4b2f92f6049c222bf00201b` | `bfd82861afc268d5c039236080566ec0da75d2a2820d51fe8479f723f6085fd9` |
| Pressure cutoff | `3660a8e0c3a21ad977ade3e87923eefdb36f486f` | `33bd641c885dbbe35d64dcbc5a69f89f2deeddef` | `174a7228632ce51917e27db74fc7344b3b414ae2d252c0ec32efbfb3833a8815` | `7e508f1fccc9386c84821a4e549a5e67ece83037856b1191ba5d645e9c7fc259` |
| Tube marks | `84d119c56e99b4cd1dd36f763ce656d77cce1364` | `d1510a516ce79f09137753eb6321e50a82b8def4` | `d95e27924a09b319f587d392153c685d812205a19062a30247fe932c6f279b00` | `d699c6be37f47a8dac5a3bc85fed8f5c41fb161708481d3e9b4f5264bca448b3` |
| Tube positions and sole parent | `ec60e23751276a4344bb03ab59cb9acff65373d9` | `b54a291421f9ea434ee240eaa60abb12c07ddf05` | `907fc455bd2e6a32635f6796c2505b12b956531f4ed335f10a24ff0aaa765647` | `2a8fed01d2c12c366aaf64d262ec08329ca84230e68b440dcb5410274fa9402b` |
| Reviewed | `c883f21314f3a956e4eda0f0d36e41689e0f8cf3` | `c60862ce4ac1e3b6a00725467ecd37b498036684` | `d329feb175852db89be60cedb3782b52139e6de34e9adb657720cd9f0ab5efd9` | `0a7561c5f99da68908425199ee6961c45eac6ba4a6ac75a3b07c159cdab93c1b` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_tube_density_dec16.md` | `d317fe25f9957b84a500582bb0051184c49ceb69` | `f962ac4981f80a227bf7c47b9a5fd4377654f15b445f04b06a300a263432ab68` |
| `check_overlap_tube_density_dec16.py` | `1ee1850a9c483c514bc240005f84c170af316219` | `9799c07956d889fcf4bd13b29223511badbcd155d69dd47e9cbc19800f9d6006` |
| `overlap_tube_positions_dec16.md` | `a8f74e55a535320f451027a31822b9b42fe18e2f` | `861521555e097ec7af4b62a4264f9efa278eb0e4936f290a65cde8d9daac4008` |
| `overlap_tube_marks_dec16.md` | `f0f9c9e48a9099aee83dfe73be4a3d8619059643` | `e69bf45bc87f548aaa4421e8f7f83630ebc359ae4e8ea14a15bfa85b62cdb51a` |
| `holonomy_tube_limiting_covariance.md` | `988ae78ab1a6a4fc137c8cc6944e317d923c44e3` | `ab8eed5f1c635752d56a8b572531e72e62d5369ef421ad3b42af589d0a8172f3` |
| `noncommuting_radial_source_normalization.md` | `db7ea5ed4db655072f3827dd3896957c268ddb3a` | `3e4406d650e79d2e262634c05c42dab9537ebb2a5d09e2a5c1c287bbdc180269` |
| `holonomy_tube_terminal_hierarchy.md` | `6a3cb58a375e9cd3d23817bbbcbd667c1f869676` | `e8391a54393229d6949c3372b9e2941571ff3346ecd0f4152fa56d60a696db04` |
| `overlap_weighted_marks_dec16.md` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `homogeneous_curvature_logarithm.md` | `105ef3a48c774055ab1e91c8bbd1d3f12b78ac63` | `6c8c80da40e58d60ba2b84ab575dd57b61ee55862dda6f89f28d21a15cfea889` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `overlap_tree_moments_dec15.md` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `overlap_soft_minors_dec16.md` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `overlap_screened_pair_dec16.md` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `overlap_chord_differences_dec16.md` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `overlap_centered_minors_dec15.md` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `overlap_chiral_points_dec15.md` | `5c2c9c5bc4d9799a94ebcc4a0486613244929993` | `c7266286fe3fa66f729c326333b5c0380bac468239ef49f9b65a525653cac99d` |
| `overlap_smooth_bands_dec16.md` | `20b7ed7acf19129e967b35f7363a7f9819d4df56` | `69f3808048c39bd8324465b902cc5a7cc0b8a0d664d7c0fcf6997921c50853dd` |
| `overlap_weighted_tail_dec16.md` | `8e318cdd64ab406c5373b8433e192205900c0f6f` | `febbcc899a3146a38057d80f57657b72d7d4cf44ea7e934c1993ad21736dbaa8` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` | `345dfe91c4a64d22ae3b56e1e26b9bdd3510d333abc4fbb6771bf09f50c4e1bf` |
| `profile_ordered_terminal_source.md` | `9f78f2452f12f2c231836867c4c2dcbc4851b49d` | `09311a9c67bf28382b464efa55421599345ef5eed351dd15d6f07debfff98c5d` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Normalization, ordering and thermal spin structure

Use the original massless adjoint half overlap $D$, positive Majorana exponent with charge $C$, smooth collar, periodic links and space and thermal spin time. Keep $N=32b$, $b=3^i\ge3$, $V=N^4$, $x_b=2/(b+1)=64/(N+32)$ and $\beta/\log N$ in a compact positive interval. The tube retains the entire marked ball $|H|\le A$ at fixed transverse logarithms $Y$ bounded by $M/N^2$ and zero at the marks. Its normalizer $Z_0(Y)$ is the vacuum integral on that ball.

At free links the centered minor uses $K_0=D_0^{-1}-1$ for the free $D_0$. There is no kernel by thermal time. Only $k_+=k_-=m$ survives, where $k_\pm$ are the ordered line counts and $k=k_++k_-\ge1$. For the prescribed polarized product each line can be used only once. Identical rows or columns give zero, while distinct colors at one site remain in the color sum. The vacuum cancels and the reading on the chosen lines is the absolute complex determinant of the selected plus-from-minus block. The charge in the original quadratic has already canceled in the centered source identity. No independent contraction with $C^{-1}$ belongs in this determinant.

A product of $k$ grid cells has measure $V^{-k}$ on the unit torus. The complex matrix of $m$ by $m$ quaternionic entries has size $2m$. For the manuscript's step matrix $T_N=x_b V K_0$ at the lower grid corners,

$$
 |\det_{\mathbb C}[(T_N)_{+-}]|
 =(x_b V)^{2m}|\det_{\mathbb C}[(K_0)_{+-}]|
 =V^k x_b^k|\det_{\mathbb C}[(K_0)_{+-}]|.
$$

This is the cell density factor with the ordered source strength. An extra factorial would count the orders twice. For one pair the color identity gives three equal nonzero color possibilities when the spin entry is nonzero.

For thermal labels $n\in\mathbb Z^3\times(\mathbb Z+1/2)$, the momentum is $p=2\pi n/N$ and $\not n$ is Clifford multiplication in the Wilson numerator. The forward phase gives $+\mathrm i\not p/2$ as the linear term of $D_0(p)$. The site kernel has the Fourier factor $1/V$ and phase $\exp(2\pi\mathrm i n\cdot(X^{(N)}-Y^{(N)}))$ for two positions $X,Y$, where the corner map is applied separately. Consequently

$$
 \lim_{N\to\infty}x_b K_0(2\pi n/N)
 =64(\mathrm i\pi\not n)^{-1}
 =-\frac{64\mathrm i}{\pi}\frac{\not n}{|n|^2}.
$$

As a separate sign check take zero spatial momentum. For the forward temporal shift with seam sign $-1$, denoted here by $T_4$, the restrictions to the $\gamma_4$ eigenvalues $+1,-1$ are $(1-T_4^{-1})/2,(1-T_4)/2$. In time site labels $i,j$ the centered inverse is exactly $\gamma_4\operatorname{sgn}(i-j)$, with zero diagonal. The coefficient of the positive unit-interval branch at any half-integer $n_4$ is

$$
 \int_0^1 e^{-2\pi\mathrm i n_4 t}\,dt=-\frac{\mathrm i}{\pi n_4}.
$$

Multiplication by $\lim Nx_b=64$ agrees with (1). A period in one time argument negates its kernel row or column. The absolute determinant is single-valued, with the kernel represented on the specified fundamental cube.

## 2. Six differences at the correct arguments

For the clipped continuum chord $r$ of a pair let $s=\max(r,1/N)$. Choose the common low bands with $t$ a power of two through the largest $t\le cN$ for fixed small $c$. On the annulus $1\le|u|\le4$ use $n=tu$ and $v=t/N$. The extension of $D_0(2\pi vu)/v$ at $v=0$ is $\mathrm i\pi\not u$. Compactness and invertibility give a bounded mixed derivative with one $v$ derivative and through six $u$ derivatives of the inverse. Thus replacing that inverse by the value at zero costs at most $C_a v$ through any order $a\le6$. Multiplication by $Nx_b/t$, use of $|Nx_b-64|\le C/N$ and the contact subtraction cost together at most

$$
 C_a\left(\frac{v}{t}+\frac1{Nt}+\frac1N\right)\le C'_a/N .
$$

Converting back to $n$ costs $t^{-a}$, proving (5) with smooth cutoffs. At the common phase $X-Y$ the grid term acquires the factor $\exp(2\pi\mathrm i\,tu\cdot\Delta)$, with $\Delta=(X^{(N)}-X)-(Y^{(N)}-Y)$. Its difference from one through six $u$ derivatives is bounded by $Ct/N$ since $|\Delta|\le4/N$ and $t/N\le c$. Multiplication by the single-band coefficient of order $t^{-1}$ preserves the error bound.

One of the four axis chords has modulus at least $r/2$. In that axis each integer shift preserves the thermal lattice. The multiplier $(1-e^{2\pi\mathrm i(X-Y)_\ell})^6$ gives the sixth backward difference of the full cutoff coefficient. Its integral representation averages a sixth derivative over six unit intervals, with at most $Ct^4$ labels left after enlarging support by six. Combining the differentiated and undifferentiated estimates bounds a band by $Ct^3(1+tr)^{-6}$ and the low difference by $Ct^4(1+tr)^{-6}/N$. The initial finite set has no zero label, and $r\le1$ absorbs the same decay at $t=1$.

For the continuum tail these estimates sum locally uniformly off the diagonals. The resulting function represents the Fourier distribution there, independent of the smooth exhaustion. The discrete high remainder vanishes near the sole zero of the free symbol. Its periodic extension has derivatives bounded by $C_aN^{-1-a}$ because the final common radius is between $cN/2$ and $cN$. Cyclic shifting by $N$ is valid at the grid argument only. The time index starts on a half-integer, but adding $N$ multiplies the phase by $\exp(2\pi\mathrm i N(X^{(N)}-Y^{(N)})_4)=1$. The grid chord differs from $r$ by at most $C/N$. This gives $CN^3(1+Nr)^{-6}$ even in cells touching the seam.

For $r\ge1/N$ both high errors are bounded by $CN^{-3}r^{-6}\le CN^{-1}r^{-4}$. For $p=3,4$ the terms $t^p(1+tr)^{-6}$ through radius $1/r$ sum to at most $C_pr^{-p}$. Above it the decreasing geometric ratio in the upper bound is $2^{p-6}$. For $r<1/N$ absolute discrete summation costs $CN^3$. This proves (4) and the limit retains the paired quaternionic chiral structure.

## 3. Contacts and changes of minimizing tree

The edge root is $g(r)=r^2(1+\log(1/r))$ with $g(0)=0$. Under two independent torus positions, $r\le u<1$ has probability at most $Cu^4$ by the four shortest coordinate distances. The shell $u/2<r\le u$ for $u\ge1/N$ costs at most

$$
 \begin{aligned}
 C u^4 u^4(1+\log(1/u))^2 u^{-6}
   &=C u^2(1+\log(1/u))^2,\\
 C u^4 u^4(1+\log(1/u))^2 N^{-2}u^{-8}
   &=C N^{-2}(1+\log(1/u))^2
 \end{aligned}
$$

for the squared weighted kernel and squared weighted difference, respectively, truncating the latter at $r\ge1/N$. Below the mesh the continuum shells sum to $C N^{-2}(1+\log N)^2$ and the grid contribution is bounded by $CN^{-4}g(1/N)^2N^6$. The squared difference below the mesh follows by triangle. Summing the upper shells uses the sum of squares through $1+\log_2 N$. Taking square roots gives (6).

For the grid chord $r_N$ including its floor, $|r_N-r|\le C/N$ and both radii are at most $Cs$. Since $g'(u)=u(1+2\log(1/u))$, on $0<u\le\min(1,Cs)$ its magnitude is bounded by $C's(1+\log(1/s))$. Hence the absolute change of the edge root costs at most $C N^{-1}s(1+\log(1/s))$. Multiplication by the grid bound $Cs^{-3}$ and the same shell count prove (7), including edges which become contacts.

Fix a matching $\mathcal M$ in the column estimate for $d(T_N)=|\det_{\mathbb C}T_N|^{1/2}$ on the selected chiral lines. At any intermediate graph the minimum product as a function of a single edge root $z$ is $\min(c_1,c_2 z)$. The first coefficient minimizes over trees omitting that edge and is infinite if none exist. The second minimizes the product of the other roots over trees containing it. For a changed edge $e$,

$$
 c_2\le\prod_{\substack{p\in\mathcal M\\p\ne e}}\text{current root on }p.
$$

Indeed an edge outside the matching joins two distinct matched components. Adjoining it creates no cycle and all remaining completion roots are at most one. This proof covers ties and zero roots without division. The minimum has Lipschitz constant at most $c_2$.

For $e$ in the matching use (7) on that pair and (6) on all remaining pairs. For $e$ outside use the uniform $C/N$ change and (6) on every pair. All intermediate roots are bounded by $C g(s)$. Each product now integrates in independent pairs, including the finite color count. Summing over permutations and changed edges controls the tree change. The change of $d$ at fixed continuum tree follows from tube positions (2) by the same independent matching bound with one difference column. This proves (8) without assuming any fixed minimizing tree, also for a single pair and for simultaneous multiple contacts.

## 4. What converges in (3)

The bounded separate $L^2$ norms and (8) bound the $L^1$ difference of the squares by $C_k(1+\log N)^{3/2}/N$. Summation over colors is inside the finite counting measure. This proves integrability of (2) and the first line of (3), with zero free density for unequal counts. Assigning zero on continuum diagonals changes no integral. Repeated grid sites still have product cells of positive measure.

I checked the use of tube positions (1). On its inner ball set $\eta=|H|+1/N$. The sign contour and a hop difference bounded by $C\eta/N$ give the same factor after inserting one difference in the commutators of smooth bands. A Duhamel difference at band $t$ costs the additional factor $C\eta/(Nt)$ relative to a single band. Three commutations require Fourier moments through four. The rank is bounded by $C(Nt)^4$ for $Nt\ge c_0>0$ by the tube count. Smooth bands (4) thus gives the square root weighted norm bound $C\eta(1+\log^+(Nt))/(Nt)^2$ on each difference band, where $\log^+ u=\max(0,\log u)$. This sums from $t=c_0/N$ with the initial cutoff below the gap. On $Nt<1$ the direct Hilbert–Schmidt bound suffices. The determinant comparison then costs $C_k\eta$ in vacuum units. The outer part uses the undivided estimate from tube marks, including the singular fields. Its integral and the inner average of $\eta$ are bounded by $C_{A,M,k}/\log\log N$ on the entire ball.

For a grid tuple $X$ the original ordered masses are $\mu_N(\{X\})$ on this ball and $\mu_{N,\rm f}(\{X\})$ at identity links in their respective vacuum units. The cell construction gives exactly

$$
 \|f_{N,Y}-f_{N,\rm f}\|_1
 =\sum_{X\ {\rm grid\ tuples}} w_N(X)
       |\mu_N(\{X\})-\mu_{N,\rm f}(\{X\})|.
$$

Taking absolute values before color summation and gauge integration bounds this by tube positions (1). Triangle gives the second line of (3), uniformly in the transverse data. A common transverse subset of positive measure inherits it by averaging with its restricted vacuum. This is convergence after spreading mass over the cells. The atomic grid measure itself is singular with respect to Lebesgue measure.

On a set where all pair distances exceed a fixed positive threshold, $W_N$ and $W$ have positive lower bounds and $|W_N-W|\le C_k/N$. There the difference of the unweighted densities is bounded by a fixed constant times $|f_{N,Y}-f|+f/N$, with the same argument for free links. This gives exactly the stated separated-set consequence. No unweighted conclusion through the diagonals or comparison to the unrestricted gauge integral is required.

## Submitted checker

I ran this block at the repository root with Python 3.13.2 and SymPy 1.14.0. All 3,728 checks passed. The submitted manuscript passed strict KaTeX parsing of 10 displays and 140 inline expressions.

```sh
rev=c883f21314f3a956e4eda0f0d36e41689e0f8cf3
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~11"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_tube_density_dec16.md check_overlap_tube_density_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_tube_density_dec16.py" | python3 -I -B -
```

```text
c883f21314f3a956e4eda0f0d36e41689e0f8cf3 c60862ce4ac1e3b6a00725467ecd37b498036684 ec60e23751276a4344bb03ab59cb9acff65373d9
ec60e23751276a4344bb03ab59cb9acff65373d9 b54a291421f9ea434ee240eaa60abb12c07ddf05 84d119c56e99b4cd1dd36f763ce656d77cce1364
9cb19ba623008afe624e87358c7712ce1859dd82 5acee41465353654930f6aa594147471e5031390 663477021a165941173251130af3282fbbb93757 f09dc450fd5b4bbb11179385b6007b544258d1b8
A n1/research/overlap_adjoint_20261205/check_overlap_tube_density_dec16.py
A n1/research/overlap_adjoint_20261205/overlap_tube_density_dec16.md
d317fe25f9957b84a500582bb0051184c49ceb69
f962ac4981f80a227bf7c47b9a5fd4377654f15b445f04b06a300a263432ab68  -
1ee1850a9c483c514bc240005f84c170af316219
9799c07956d889fcf4bd13b29223511badbcd155d69dd47e9cbc19800f9d6006  -
{'circle': 1, 'inverse pole': 1, 'centered': 1, 'alias': 16, 'antiperiodic': 16, 'cyclic differences': 96, 'strength': 4, 'cell factors': 24, 'all trees': 1, 'replacement': 3072, 'floor': 256, 'pointwise': 80, 'squared mesh': 80, 'log cube': 80}
3728 exact checks passed
```

## Independent diagnostic

I ran this block with `python3 -I -B -` in the same versions. It imports no submitted code. All 188,490 checks passed, including 184,320 entries of the temporal inverse identities at $N=96,288$.

I used the donor Clifford blocks and the forward signed temporal shift. Reduction modulo $Z^N+1$ with formal phase $Z$ tests half-shifted frequencies at every grid displacement. Doubling the denominator supplies a countercheck away from the grid. In the low band the second exponent is the rounding phase, kept with the coefficient through all six shifts. The color tests use noncommuting quaternionic entries and all ordered colors on repeated and distinct site lists. The cell tests include every positive color minor. The six-label tests enumerate all trees by Prüfer codes and all six opposite-chirality matchings. Intermediate rational edge roots in $[0,1]$ exercise the general inequality, with 33 strict switches between minimizing with and without the changed edge. The finite graphs and minors test the algebra independently of gauge realizability.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod
import sympy as s

counts = Counter()
def check(name, cond):
    assert cond, name
    counts[name] += 1

E, I, M = s.eye, s.I, s.Matrix
sigma = [M([[0,1],[1,0]]),M([[0,-I],[I,0]]),s.diag(1,-1)]
G = [s.kronecker_product(sigma[1],a) for a in sigma]
G.append(s.kronecker_product(sigma[0],E(2)))
J = s.diag(I*sigma[1],I*sigma[1])
check("grading", prod(G) == s.diag(1,1,-1,-1))
for g,h in product(G,repeat=2):
    check("Clifford", g*h+h*g==2*int(g==h)*E(4))
    check("paired", g*J==J*g.conjugate())
z = s.symbols("z",real=True)
for label in [(0,0,0,1),(0,0,0,-1),(2,-4,8,3),(-6,8,-2,-7)]:
    n = [s.Rational(a,2) for a in label]
    slash = sum((a*g for a,g in zip(n,G)),s.zeros(4))
    p = [2*s.pi*a*z for a in n]
    scalar = -1+sum(1-s.cos(t) for t in p)
    vec = sum((s.sin(t)*g for t,g in zip(p,G)),s.zeros(4))
    W = s.sqrt(scalar**2+sum(s.sin(t)**2 for t in p))
    D = (E(4)+(scalar*E(4)+I*vec)/W)/2
    check("origin", D.subs(z,0) == s.zeros(4))
    slope = D.diff(z).subs(z,0)
    target = -64*I*slash/(s.pi*sum(t*t for t in n))
    check("pole", (slope*target).expand() == 64*E(4))

def sign(d):
    return int(d>0)-int(d<0)
for N in (96,288):
    for i,j in product(range(N),repeat=2):
        for h in (1,-1):
            a = i-h
            b = 1 if 0<=a<N else -1
            def inverse(k):
                return int(k==j)+h*sign(k-j)
            check("temporal inverse",
                  inverse(i)-b*inverse(a%N)==2*int(i==j))
    check("strength", F(2*N,N//32+1)==F(64*N,N+32))

# Reduce polynomials modulo Z**N + 1 for the half-shifted Fourier phase.
def phase(A,j,N):
    c = [0]*N
    for k,t in A.items():
        q,r = divmod((2*k+1)*j,N)
        c[r] += (-1 if q%2 else 1)*t
    return c
def shift(c,k,N):
    out = [0]*N
    for i,x in enumerate(c):
        q,r = divmod(i+k,N)
        out[r] += (-1 if q%2 else 1)*x
    return out
for N in (12,32,96):
    A = {l:l**3+2*l-5 for l in range(-N//2,N//2)}
    B = {l%N:a for l,a in A.items()}
    for j in range(N):
        p = phase(A,j,N)
        check("folding", p == phase(B,j,N))
        check("seam", phase(A,j+N,N)==[-a for a in p])
        C = B
        for k in range(6):
            C = {l:C[l]-C[(l-1)%N] for l in range(N)}
            p = [x-y for x,y in zip(p,shift(p,2*j,N))]
            check("cyclic", p==phase(C,j,N))
    check("off grid", phase(A,1,2*N)!=phase(B,1,2*N))

# A compactly supported low band with a separate rounding phase.
for j in range(-4,5):
    A = {l:(l+3)**2-7 for l in range(-6,7) if abs(2*l+1)>=3}
    C = {(2*l+1,2*l+1):a for l,a in A.items()}
    def evaluate(V):
        res = Counter()
        for (p,q),v in V.items():
            res[j*p+q] += v
        return res
    for k in range(6):
        B = Counter()
        for (p,q),v in C.items():
            B[p,q] += v
            B[p+2,q] -= v
        old = evaluate(C)
        new = evaluate(B)
        check("low band", all(new[t]==old[t]-old[t-2*j]
              for t in set(new)|set(old)|{x+2*j for x in old}))
        C = B

# Noncommuting quaternion entries with a color identity.
def Q(a,b,c,d):
    return M([[a+b*I,c+d*I],[-c+d*I,a-b*I]])
A = [[Q(1,2,0,1),Q(0,1,2,1)],[Q(3,-1,1,0),Q(2,0,1,2)]]
def block(left,right):
    return M.vstack(*(M.hstack(*(A[i][j] if u==v else s.zeros(2)
                     for j,v in right)) for i,u in left))
for plus,minus in (((0,1),(0,1)),((0,0),(1,1)),((0,0),(0,1))):
    total = 0
    positive_cells = 0
    for colors in product(range(3),repeat=4):
        L = list(zip(plus,colors[:2]))
        R = list(zip(minus,colors[2:]))
        X = block(L,R)
        d = X.det().expand()
        check("positive", d.is_nonnegative)
        if len(set(L))<2 or len(set(R))<2:
            check("repeated line", d==0)
        if sorted(colors[:2])!=sorted(colors[2:]):
            check("separate colors", d==0)
        check("seam invariance", (s.diag(-1,-1,1,1)*X).det().expand()==d)
        total += d
        if d>0:
            positive_cells += 1
            for N in (96,288):
                x = s.Rational(64,N+32)
                V = N**4
                check("cell", ((x*V*X).det()/V**4-x**4*d).expand()==0)
    same = 3*block([(i,0) for i in plus],[(i,0) for i in minus]).det()
    split = 6*sum(prod(A[i][j].det() for i,j in zip(plus,per))
                  for per in permutations(minus))
    check("ordered colors", (total-same-split).expand()==0 and total>0)
    check("positive cells",positive_cells>0)
# A product grid supporting both repeated and separate sites.
for k in (1,2,3,4):
    V = 4
    fine = list(product(range(2*V),repeat=k))
    coarse = list(product(range(V),repeat=k))
    def gap(X):
        return F((sum(X)%5)-2,7*V**k)
    step = [V**k*gap(tuple(i//2 for i in X)) for X in fine]
    check("joint L1", sum(map(abs,step))/(2*V)**k==sum(abs(gap(X)) for X in coarse))
edges = list(combinations(range(6),2))
def tree(code):
    leaves = set(range(6))
    out = []
    for j,h in enumerate(code):
        i = min(leaves-set(code[j:]))
        leaves.remove(i)
        out.append(edges.index(tuple(sorted((i,h)))))
    out.append(edges.index(tuple(sorted(leaves))))
    return tuple(sorted(out))
trees = {tree(word) for word in product(range(6),repeat=4)}
check("trees", len(trees)==1296)
pairs = [tuple(edges.index((i,j)) for i,j in enumerate(perm))
         for perm in permutations(range(3,6))]
switches = 0
for t in range(10):
    r = [((1+5*t)*i+3*t+1)%17 for i in range(15)]
    new = [1+(11*i+9*t)%16 for i in range(15)]
    if t==0:
        r = [0 if i//3==j//3 else 16 for i,j in edges]
    def weight(T):
        return prod(r[e] for e in T)
    for e in range(15):
        old = r[e]
        prior = min(map(weight,trees))
        c1 = min(weight(T) for T in trees if e not in T)
        c2 = min(prod(r[i] for i in T if i!=e) for T in trees if e in T)
        check("old minimum", prior==min(c1,c2*old))
        r[e] = new[e]
        after = min(map(weight,trees))
        check("new minimum", after==min(c1,c2*r[e]))
        switches += int((c1-c2*old)*(c1-c2*r[e])<0)
        for matching in pairs:
            part = [i for i in matching if i!=e]
            # All roots have denominator 16. Four edges remain in c2.
            limit = prod(r[i] for i in part)*16**(4-len(part))
            check("forest", c2<=limit)
            check("edge", abs(after-prior)<=limit*abs(r[e]-old))
check("strict switches", switches>0)

h = s.symbols("h",integer=True,nonnegative=True)
j = s.symbols("j",integer=True,nonnegative=True)
check("shell cube", s.simplify(s.summation((1+j)**2,(j,0,h))-
      (h+1)*(h+2)*(2*h+3)/6)==0)
tail = s.summation((1+h+j)**2/4**j,(j,0,s.oo))
check("contact tail", s.simplify(tail-
      4*(h+1)**2/3-8*(h+1)/9-s.Rational(20,27))==0)
for p in (3,4):
    check("annuli", s.summation(2**((p-6)*j),(j,1,s.oo)) ==
          s.Rational(1,2**(6-p)-1))
print("strict switches",switches)
print(dict(counts))
print(sum(counts.values()),"independent checks passed")
```

```text
strict switches 33
{'grading': 1, 'Clifford': 16, 'paired': 16, 'origin': 4, 'pole': 4, 'temporal inverse': 184320, 'strength': 2, 'folding': 140, 'seam': 140, 'cyclic': 840, 'off grid': 3, 'low band': 54, 'positive': 243, 'seam invariance': 243, 'cell': 78, 'separate colors': 198, 'ordered colors': 3, 'positive cells': 3, 'repeated line': 72, 'joint L1': 4, 'trees': 1, 'old minimum': 150, 'new minimum': 150, 'forest': 900, 'edge': 900, 'strict switches': 1, 'shell cube': 1, 'contact tail': 1, 'annuli': 2}
188490 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
