# Independent technical review of the fine overlap susceptibility criterion

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(8), including both equivalences.** I found no blocking defect. At each fixed $j\ge1$, the last integrated mass coefficient controls all independent fine degrees through $4j$ at weight $V^{-1/4}$. The absolute comparison with the transported free Gaussian needs the low-mark part of that coefficient. The paper establishes criteria. It leaves the required uniform success probability, its convergence to one and the normalization of transported terminal rows open.

I read the [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7696908649), `work/github_7696908649.txt`, Git blob hash `855823e7845e45f500c05f5b0b22c83de8aa5354`, SHA-256 `f5e1188d9ea75873d0e355a860ac94983eec2469232c97139c281578e4a88cba`. It gives the exact norm coefficients, degree-four bounds, finite list criterion and translation estimate at exponent $h$. The submission reduces the list to its last member, supplies the two-sided absolute comparison, and caps the exponent using the number of changed sites.

I authored neither reviewed file and contributed no part of the present proof. I authored the upstream geometric transport note used for the rectangle range and contributed the loss observation credited in local spectral law §3. I previously reviewed massless exterior, threshold erasure, narrow mark, calibrated exterior, exterior marks, anisotropic weights, rectangle moments and related estimates. I checked their uses here independently.

## Immutable inputs

The input main is the sole parent. Its first parent is the proposal main, with the identical massless exterior blob. The reviewed commit adds exactly the first two files. All project paths are relative to `n1/research/overlap_adjoint_20261205`. The other project files agree with input main. SHA-256 uses raw Git payloads without headers. The last two rows give [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) identifiers checked against the project manifest and SHA-256 values recorded in the pinned joint complex contact review. The donor blobs are absent from the project object store. I used the full-operator audit for the adjoint thermal seam. This review used no remote retrieval or Lean build.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Proposal main | `24b09ec0a21a1b1775dd57cdc3cb8a5342f88762` | `3c24f1043afb37aa8d23d218da4cf8c1b90bcfc8` | `a2e4994f8a6fa3dbbada56e5c10873e876b8b18d6c15ad2eb8cc953a1b95e99c` | `67fbafd5b664898154ed30ecb457b1f38e02eb6ce8529f00f946c9bfa254750c` |
| Input main and sole parent | `6fd28f3af25777c433c325f7bbaa1538a0fc91b9` | `757db6bdd56353d786b89c8bc3a8e07c3eb36ba3` | `8373b1b96c9125134bdd79b08d973b4b561a1062b11d8a92333324c462a3b342` | `97d6251284a75b4700925d31cd56787dab7623e6a5dc4a0be22aa027f21b51ec` |
| Reviewed | `6ac589a683ddd890b3ea77659c37a3417ed16230` | `98624273ae704616bb7f8a4f8af7609a3ad59378` | `ff1e62a97ae74f559bfde513e190e7c9d4b820cef9b81aaf9d66197bf307844d` | `1ae732f3f064a359157a864c30ce575695238e0def220fe3a0b41677c03d0daa` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_fine_susceptibility_dec14.md` | `1c02ecf7185b8a5dafeed5474473c7b7d565c215` | `43e9e1f3d7e75869bad4b186a632f4ca3d65ad7f1306912e431a46466f71e762` |
| `check_overlap_fine_susceptibility_dec14.py` | `0e465a3351701e6ab5050fa992649955b6102d3a` | `b3be226b81182a8be07310038754474d5819bf0ebb5ac479f4946def40b81471` |
| `overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_narrow_mark_dec13.md` | `da31433a12b5ad56f579bb48db40773a2e69ab41` | `f6ca97c734f38543505b53333e1dd756231727a103d402f3b8b424c7d0ea62d9` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `overlap_anisotropic_contact_dec14.md` | `7ac6ec6911be3de60ba77d1da3eceb2aa2de8f05` | `927e9e764c26a386a95cd47ecd10209d3ba5276d3eaa73fa7c083d672c5b936a` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `e01_symmetry_audit.md` | `a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a` | `b93276188d784e7068d47520a4b9ed5302e9b79a34fbb0a72ad105c3fb08bc75` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` | `e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_calibrated_exterior_dec13.md` | `0995b475999c7faa26da00d58d04d410007c9787` | `89e8ebdf9e05d494272154de51580e6d3ce3e66d6b180e0bf1ea190d6671001a` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_sharp_response_dec13.md` | `5f8fbb642d15e22981fd77cfee0aa7e124c78140` | `31afd0f6e7e02d688f18c748565907c2f3744348df8d8eb23d8df6dc98b0b21d` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | `cda0a113fefa2af668108ba4b8bef181db24f0164b7d3d79c4b8e750eb23d45e` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `overlap_joint_complex_contact_dec14_review.md` | `35741f68ae12296ea6fc2cc867057075662e82ce` | `8c720af58834c926324025d6b9ffd3ee46d848e7f879eee7c76787ceb3de5ae3` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## Coefficients at regular and singular fields

I retain the positive Berezin exponent for the physical gluino, the auxiliary divisor $\operatorname{Pf}(-C)$ for charge matrix $C$, the $24V$ independent tags at weight $w$, the original smooth gauge collar $d\mu_\beta$, periodic links and spatial spin, and antiperiodic time spin. Here $N=32\cdot3^i$, $V=N^4$, and $\beta/\log N$ stays in the specified compact positive interval. The index theorem at zero twist gives index divisible by four. Even chiral nullities then give total nullity divisible by four. Charge degeneracy and conjugate pairing group the nonreal spectrum into quartets. The remaining multiplicity at one is divisible by four by subtraction.

For each squared singular value $v_i$ of the half overlap $D$, counted once per quartet, the physical factor in the mass polynomial is $v_i+m^2(1-v_i)$. The sign is fixed by the oriented value one at $m=1$. Write $p_{2j}$ for its full product coefficient of $m^{2j}$, $P_{2j}$ for the integral, $Z_0=P_0>0$ and $R_j=P_{2j}/(V^j Z_0)$ as in the submission. With $u=w^4$, a physical quartet contributes two skew pairs of size $1/\sqrt{v_i}$ at positive $v_i$. Multiplying their norm by the vacuum factor gives $v_i+u$. The $6V$ auxiliary pairs supply $(1+u)^{3V}$. Thus the norm of the original source $\Phi$ is

$$
Q(u)=(1+u)^{3V}\prod_{i\ \mathrm{quartets}}(v_i+u)
=\sum_{\substack{0\le i\le3V\\\mathrm{quartet\ counts}}}
 p_{2i}u^i(1+u)^{6V-i}.
$$

The second equality uses $v_i+u=v_i(1+u)+u(1-v_i)$. At a zero the undivided Berezin formula in massless exterior §2 gives the same identity by invertible angles with the low projection held fixed. Equivalently a null quartet forces four physical slots, supplying $w^4$. With exactly $t$ null quartets the first nonzero degree is $4t$ and its norm is $w^{4t}p_{2t}$ at $w>0$. No fieldwise division by $p_0$ is needed.

Only even degrees occur and their coefficient spaces are orthogonal. For degree $2h$ this gives

$$
\|[\Phi]_{2h}\|_1^2=w^{4h}[u^h]Q^2
=w^{4h}\sum_{\substack{i+k\le h\\\mathrm{quartet\ counts}}}
 \binom{12V-i-k}{h-i-k}p_{2i}p_{2k}.
$$

Here the coefficient lists have zero extension. For $h=1,2$ the coefficients before multiplying by the weight are

$$
\begin{aligned}
[u]Q^2 &=p_0(12V p_0+2p_2),\\
[u^2]Q^2&=\binom{12V}2p_0^2+2(12V-1)p_0p_2+p_2^2+2p_0p_4.
\end{aligned}
$$

For positive $v_i$, expanding the square of the sum of odds gives $p_2^2-2p_0p_4=p_0^2\sum_{i\ \mathrm{quartets}}((1-v_i)/v_i)^2\ge0$. At $p_0=0$ the inequality is immediate. Use $(12V-1)^2\le2\binom{12V}2$ for the upper bound. At $w=V^{-1/4}$ apply Cauchy–Schwarz to the first line and the integral triangle inequality to the vector $(\sqrt{\binom{12V}2}p_0,p_2)$ for the lower bound in the second. With $B_h=Z_0^{-1}\int\|[\Phi]_{2h}\|_1\,d\mu_\beta$ this gives

$$
B_1\le\sqrt{12+2R_1},\qquad
\sqrt{\binom{12V}2/V^2+R_1^2}\le B_2
\le \sqrt{\binom{12V}2}/V+\sqrt2 R_1.
$$

One forced quartet contributes $p_2/V$ to the degree-four field norm and zero at degree two.

## Last coefficient and all lower degrees

The bulk estimate gives at least $12V/64$ complex singular coordinates in the band $[1/256,255/256]$ of squared singular values. Hence at least $\lceil3V/64\rceil$ quartets have odds at least $1/255$ and positive $v_i$. Extend each nonzero $i$-mark term to a $j$-mark term by adding $j-i$ available band indices. There are at most $\binom ji$ predecessors of any target. A low mark, meaning $v_i\le1/\beta$, persists under extension. Consequently for the full coefficients and their parts $\ell_j$ with at least one low mark,

$$
\begin{aligned}
\binom ji p_{2j}&\ge255^{i-j}\binom{\lceil3V/64\rceil-i}{j-i}p_{2i},\\
\binom ji \ell_j&\ge255^{i-j}\binom{\lceil3V/64\rceil-i}{j-i}\ell_i
\qquad(0\le i<j).
\end{aligned}
$$

This proves (4) for fixed $j$ and sufficiently large $V$. At $i=0$ it gives $P_{2j}>0$. The coefficient $a_j=[u^j]Q$ then satisfies

$$
p_{2j}\le a_j=
\sum_{\substack{0\le i\le j\\\mathrm{quartet\ counts}}}
\binom{6V-i}{j-i}p_{2i}\le C_jp_{2j}.
$$

Convolution with each nonnegative linear factor preserves log concavity and consecutive support, including initial monomial shifts. Indeed under $a_i\mapsto v a_i+a_{i-1}$ the new log-concavity difference is

$$
v^2(a_i^2-a_{i-1}a_{i+1})+
v(a_ia_{i-1}-a_{i-2}a_{i+1})+
(a_{i-1}^2-a_{i-2}a_i)\ge0
$$

by adjacent ratios on the support and zero extension. Thus $a_j^2\le[u^{2j}]Q^2\le(2j+1)a_j^2$. The same centering for $p_{2i}$ in (3) proves the proposal’s finite list bound. Grouping at $i+k=l$ gives at most $l+1$ terms, each bounded by the central product. Using $\binom{12V-l}{h-l}\le(12V)^{h-l}/(h-l)!$ and integral Cauchy–Schwarz gives

$$
B_h\le\sum_{\substack{0\le l\le h\\\mathrm{combined\ counts}}}
\sqrt{\frac{(l+1)12^{h-l}}{(h-l)!}
 R_{\lfloor l/2\rfloor}R_{\lceil l/2\rceil}} .
$$

For (5) use the factor $(1+u)^{6V}$ of $Q^2$. Each cofactor monomial of degree $i\le h<2j$ has

$$
\frac{\binom{6V}{2j-i}}{\binom{6V}{h-i}}
=\prod_{r=h+1}^{2j}\frac{6V-r+i+1}{r-i}
\ge(6V-2j+1)^{2j-h}\frac{h!}{(2j)!}.
$$

This proves (5) for every nonnegative cofactor. Summing with weights $V^{-h}$ and taking the square root gives the pointwise bounds

$$
V^{-j}p_{2j}\le \|[\Phi]_{4j}\|_1
\le \|[\Phi]_{\le4j}\|_1\le C_jV^{-j}p_{2j}.
$$

Integration proves (1). No constant is asserted uniform in $j$.

## Removing low physical slots

The comparison $\Phi_>$ is the orthogonal projection retaining no low physical slot in the spectral frame, leaving every auxiliary slot. It preserves degree. Each of the $d$ low quartets replaces $v_i+u$ by $v_i$ in $Q$. Hence the projected norm is

$$
Q_>(u)=\sum_{\substack{0\le i\le3V-d\\\mathrm{high\ counts}}}
(p_{2i}-\ell_i)u^i(1+u)^{6V-d-i}.
$$

At a forced zero $Q_>=0$ identically. In every case $\|[\Phi-\Phi_>]_{2h}\|_1^2=V^{-h}[u^h](Q^2-Q_>^2)$, and the difference polynomial retains $(1+u)^{6V}$ with nonnegative cofactor.

Write $d_n=[u^n](Q-Q_>)$. The central splitting contributes $a_j^2-(a_j-d_j)^2\ge d_j^2$. For a specified low factor $v_l+u$ write $b_i^{(l)}$ for the coefficients with that single factor deleted. Each term of $d_n$ chooses between one and $n$ low powers of $u$, so

$$
d_n\le\sum_{l\ \mathrm{low\ quartets}} b_{n-1}^{(l)}
\le n d_n.
$$

Suppress the factor label in $b$ for one calculation. Centering separately at the two total degrees gives for $1\le n\le2j$

$$
b_{n-1}a_{2j-n}
=v_l b_{n-1}b_{2j-n}+b_{n-1}b_{2j-n-1}
\le v_l b_{j-1}b_j+b_{j-1}^2=b_{j-1}a_j.
$$

The support argument includes a zero factor and $n=2j$. As $d_0=0$, this yields a slightly smaller admissible upper constant in (6),

$$
d_j^2\le[u^{2j}](Q^2-Q_>^2)
\le2\sum_{\substack{1\le n\le2j\\\mathrm{degree\ splittings}}}
 d_n a_{2j-n}
\le4j^2a_jd_j\le4j(2j+1)a_jd_j.
$$

For (7) the $\ell_i$ terms in $d_j$ have total between $\ell_j$ and $C_j\ell_j$ by (4). The remaining binomial difference at available high count $i<j$ is at most $d\binom{6V-i-1}{j-i-1}$ by marking one of the $d$ removed factors among the choices. At $i=j$ it vanishes. This gives exactly the $d/V$ term in (7).

## Absolute error and equivalences

Use $\beta^{-1/2}$ as the threshold on singular values and $q=(\log\beta)/\sqrt\beta$. The good event in threshold erasure §§2–3 gives

$$
\frac dV\le C(\log\beta/\beta)^2,\qquad
\left|V^{-1}\sum_{i\ \mathrm{high}} w_i-\alpha_N\right|\le Cq^2,\qquad
\sum_{i\ \mathrm{high}}w_i^2\le CV(\log\beta)^2,
$$

where $w_i=(1-v_i)/v_i$ on the high set and $\alpha_N$ is the free quartet odds sum per volume at the same seam. The narrow mark bound gives $0<c\le\alpha_N\le C$.

The high-only coefficient is $p_0$ times the elementary symmetric polynomial in those odds, including on singular fields where both sides vanish. In the ordered power of the sum for count $i\ge2$, the terms with some repeated entry cost at most

$$
\binom i2\left(\sum_{l\ \mathrm{high}}w_l^2\right)
          \left(\sum_{l\ \mathrm{high}}w_l\right)^{i-2}.
$$

After division by $i!V^i$ this is at most $C_j(\log\beta)^2/V\le C_j q^2$. Counts zero and one have no repetition. Consequently $V^{-i}(p_{2i}-\ell_i)=p_0[\alpha_N^i/i!+O_j(q^2)]$ on the event. Its complement has vacuum probability at most $\exp[-V/(\beta(\log\beta)^2)]$. There $V^{-i}(p_{2i}-\ell_i)\le p_0(3\beta)^i/i!$ and $d/V\le3$. At fixed $j$ this exceptional contribution is bounded by $C_jq^2$ after integration. The $\ell_i$ terms in (7) already have a fieldwise estimate, so exceptional fields require no assumption on the full $R_j$.

In the $j$-mark law let $b_{0,j}$ be the probability all marks are high, and $L_j=R_j(1-b_{0,j})$. Integrating (7) and the high coefficient identity gives

$$
R_j b_{0,j}=R_j-L_j=\alpha_N^j/j!+O_j(q^2),\qquad
L_j\le\frac{\int d_j\,d\mu_\beta}{V^j Z_0}\le C_j(L_j+q^2).
$$

Use (5) on the difference, then (6) and Cauchy–Schwarz. The degree $4j$ lower and full prefix upper bounds are

$$
\begin{aligned}
L_j&\le Z_0^{-1}\int\|[\Phi-\Phi_>]_{4j}\|_1\,d\mu_\beta,\\
Z_0^{-1}\int\|[\Phi-\Phi_>]_{\le4j}\|_1\,d\mu_\beta
&\le\frac{C_j}{V^jZ_0}
\sqrt{\int a_j\,d\mu_\beta\int d_j\,d\mu_\beta}
\le C_j\sqrt{R_j(L_j+q^2)}.
\end{aligned}
$$

Massless exterior (5) applies at $Vw^4=1$ with its original $p_0e^{B'}$ built from the transported free massless inverse $K=F A_{\rm f}^{-1}F^\dagger$. Its integrated remainder bound is $Cq$ in vacuum units. It holds after either degree projection by contractivity. The inverse comparison used there applies above the threshold, with the intermediate band through $\sqrt{\log\beta/\beta}$ costing at most $CV(\log\beta/\beta)^2\beta=CVq^2$ in squared Hilbert–Schmidt norm. The absolute high comparison uses the original vacuum factor. Thus for the normalized integrated errors of the paper,

$$
L_j-C_jq\le E_{4j}\le E_{\le4j}\le C_j[q+\sqrt{R_j(L_j+q^2)}].
$$

In particular $R_j b_{0,j}$ stays between positive constants. By (1), boundedness through degree $4j$ is equivalent to $\liminf b_{0,j}>0$. If $E_{4j}\to0$, then $L_j\to0$. Conversely $L_j\to0$ bounds $R_j$ and forces $E_{\le4j}\to0$. Also $L_j/R_j=1-b_{0,j}$ with $R_j$ bounded below, and $b_{0,j}\to1$ itself bounds $R_j$. Finally $R_j-\alpha_N^j/j!=L_j+O_j(q^2)$. This proves all stated equivalences without a limit assumption on $\alpha_N$.

## Local changes of weight

For a deterministic squared weight multiplier $W_x\ge1$ at site $x$, let $s>0$ count changed sites. A coefficient of degree $2h$ has $n_x\le24$ tags at $x$. Its changed sites therefore contain at most $2k$ tags with $k=\min(h,12s)$. The multiplier is $\prod_x W_x^{n_x/2}$. Use weighted arithmetic-geometric means on $W_x^k$ for the changed sites with weights $n_x/(2k)$ and give the remaining weight to one. Squaring the nonnegative increment and using convexity yields

$$
\left(\prod_x W_x^{n_x/2}-1\right)^2
\le\sum_{x\ \mathrm{sites}}\frac{n_x}{2k}(W_x^k-1)^2 .
$$

The signed translation of both lists shifts the entire tag set. Wrap signs and exterior reordering preserve its squared coefficient modulus. The translation mean count at each site is $2h/V$. Averaging the squared norm inequality at fixed links, applying Jensen to that finite average and then integrating the translation-invariant gauge law gives

$$
Z_0^{-1}\int\|[\Phi_W-\Phi]_{2h}\|_1\,d\mu_\beta
\le B_h\sqrt{\frac h{kV}\sum_{x\ \mathrm{sites}}(W_x^k-1)^2}.
$$

For $s=0$ the difference is zero. At $k=h$ this recovers the proposal. Without subtraction, apply the same argument directly to $W_x^{2h}$ with weights $n_x/(2h)$ to allow arbitrary $W_x\ge0$ and obtain $B_h(V^{-1}\sum_{x\ \mathrm{sites}} W_x^{2h})^{1/2}$. On the homogeneous weight of calibrated exterior (1), $B_h\le C$. Changing a single site to $W_x=(1+\sqrt{\rho V})^{1/h}$ thus costs at most $C\sqrt\rho$ in this degree. That application uses the calibrated weight. It gives no automatic bound on $R_1$ at $w=V^{-1/4}$.

## Reproduction

Run from the project repository with Python 3.13.2. Strict KaTeX 0.16.21 parsed 19 displayed and 149 inline formulas in the manuscript. The submitted checker clears one denominator per quartet and tests coefficient identities, deletion, extension and translated weights.

```sh
rev=6ac589a683ddd890b3ea77659c37a3417ed16230
sub=n1/research/overlap_adjoint_20261205
base=6fd28f3af25777c433c325f7bbaa1538a0fc91b9
git show -s --format='%H %T %P' "$rev" "$base" 24b09ec0a21a1b1775dd57cdc3cb8a5342f88762
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_fine_susceptibility_dec14.md check_overlap_fine_susceptibility_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_fine_susceptibility_dec14.py" | python3 -I -B -
```

```text
6ac589a683ddd890b3ea77659c37a3417ed16230 98624273ae704616bb7f8a4f8af7609a3ad59378 6fd28f3af25777c433c325f7bbaa1538a0fc91b9
6fd28f3af25777c433c325f7bbaa1538a0fc91b9 757db6bdd56353d786b89c8bc3a8e07c3eb36ba3 24b09ec0a21a1b1775dd57cdc3cb8a5342f88762 3fafe84030406dc7b500f488c66e3d4e70acbee4
24b09ec0a21a1b1775dd57cdc3cb8a5342f88762 3c24f1043afb37aa8d23d218da4cf8c1b90bcfc8 7a038c7d8093a3654e7c7b6b8106b8771df52725 e7c7ad3ec55a3d574c5c850917c37e024ee376e9
A n1/research/overlap_adjoint_20261205/check_overlap_fine_susceptibility_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_fine_susceptibility_dec14.md
1c02ecf7185b8a5dafeed5474473c7b7d565c215
43e9e1f3d7e75869bad4b186a632f4ca3d65ad7f1306912e431a46466f71e762  -
0e465a3351701e6ab5050fa992649955b6102d3a
b3be226b81182a8be07310038754474d5819bf0ebb5ac479f4946def40b81471  -
{'independent norms': 10500, 'four slots': 324, 'cross term': 324, 'high contact': 7632, 'fourth degree cost': 7632, 'central': 7632, 'missing term': 7632, 'one marked factor': 78336, 'bulk extension': 24264, 'null vacuum': 72, 'site capacity': 1152, 'translation': 1152, 'increment': 1152, 'original power': 1152}
148956 exact assertions passed
```

## Independent exact diagnostic

Run the following block with `python3 -I -B -`. I multiply the Berezin factors with exterior signs before extracting coefficients. Each synthetic physical block has charge $\operatorname{diag}(i\sigma_2,i\sigma_2)$ with $\sigma_2$ the second Pauli matrix. For the integer `v` in the code the actual squared singular value is `v/10`. The skew entries in `physical` represent $C[D+t(1-D)]$ at probe mass $t$. The physical source has one common multiplier ten per block, so `p[j]` represents $10^{3V}p_{2j}$. The auxiliary block uses $-C$. Degree Gram coefficients are computed directly, with polynomial square roots recovered by exact integer recurrence and checked by squaring.

The low set includes the tie at $1/5$. The comparison uses the covariance of the block with `v=5` and the original field’s vacuum prefactor. Positive finite mixtures test the integrated inequalities with the actual comparison remainder and integer lower and upper bounds for radicals. The last test implements signed translations of ordered tag sets, including odd local occupations. These are algebraic tests of the proof steps. The gauge event and the transported free inverse estimate enter analytically from the pinned sources.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, isqrt, prod

checks = Counter()
def test(key, ok):
    if not ok:
        raise AssertionError(key)
    checks[key] += 1

# Variables 0..3 are integrated. Variables 4..7 are sources.
def berezin(edges, scale):
    form = {0:F(1)}
    for i,k,x in edges + [(i+4,i,1) for i in range(4)]:
        for mask,c in list(form.items()):
            if mask & ((1<<i)|(1<<k)):
                continue
            inv = (mask>>i).bit_count()+(mask>>k).bit_count()+(i>k)
            dest = mask|(1<<i)|(1<<k)
            form[dest] = form.get(dest,0)+(-1)**inv*c*x
    b = [scale*form.get(15|(s<<4),0) for s in range(16)]
    test('integral slots', all(int(x)==x for x in b))
    return list(map(int,b))

def physical(v,t=0):
    y = F(v+(10-v)*t,10)
    r = F(isqrt(v*(10-v))*(1-t),10)
    return [(0,1,y),(2,3,y),(0,3,-r),(1,2,-r)]

def gram(b,c):
    return [sum(x*y for i,(x,y) in enumerate(zip(b,c)) if i.bit_count()==2*h)
            for h in range(3)]

aux = berezin([(0,1,-1),(2,3,-1)],1)
test('auxiliary', gram(aux,aux)==[1,2,1])
basis = {}
for v in (0,1,2,5,8,9,10):
    basis[v] = b = berezin(physical(v),10)
    test('physical', b[0]==v and gram(b,b)==[v*v,20*v,100])
    for t in (-2,-1,0,1,2):
        test('mass',berezin(physical(v,t),10)[0]==v+(10-v)*t*t)

def dot(left,right):
    c = [1]
    for x,y in zip(left,right):
        z = [0]*(len(c)+2)
        for i,a in enumerate(c):
            for k,b in enumerate(gram(x,y)):
                z[i+k] += a*b
        c = z
    return c

def root(c):
    a = [0]*((len(c)+1)//2)
    r = next((i for i,b in enumerate(c) if b),None)
    if r is None:
        return a
    j = r//2
    a[j] = isqrt(c[r])
    for n in range(j+1,len(a)):
        a[n] = (c[n+j]-sum(a[i]*a[n+j-i] for i in range(j+1,n)))//(2*a[j])
    test('exact square',all(b==sum(a[i]*a[h-i] for i in range(len(a))
                                   if 0<=h-i<len(a)) for h,b in enumerate(c)))
    return a

def triangle(x,y,z):
    return min(x,y,z)>=0 and (z-x-y)**2<=4*x*y

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def field(v):
    M = len(v)
    V = M//3
    low = {i for i,x in enumerate(v) if x<=2}
    d = len(low)
    hard = sum(0<x<10 for x in v)
    f = [basis[x] for x in v]+[aux]*M
    g = [[x]+[0]*15 if i in low else basis[x] for i,x in enumerate(v)]+[aux]*M
    # Reference covariance from v=5, with the original vacuum prefactor.
    ref = [[x*y//5 for y in basis[5]] for x in v]+[aux]*M
    A,B,C = dot(f,f),dot(g,g),dot(ref,ref)
    test('projection',dot(f,g)==B)
    delta = [x-y for x,y in zip(A,B)]
    err = [x+y-2*z for x,y,z in zip(A,C,dot(f,ref))]
    rem = [x+y-2*z for x,y,z in zip(B,C,dot(g,ref))]
    a,b = root(A),root(B)
    diff = [x-y for x,y in zip(a,b)]
    p,ell = [0]*(M+1),[0]*(M+1)
    for j in range(M+1):
        for S in combinations(range(M),j):
            mass = prod(10-x if i in S else x for i,x in enumerate(v))
            p[j] += mass
            if low.intersection(S):
                ell[j] += mass
    high = [2520*(10-x)//x for x in v if x>2]
    if 0 in v:
        t = v.count(0)
        test('saturation',not any(B) and not any(A[:2*t]) and A[2*t]==p[t]**2>0)
        test('singular error',err==A and not any(rem))
    for h,val in enumerate(A):
        test('degree identity', val==sum(p[i]*p[k]*choose(12*V-i-k,h-i-k)
                  for i in range(M+1) for k in range(M+1)))
        test('degree triangle',triangle(delta[h],rem[h],err[h]))
    for j in range(1,M+1):
        test('central',p[j]**2<=a[j]**2<=A[2*j]<=(2*j+1)*a[j]**2)
        test('deletion',diff[j]**2<=delta[2*j]<=4*j*j*a[j]*diff[j])
        test('high binomial',b[j]==sum((p[i]-ell[i])*choose(6*V-d-i,j-i)
                                       for i in range(j+1)))
        low_terms = sum(ell[i]*comb(6*V-i,j-i) for i in range(j+1))
        extra = sum((p[i]-ell[i])*d*comb(6*V-i-1,j-i-1) for i in range(j))
        test('union',ell[j]<=low_terms<=diff[j]<=low_terms+extra)
        collision = p[0]*sum(high)**j-factorial(j)*(p[j]-ell[j])*2520**j
        cap = 0 if j==1 else p[0]*comb(j,2)*sum(x*x for x in high)*sum(high)**(j-2)
        test('repetitions',0<=collision<=cap)
        if j<=hard:
            for i in range(j):
                for c in (p,ell):
                    test('extension',comb(hard-i,j-i)*c[i]<=comb(j,i)*9**(j-i)*c[j])
        for h in range(2*j):
            for c in (A,delta):
                test('prefix',c[h]*(6*V-2*j+1)**(2*j-h)*factorial(h)
                              <=c[2*j]*factorial(2*j))
        test('prefix triangle',triangle(*(sum(c[h]*V**(2*j-h) for h in range(2*j+1))
                                          for c in (delta,rem,err))))
    return p,ell,a,diff,err,rem,delta

for V in (1,2,3):
    values = (0,1,2,5,8,9,10)
    samples = [(x,)*(3*V) for x in values]
    samples += [tuple(values[(i*i+3*i+t+2*t*i)%7] for i in range(3*V))
                for t in range(7)]
    samples += [(0,)*i+(5,)*(3*V-i) for i in range(1,3*V)]
    rows = [field(v) for v in samples]
    def integral(k,j):
        return sum(t*r[k][j] for t,r in enumerate(rows,1))
    for j in range(1,3*V+1):
        den = V**j*integral(0,0)
        R = F(integral(0,j),den)
        L = F(integral(1,j),den)
        success = F(sum(t*(r[0][j]-r[1][j]) for t,r in enumerate(rows,1)),integral(0,j))
        test('law',0<success<1 and R*success==R-L and 0<L<=F(integral(3,j),den))
        # Exact integer lower and upper bounds for each radical.
        def bounds(k,prefix):
            lo = hi = 0
            for t,r in enumerate(rows,1):
                y = sum(r[k][h]*V**(2*j-h) for h in range(2*j+1)) if prefix else r[k][2*j]
                z = isqrt(y)
                lo += t*z
                hi += t*(z+(z*z<y))
            return lo,hi
        test('integrated lower',integral(1,j)<=bounds(4,False)[0]+bounds(5,False)[0])
        factor = sum(F(V,6*V-2*j+1)**(2*j-h)*factorial(2*j)/factorial(h)
                     for h in range(2*j+1))
        ceiling = 4*j*j*factor*integral(2,j)*integral(3,j)
        test('integrated deletion',bounds(6,True)[1]**2<=ceiling)
        test('integrated upper',max(0,bounds(4,True)[1]-bounds(5,True)[0])**2<=ceiling)

# Four sites with two periodic coordinates. The low bit is time.
def shift(word,r):
    perm = [24*((i//24)^r)+i%24 for i in word]
    wraps = sum((r&1)&(i//24) for i in word)
    inversions = sum(a>b for a,b in combinations(perm,2))
    return (-1)**(wraps+inversions),tuple(sorted(perm))

V = 4
for h in (1,2,3,7,12,13,19,24,26,37,48):
    coeffs = {}
    for off in range(0,41,5):
        word = tuple(sorted((i*(1+6*off)+off)%96 for i in range(2*h)))
        test('capacity',len(set(word))==2*h)
        coeffs[word] = (-1)**off*(1+off)
    norm = sum(c*c for c in coeffs.values())
    orbit = []
    for r in range(V):
        shifted = {}
        for word,c in coeffs.items():
            sgn,u = shift(word,r)
            test('signed translation',shift(u,r)==(sgn,word))
            shifted[u] = sgn*c
        test('isometry',sum(c*c for c in shifted.values())==norm)
        orbit.append(shifted)
    for t in ((1,1,1,1),(0,2,0,3),(3,1,1,1),(2,1,4,1),(1,2,2,3),(2,3,2,3)):
        mass = change = 0
        for row in orbit:
            for u,c in row.items():
                multiplier = prod(t[i//24] for i in u)
                mass += (c*multiplier)**2
                change += (c*(multiplier-1))**2
        test('nonnegative profile',mass<=norm*sum(x**(4*h) for x in t))
        if min(t)>=1:
            sites = sum(x>1 for x in t)
            k = min(h,12*sites)
            if not k:
                test('unchanged',change==0)
            else:
                test('local increment',k*change<=h*norm*sum((x**(2*k)-1)**2 for x in t))
                test('proposal',change<=norm*sum((x**(2*h)-1)**2 for x in t))

print(dict(checks))
print(sum(checks.values()),'independent exact checks passed')
```

```text
{'integral slots': 43, 'auxiliary': 1, 'physical': 7, 'mass': 35, 'projection': 57, 'exact square': 85, 'saturation': 29, 'singular error': 29, 'degree identity': 1497, 'degree triangle': 1497, 'central': 360, 'deletion': 360, 'high binomial': 360, 'union': 360, 'repetitions': 360, 'prefix': 5940, 'prefix triangle': 360, 'extension': 1632, 'law': 18, 'integrated lower': 18, 'integrated deletion': 18, 'integrated upper': 18, 'capacity': 99, 'signed translation': 364, 'isometry': 44, 'nonnegative profile': 66, 'unchanged': 11, 'local increment': 44, 'proposal': 44}
13756 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
