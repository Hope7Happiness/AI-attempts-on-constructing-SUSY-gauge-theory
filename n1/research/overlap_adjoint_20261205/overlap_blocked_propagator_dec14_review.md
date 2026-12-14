# Independent technical review of the blocked overlap propagators and their ordered products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01–D02. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(13) at the revised head.** No blocking issue remains. At positive mass the result controls each fixed order of the contracted ordered list. At zero mass (3) controls the stated high projection with the contact retained, and (13) controls the full pair in terms of the first susceptibility. The comparison uses the original gauge law and free values at the same lattice and mass.

I flagged the scope of the fixed-order consequence in §1 of the initial proof, blob `13d3ea72f40389434fafdb57738e4f4a6c081134`, SHA-256 `06ec2f56c356e72e6fe3ee25c03717b1900ab6c62d8abcadfe4981c2a38909c7`. The parent had stated $a u_0\to0$ in the preceding pair sentence only. The revised head explicitly requires it again when $am$ is bounded below. The standing bound $a u_0\le1$ alone would leave the first term of (2) uncontrolled for convergence. I checked the exact edit and replayed the unchanged checker at both revisions.

I authored neither reviewed file. My contribution to this revision was the scope query. I authored the upstream geometric transport argument used for trace completion and the rectangle range, contributed the loss observation credited in local spectral law §3, and previously reviewed the rectangle, moment, momentum trace, translated spectrum, exterior mark and fine susceptibility estimates. I checked the new application independently. This is an internal AI review with no milestone or score decision.

## Immutable inputs

The sole parent adds the proof and checker to input main. The reviewed commit changes only the fixed-order sentence. The first two rows below are the final files. All project paths are relative to `n1/research/overlap_adjoint_20261205`. The remaining project files agree with both the parent and input main. SHA-256 uses raw Git payloads without headers. The last two rows give [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) files. I checked the local `work/oe_Overlap.lean` and `work/we_Gap.lean` copies against the manifest and computed their hashes. I used the full-operator audit for the adjoint temporal seam. I read the open issue and checked the milestone scope and obstruction register. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `1a0a748d3c970f62291a0e917bde8c9b18f16e15` | `28b6db2dab37b0cbbf67f2d996cd220fce09b9a9` | `f565dccfd601863b80058869ed30886e7bba3454650e2aed71db436dfd4ca3af` | `a6e1b77acebb4f7f88d1b8f1afb865f853b8c70e63cf3e94ac497faab3176956` |
| Sole parent | `64c3cad199a10bf3d386657e76a2775aca0ed514` | `c84b362b2a27db3a495b151d4eff0d132c8ca8a1` | `05115e2da799e6a06e5b58ff0ae3693b530bc710cb5370e28a1cf086af0d1654` | `42961b8ec735137339ce71393cada509050acbe47f8d703be6f9d2d25014b687` |
| Reviewed | `c4776647e8da55235ce35973cbdf9221b48f0247` | `af15b56911f585d739afe72abf55067aefb9d9fd` | `21c9d761a4e4c427be2104f7220c69f73bdd6bf29bb07f32e70aad161d5b2b46` | `9f7ce9d5013a524b340d074c06207a0585b0cc1d4d66af029fdc44d7e5a9a97a` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_blocked_propagator_dec14.md` | `40d77329acb863991456d35dea7ec7704b1ca9d6` | `e4ebb729e4d1a02012af485e695cb21f8fa3df18a1c9706ec6af28500dd091a9` |
| `check_overlap_blocked_propagator_dec14.py` | `20830e51a927f8f54bb237897cd5717268739bac` | `bd2c22eeb50ed54a084f96d5f662946377a0c8e37a110d4be1d221064b5cad57` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_uniform_cell_readings_dec13.md` | `96cfd4db42cc7933a6e5db7eee43c6b665ab41cf` | `25357e6eff11ed63d05add185f501aa7dfc061e8aec2dfd53933df5937844f63` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_terminal_aliases_dec13.md` | `02b0d415729e337beb8797db8ba1a182a139bbda` | `e8b259cd964fc3f7fd6db6b1fcdbc17885c64b4809171b6ee7919f067a0fa76d` |
| `overlap_translated_spectrum_dec14.md` | `0ec961909caaebe438388e53ada4805f15831c3c` | `7773e12f218c0d5f6dc20b76fa00f060bcef422dd5fd8d349acf19b49bce65e1` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_fine_susceptibility_dec14.md` | `1c02ecf7185b8a5dafeed5474473c7b7d565c215` | `43e9e1f3d7e75869bad4b186a632f4ca3d65ad7f1306912e431a46466f71e762` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_repeated_continuum_dec13.md` | `55f545fb44eae53dff68655b03c04dc28a06e692` | `c85d4954ef88b122d1ece35f1b953d4d94b639fdc279cb248c7e6a5a23c10f9a` |
| `overlap_kinetic_comparison_dec13.md` | `417f44a575b99d9b7207110224651a93f045e8c1` | `e0c8d683807f560a01720d4a82683f4acf05f6dd9a1af928c947034c8ab87691` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | `cda0a113fefa2af668108ba4b8bef181db24f0164b7d3d79c4b8e750eb23d45e` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## Conditional law, charge and translation

Use the thermal adjoint half overlap $D$ with the positive Berezin exponent, original smooth gauge collar, periodic links and spatial spin and antiperiodic time. Here $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ stays in a fixed positive compact interval, $u_0=\sqrt{\log\beta/\beta}$, and the ternary width $a\le N/32$ satisfies $au_0\le1$.

At fixed links and $0<m\le1$, the exact blocking kernel has integral one. The remaining gauge density is $\operatorname{Pf}(C D_m)/Z_m$ against the collar, where $C$ is charge, $D_m=m+(1-m)D$ and $Z_m$ integrates the Pfaffian. For a skew pair with positive exponential $1+\lambda_1\lambda_2 s$ the ordered expectation is $1/s$. Thus the physical covariance is $-(C D_m)^{-1}=-D_m^{-1} C^{-1}$. Exact blocking gives mean $a^{-1/2}Q_a\lambda$ and contact $-c_a C^{-1}$ with $c_1=0$ and $c_{3a}=(1+c_a)/3$. Since $Q_a$ commutes with spin,

$$
c_a=(1-a^{-1})/2,\qquad
\langle\chi_a\chi_a^T\rangle_{U}
=-[c_a1+a^{-1}Q_aD_m^{-1}Q_a^T]C^{-1}.
$$

This is (1) with ordinary transpose in the ordered list. Conditional Wick expansion gives its Pfaffian with inherited signs, including vanishing repeated identical slots. An extra bounded gauge test acts on the difference by the triangle inequality.

With spin chirality $\mathrm{chir}$, $A=\mathrm{chir}\,D_m$ is Hermitian and $A^2=m^2+(1-m^2)|D|^2$. At mass zero the cut uses a spectral function of $|D|^2=(D+D^\dagger)/2$. Both $D$ and $D^\dagger=\mathrm{chir}\,D\,\mathrm{chir}$ satisfy the charge transpose identity $D^T C=CD$, and $|D|^2$ commutes with $D$ and chirality. Therefore the high inverse obeys the same transpose identity, even with kernel, and its product on the right by $C^{-1}$ is skew. For the Hermitian inverse $H$ of §3 the ordered matrix is restored by right multiplication by $\mathrm{chir}\,C^{-1}$ and the minus sign. The daggers in the completion act on the comparison columns. The actual transported columns are real.

A fine translation restores the temporal cut by a signed permutation. The lift of each translated cell gives the relative wrap sign along its prescribed hierarchical path. The root sign pulls back on both the physical and free column. At a contact the two signs coincide and their product is one. The full gauge density is invariant, so the expected fixed-list absolute error equals the expectation of its translation mean. Only then is the event split used. This avoids any invariance assumption on a law conditioned on one chosen grid.

## Columns and the new projection bound

I checked `Gap.lean` lines 21–51 and `Overlap.lean` lines 14–63. The signed shifts commute with spin. For free momentum $p$, the Wilson scalar $-1+\sum_{i\ \mathrm{axes}}(1-\cos p_i)$ and the Clifford term $i\gamma\cdot\sin p$ yield the stated half overlap. Its only zero is at zero momentum, with linear Clifford term there. The thermal grid excludes this point. On a shell $|p|$ of order $s$, $|A_{\rm f}|\ge|D_{\rm f}|\ge cs$ and differentiation of the inverse yields the bound $C_l s^{-1-l}$ through order four. The free copies do not change operator norms.

In the discrete sum a smooth dyadic piece has at most $CVs^4$ points, also after allowing four shifts by a grid step since $s\ge c/N$. Four differences cost $Cs^{-1}(Ns)^{-4}$. In a direction of largest centered separation the phase divisor is at least $c(d/N)^4$ for graph distance $d>0$. A full momentum period changes the integer displacement phase by one as a multiplier, preserving the half-grid time shift. Summing $Cs^3\min(1,(sd)^{-4})$ over shells gives $C(1+d)^{-3}$, using just $Cs^3$ at $d=0$.

At translated root $y_i$ let $J_i,j_i$ be the physical and free columns, $F$ the color coisometry, $G_i=F(y_i)^\dagger$, $U_i=A_{\rm f}^{-1}j_i$ and $W_i=F U_iG_i$. The cell weight is $a^{-2}$. Within distance $O(a)$ the kernel sum before this weight is at most $Ca$ by four-dimensional shell counting. Farther away use $a^4$ terms at comparable distances. This gives (5),

$$
\|U_i(z)\|\le C f_i(z),\qquad f_i(z)=\frac{a^2}{(a+d(z,y_i))^3},\qquad
\sum_{z\ \mathrm{sites}} f_i(z)^2\le Ca^2 .
$$

The last sum controls $\|U_i\|^2$ and $\|W_i\|_{\rm HS}^2$ because $G_i$ has twelve input columns. For $R=AF-FA_{\rm f}$, (4) is $e_i=X-RU_iG_i$ with $X=J_i-Fj_iG_i$. For each offset the lift removes the common spin sign. Telescoping at most $4a$ color hops at fixed translates gives fourth mean norm at most $Ca u_0$ before the weight. The triangle inequality for squared norms bounds $\|X\|_{L^4}^2$ by $C a^4 a^{-4}(au_0)^2$. In the second term, the residual kernel costs $Ce^{-c d(z,y)}\sqrt{M(z)}$ with site mean of $M^2$ bounded by $Cu_0^4$. The exponential convolution preserves $f_i$ by the triangle inequality for distances. Summing at fixed displacements from $y_i$ gives $\|RU_iG_i\|_{L^4}^2\le C u_0^2\sum_{z\ \mathrm{sites}} f_i(z)^2$. This proves (6).

Fix a rank $k$ projection $P$ while translating the list. Each of the $a^4$ classes modulo $a$ partitions the torus into disjoint cells. Thus within a class the sum of $J_iJ_i^\dagger$ is bounded by one, and likewise for $j_i j_i^\dagger$ on the free copies. Dropping $G_iG_i^\dagger\le1$ in each positive trace gives

$$
\begin{aligned}
\|PJ_i\|_{L^2}^2&\le a^4k/V,\\
\|PW_i\|_{L^2}^2&\le(a^4/V)\|PF A_{\rm f}^{-1}\|_{\rm HS}^2\le C a^4\sqrt{k/V},\\
\|PRU_iG_i\|_{L^2}^2&\le(a^4/V)\|PR A_{\rm f}^{-1}\|_{\rm HS}^2\le C a^4u_0^2\sqrt{k/V}.
\end{aligned}
$$

The last two inequalities use all rank inverse (1), including arbitrary field-dependent $P$. Write $X_x$ for $X$ at translation $x$. Within a class the matrices $X_xX_x^\dagger$ have orthogonal supports. Hilbert–Schmidt Cauchy–Schwarz against $P$, then scalar Cauchy–Schwarz over classes $\mathcal C$, gives

$$
\begin{aligned}
\|PX\|_{L^2}^2
&\le\frac{\sqrt k}{V}
\sum_{\mathcal C\ \mathrm{classes}}
\left(\sum_{x\in\mathcal C\ \mathrm{translations}}
                        \|X_x\|_{\rm HS}^4\right)^{1/2}\\
&\le a^2\sqrt{k/V}\|X\|_{L^4}^2
\le C a^4u_0^2\sqrt{k/V}.
\end{aligned}
$$

This proves (7) without imposing any spatial support condition on $P$.

## Completing both ends

For positive mass set $H=A^{-1}$, $P=0$, $v=m$. At zero take $P=\Pi_\tau$ through $0<\tau\le1/a$, $H$ the inverse off that projection and zero on it, $v=\tau$. Then $AH=HA=1-P$ and

$$
e_i^\dagger H e_j
=J_i^\dagger H J_j-J_i^\dagger(1-P)W_j-W_i^\dagger(1-P)J_j
 +W_i^\dagger(1-P)AW_j .
$$

This checks all three projection signs in (8). Since $|A|\ge|D|$, all rank inverse §4 bounds the rank of $\Pi_s$ by $CV(s+u_0)^4$. Equation (7) implies

$$
\|\Pi_s J_i\|_{L^2}\le Ca^2(s+u_0)^2,\quad
\|\Pi_s W_i\|_{L^2}\le Ca^2(s+u_0),\quad
\|\Pi_s e_i\|_{L^2}\le Ca^2u_0(s+u_0).
$$

At $s=\tau$ the projection corrections divided by $a$ therefore cost at most $Ca^3[(\tau+u_0)^3+\tau(\tau+u_0)^2]$ in first mean. They are bounded pointwise by $C(1+a\tau)$.

For $a^{-1}e_i^\dagger H e_j$ the region above $1/a$ costs $C(au_0)^2$ by (6). Through $u_0$ the cost is $Ca^3u_0^4/v$ by (7). Each intermediate band $s<|A|\le2s$ costs $Ca^3u_0^2 s$ and their dyadic sum at most $C a^2u_0^2$. This proves (9). The second mean norm is at most $C(au_0)^2/(av)$ directly by Hölder and (6).

## The first color trace

Let $d_{ij}=d(y_i,y_j)$, $b_{ij}=(a/(a+d_{ij}))^3$ and $L\ge a+d_{ij}$. Transport both root frames from a common vertex on paths of length at most $C_*'L$. This multiplies the columns on the right by real rotations. The three terms in $T_{ij}$ with no $R$ have total absolute spatial weights bounded by $C b_{ij}$ by (5), summing on one cell at a time and including $a^{-1}$. In free color their spin coefficients combine as $1+1-1$ times $a^{-1}j_i^\dagger U_j$ on one copy since $A_{\rm f}$ is Hermitian.

For real isometries $B_1,B_2$ from the common vertex into the copies,

$$
\operatorname{tr}(B_1^\dagger B_2-1)=-\tfrac12\|B_1-B_2\|_{\rm HS}^2 .
$$

The frame differences cost $CLu_0$ in fourth mean by the path estimate. For the third term at $z$ the correction $G_i^\dagger(1-F(z)^\dagger F(z))G_j$ contains two differences, because the intervening projection kills $F(z)^\dagger O_j(z)$ and is idempotent. Here $O_j(z)$ transports the vertex through root $j$ to $z$. This yields the linear second mean and quadratic trace estimates in (10) for these three terms.

For (11) in the union of the two radius-$2(a+d_{ij})$ balls, one denominator before cubing is at least $(a+d_{ij})/2$. The sum of the other inverse cube is bounded by $C(a+d_{ij})$. Outside, a dyadic shell of radius $r$ costs $C a^4 r^{l-2}$ for either weight $l=0,1$. This proves both estimates, also after convolution with fixed exponential kernels. The residual term $Y_{ij}$ in §4 then obeys

$$
\|Y_{ij}\|_{L^4}\le C a^{-1}u_0\sum_{z\ \mathrm{sites}} f_i(z)f_j(z)
\le C u_0\,a^3/(a+d_{ij})^2\le Cau_0.
$$

To check the improved trace, take $Q=(\mathrm{chir}\,H_0)F-F(\mathrm{chir}\,H_{0,\rm f})$ for the Hermitian Wilson comparison. The resolvents $Z,Z_{\rm f}$ use the same complex parameter on the positive contour of momentum trace §2. The collar gap gives exponential decay there, uniformly on copies. Direct multiplication gives

$$
F^\dagger(ZF-FZ_{\rm f})
=Z_{\rm f}F^\dagger QZ_{\rm f}
 +Z_{\rm f}Q^\dagger ZQZ_{\rm f}.
$$

The hopping errors sit in $Q$. The two-hop term costs $C u_0^2a^3/(a+d_{ij})^2$ by Cauchy–Schwarz and (11). The first term has free color-scalar factors on both sides. At a hop from $z'$ to $z$, write $B=O(z,z')F(z')-F(z)$ as in §4. Cyclicity between the rectangular spaces gives

$$
\operatorname{tr}[G_i^\dagger F(z)^\dagger B G_j]
=-\tfrac12\|B\|_{\rm HS}^2
+\operatorname{tr}[B(G_jG_i^\dagger-1)F(z)^\dagger].
$$

The last factor after $B$ has second mean norm at most $C[L+d(z,y_i)]u_0$. Indeed $G_j-G_i$ costs $CLu_0$ and $1-G_iG_i^\dagger$ kills the range of $F(y_i)^\dagger$. Telescope to $z$ along a fixed shortest relative path before summing the displacements. With (11), the first mean trace cost is bounded by

$$
C u_0^2a^3\left[\frac{L}{(a+d_{ij})^2}+\frac{1}{a+d_{ij}}\right]
\le C(Lu_0)^2 b_{ij}.
$$

The removed norm above the clipping threshold one is at most $\|Y_{ij}\|^2$ pointwise. Its first and second mean norms are thus bounded by $\|Y_{ij}\|_{L^2}^2$ and $\|Y_{ij}\|_{L^4}^2$. This checks (10)–(12). The clipping is equivariant under the left and right root rotations.

## All fixed orders and exceptional fields

Restore the contact and spin factors. The projection contribution in (8) has every positive integer moment bounded by $C_h[(a\tau)^3+(a u_0)^3]$ in the cut case. The remaining change from the actual pair to the clipped comparison has second moment at most $C(au_0)^4[1+(av)^{-2}]$ and pointwise norm at most $C[1+(av)^{-1}]$. The latter follows by subtracting bounded projection terms and the bounded comparison from the original pair. For $h\ge2$ use

$$
[1+(av)^{-2}][1+(av)^{-1}]^{h-2}
\le 2^{h-1}[1+(av)^{-h}].
$$

For $1\le k\le h$ a product of $k$ changes is bounded by the average of their $k$th powers, and $t^k\le t+t^h$ for $t\ge0$. Using (9) for the first moment, $au_0\le1$, and $(av)^{-1}\le1+(av)^{-h}$ gives the claimed cost. No moment of an uncut massless inverse of order $h$ is used.

For a bounded pairing component put $L=a+\max d_{ij}$, or $L=a$ for gauge edges only. The fixed tensor and edge list bounds path lengths in a spanning tree by $C_hL$ even for widely separated vertices. Each gauge edge becomes a closed rotation $O$ in the common frame. The coisometry gives $\|O-1\|_{\rm HS}=\|(O-1)F\|_{\rm HS}$, so telescoping gives second mean at most $C_hLu_0$. Its trace difference is $-\|O-1\|_{\rm HS}^2/2$.

With a single change and all other colors scalar, the residual linear functional on a color matrix is invariant under common rotations. Coordinate half turns kill the off-diagonal entries and a cyclic rotation equates the diagonal ones. Thus the trace estimate applies at each fixed spin component, including contractions by alternating tensors. With at least two changes use Cauchy–Schwarz on two of them, selecting a longest pair whenever it changed. Otherwise its free factor is already present. The bounded contact is supported on a coincident pair. In all cases the cost per component is at most

$$
C_h(Lu_0)^2(a/L)^3\le C_h(au_0)^2.
$$

For a gauge-only component the ratio is one. Telescope components, then sum over the fixed signed Pfaffian pairings. On the exceptional set the cost $C_h[1+(av)^{-h}]$ is multiplied by at most $e^{-V\beta^{-1-1/440}}\le u_0^4$ eventually. This proves (2)–(3) uniformly for the stated placements, also for very small $v>0$. Balancing $a\tau=(au_0)^{4/(h+3)}$ is admissible and gives the displayed power $12/(h+3)$.

## Full zero-mass pair

On the untwisted collar the index is divisible by four and both chiral nullities are even. A singular $D$ therefore requires at least four fine insertions. Neither two blocked slots nor their pure contact can saturate it. Hence the normalized undivided pair equals its vacuum expectation on invertible fields. This argument does not extend to four or more slots.

Take $\tau=u_0$ in (3) with $h=1$. The cost there is at most $C(au_0)^2$. Split the omitted absolute inverse equally between the two columns. The translation class estimate of (7) applied to the positive weight $\Pi_{u_0}|D|^{-1}$ gives the first mean at most $C a^3\operatorname{Tr}(\Pi_{u_0}|D|^{-1})/V$. For singular values squared $v_i$ once per quartet, the first two mass coefficients $p_0,p_2$ satisfy on invertible fields

$$
\operatorname{Tr}(\Pi_{u_0}|D|^{-2})
=4\sum_{\substack{i\ \mathrm{quartets}\\v_i\le u_0^2}}v_i^{-1}
\le8\sum_{i\ \mathrm{quartets}}\frac{1-v_i}{v_i}
=8p_2/p_0
$$

since $u_0^2\le1/2$ eventually. With $R_1=P_2/(VZ_0)$ the vacuum expectation of this trace is at most $8VR_1$ by including the nonnegative singular contribution to the integrated coefficient $P_2$. The expected rank is at most $CVu_0^4$ by the count and the trivial exceptional rank $12V$. Cauchy–Schwarz on eigenvalues and fields now gives

$$
\mathbb E_0|B-B_{\rm f}|
\le C\left[(au_0)^2+\frac{a^3}{V}\sqrt{V u_0^4\,V R_1}\right],
$$

which is (13). The remaining low estimate requires control of $R_1$ or of the weighted low trace itself. The shrinking width result leaves the physical terminal width, higher saturated words, and convergence of the interacting hierarchy at fixed physical resolution open.

## Reproduction

Run from the project repository with Python 3.13.2. Both checker replays gave the counts below. Strict KaTeX 0.16.21 parsed 25 displayed formulas at both revisions, 234 inline formulas at the parent and 235 at the reviewed head.

```sh
rev=c4776647e8da55235ce35973cbdf9221b48f0247
sub=n1/research/overlap_adjoint_20261205
base=1a0a748d3c970f62291a0e917bde8c9b18f16e15
git show -s --format='%H %T %P' "$rev" "$rev^" "$base"
git diff-tree --no-commit-id --name-status -r "$rev^" | tr '\t' ' '
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
git rev-parse "$rev^:$sub/overlap_blocked_propagator_dec14.md"
git show "$rev^:$sub/overlap_blocked_propagator_dec14.md" | shasum -a 256
for f in overlap_blocked_propagator_dec14.md check_overlap_blocked_propagator_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_blocked_propagator_dec14.py" | python3 -I -B -
```

```text
c4776647e8da55235ce35973cbdf9221b48f0247 af15b56911f585d739afe72abf55067aefb9d9fd 64c3cad199a10bf3d386657e76a2775aca0ed514
64c3cad199a10bf3d386657e76a2775aca0ed514 c84b362b2a27db3a495b151d4eff0d132c8ca8a1 1a0a748d3c970f62291a0e917bde8c9b18f16e15
1a0a748d3c970f62291a0e917bde8c9b18f16e15 28b6db2dab37b0cbbf67f2d996cd220fce09b9a9 f0a0b119e40a09a186974ba501f9e57ac80a4a61 1526884c0879d3f1ccd5bd0ebc51a84247ba95c5
A n1/research/overlap_adjoint_20261205/check_overlap_blocked_propagator_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_blocked_propagator_dec14.md
M n1/research/overlap_adjoint_20261205/overlap_blocked_propagator_dec14.md
13d3ea72f40389434fafdb57738e4f4a6c081134
06ec2f56c356e72e6fe3ee25c03717b1900ab6c62d8abcadfe4981c2a38909c7  -
40d77329acb863991456d35dea7ec7704b1ca9d6
e4ebb729e4d1a02012af485e695cb21f8fa3df18a1c9706ec6af28500dd091a9  -
20830e51a927f8f54bb237897cd5717268739bac
bd2c22eeb50ed54a084f96d5f662946377a0c8e37a110d4be1d221064b5cad57  -
{'both ends': 155, 'cut identity': 155, 'zero retained': 155, 'skew covariance': 54, 'contact Pfaffian': 54, 'frame trace': 49, 'rectangular trace': 2401, 'missing frame': 2401, 'linear color': 189, 'partition': 208, 'class projection': 481, 'longest edge': 3772, 'variance trace': 3772, 'dyadic': 3772, 'propagated contact': 3772, 'threshold': 209, 'higher moment': 190}
21789 exact checks passed
```

## Independent exact diagnostic

Run with `python3 -I -B -`, NumPy 2.2.6 and SymPy 1.14.0. The first calculation takes direct complementary Pfaffian minors and expands each ordered insertion between the physical variables and independent contact noise. The spin blocks use the source charge and chirality, a complex half-overlap circle spectrum and exact zeros. A second calculation uses two three-color sites, a rectangular comparison map, and cuts mixing the sites. The grid test sums the entire four-dimensional $6^4$ thermal lattice over all $3^4$ translation classes. It suppresses identical spin copies and clears the common cell and color denominators. The block entries in `X` are at most 50 in modulus, and the squared column masses and sums fit signed 64-bit integers. Final rank comparisons use Python integers.

Further checks cover a complex resolvent parameter, rectangular traces, two trivalent invariant tensors, the shell powers, interpolation and a vacuum mixture with singular sectors. The finite matrices test algebraic implications. They make no claim to realize a sampled gauge field on the original collar.

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
from math import isqrt,prod
import numpy as np
from sympy import I,Matrix,Rational as F,diag,eye,zeros,expand,kronecker_product as kron

tests = Counter()
def check(key,ok):
    if not ok:
        raise AssertionError(key)
    tests[key] += 1

def tidy(A):
    return A.applyfunc(expand)

def sign(seq):
    return (-1)**sum(x>y for x,y in combinations(seq,2))

def minors(B):
    @lru_cache(None)
    def pf(seq):
        if not seq:
            return 1
        return expand(sum((-1)**(j+1)*B[seq[0],seq[j]]*pf(seq[1:j]+seq[j+1:])
                          for j in range(1,len(seq)) if B[seq[0],seq[j]]))
    def ordered(seq):
        if len(seq)!=len(set(seq)):
            return 0
        rest = tuple(i for i in range(B.rows) if i not in seq)
        return sign(seq+rest)*pf(rest)
    return pf,ordered

J = Matrix([[0,1],[-1,0]])
C = diag(-J,J)
gamma = diag(1,1,-1,-1)
spin = kron(Matrix([[0,1],[1,0]]),diag(1,-1))
def block(t,m=0):
    return ((m+(1-m)*F(t,10))*eye(4)+
            (1-m)*I*F(isqrt(t*(10-t)),10)*spin)

def sources():
    # Two spin quartets and independent width-three contact noise.
    charge = diag(C,C)
    _,noise = minors(3*charge)
    words = [(i,j) for i,j in product(range(8),repeat=2)]
    words += [(2,3,0,1),(0,2,1,3),(4,2,6,0),(2,4,5,2),
              (3,1,2,0,5,4),(2,3,0,1,7,5,6,4)]
    for t,m in product((0,1,5,9),(F(0),F(2,7),F(1))):
        B = charge*diag(block(t,m),block(8,m))
        _,raw = minors(B)
        check('skew',B.T==-B)
        vacuum = raw(())
        check('orientation',vacuum==(t+m*m*(10-t))*(8+2*m*m)/100)
        if vacuum:
            cov = tidy(-(B.inv()+charge.inv())/3)
            pf,_ = minors(cov)
        for w in words:
            value = 0
            for k in range(0,len(w)+1,2):
                for S in combinations(range(len(w)),k):
                    T = tuple(i for i in range(len(w)) if i not in S)
                    value += (sign(S+T)*raw(tuple(w[i] for i in S))*
                              noise(tuple(w[i] for i in T))*F(1,3**(k//2))/noise(()))
            if vacuum:
                check('ordered contact',expand(value-vacuum*pf(w))==0)
            elif len(w)==2:
                check('null pair',value==0)
            elif w==(2,3,0,1):
                check('saturation',value!=0)
sources()

rot = Matrix([[3,-4,0],[4,3,0],[0,0,5]])/5
cyc = Matrix([[0,1,0],[0,0,1],[1,0,0]])
F0 = Matrix.hstack(3*rot,4*cyc)/5
F1 = Matrix.hstack(4*cyc.T,3*rot.T)/5
def ends():
    # Distinct root columns, a rectangular comparison and noncommuting cuts.
    Q = Matrix.vstack(Matrix.hstack(3*rot,4*cyc),Matrix.hstack(-4*rot,3*cyc))/5
    Q = kron(Q,eye(4))
    G = kron(eye(6),gamma)
    charge = kron(eye(6),C)
    frame = kron(diag(F0,F1),eye(4))
    check('rectangular',frame*frame.T==eye(24) and Q*Q.T==eye(24))
    values = (0,1,2,5,8,10)
    D = Q*diag(*(block(t) for t in values))*Q.T
    check('circle',tidy(D.H*D-(D+D.H)/2).is_zero_matrix)
    check('charge',tidy(D.T*charge-charge*D).is_zero_matrix and D.H==G*D*G)
    for m,cut in ((F(1,7),-1),(F(1),-1),(F(0),0),(F(0),2),(F(0),8)):
        masses = [m*m+(1-m*m)*F(t,10) for t in values]
        A = G*(m*eye(24)+(1-m)*D)
        P = Q*diag(*(eye(4)*int(t<=cut) for t in values))*Q.T
        H = tidy(A*Q*diag(*(eye(4)*(0 if t<=cut else 1/d)
                            for t,d in zip(values,masses)))*Q.T)
        check('cut',tidy(H*A)==eye(24)-P and tidy(A*H)==eye(24)-P)
        inv = tidy(H*G*charge.inv())
        check('spin transpose',inv.T==-inv)
        if cut>=0:
            check('cross site cut',P[:12,12:]!=zeros(12))
        Af = kron(eye(12),gamma*block(5,m))
        free = tidy(Af/(m*m+(1-m*m)/2))
        R = A*frame-frame*Af
        pairs = []
        for i,g in enumerate((F0,F1)):
            shift = (-1)**i
            cols = shift*eye(24)[:,12*i:12*(i+1)]
            small = shift*eye(48)[:,24*i:24*(i+1)]
            U = free*small
            G0 = kron(g.T,eye(4))
            W = tidy(frame*U*G0)
            e = tidy(cols-A*W)
            check('residual',tidy(cols-frame*small*G0-R*U*G0-e).is_zero_matrix)
            pairs.append((cols,W,e))
        for (a,w,e),(b,z,f) in product(pairs,repeat=2):
            T = a.H*z+w.H*b-w.H*A*z
            removed = a.H*P*z+w.H*P*b-w.H*P*A*z
            check('two ends',tidy(a.H*H*b-T-e.H*H*f+removed).is_zero_matrix)
ends()

def grid():
    # Four-dimensional translation classes, full 81-point cells.
    n,a = 6,3
    V = n**4
    origins = np.indices((n,)*4).reshape(4,-1).T
    offsets = np.indices((a,)*4).reshape(4,-1).T
    E = np.eye(3,dtype=np.int64)
    L = np.array([[0,-1,0],[1,0,0],[0,0,1]],dtype=np.int64)
    M = np.array([[1,0,0],[0,0,-1],[0,1,0]],dtype=np.int64)
    O = np.array([[L,M,M@L,L@M],[M.T,L.T,E,M]])
    frame = np.array([np.hstack((3*L,4*M)),np.hstack((4*M.T,3*L.T))])
    def adj(X):
        return X.swapaxes(-1,-2)
    # Orthogonal nonlocal columns with squared norm 3V.
    vec = np.array([[1,1,1],[1,-1,1],[1,1,-1],[-1,1,1]],dtype=np.int64)
    def dense(y):
        signs = np.column_stack((np.ones(len(y),dtype=np.int64),1-2*(y%2)))
        return vec[(y[:,0]+y[:,1])%4,:,None]*signs[:,None,:]
    # All color vectors have squared norm three at every site.
    rows = dense(origins).reshape(3*V,5)
    check('dense basis',np.all(rows.T@rows==3*V*np.eye(5,dtype=np.int64)))
    Jtot = Xtot = fourth = 0
    for s in offsets:
        roots = origins[np.all(origins%a==s,axis=1)]
        sites = (roots[:,None,:]+offsets).reshape(-1,4)
        start = np.repeat(roots,a**4,axis=0)
        p = start.copy()
        Y = np.tile(E,(V,1,1))
        for i,k in product(range(4),range(2)):
            use = sites[:,i]-start[:,i]>k
            parity = p[use].sum(axis=1)%2
            Y[use] = adj(O[parity,i])@Y[use]
            p[use,i] += 1
        check('coverage',np.array_equal(p,sites) and len(np.unique(sites%n,axis=0))==V)
        spin = (1-2*(sites[:,3]//n))[:,None,None]
        J = spin*Y
        X = 25*J-spin*(frame[sites.sum(axis=1)%2]@adj(frame[start.sum(axis=1)%2]))
        def project(U):
            return (adj(dense(sites%n))@U).reshape(-1,a**4,5,3).sum(axis=1)
        for k in range(1,6):
            Jk = int((project(J)[:,:k]**2).sum())
            Xk = int((project(X)[:,:k]**2).sum())
            mass = ((X*X).reshape(-1,a**4*9).sum(axis=1))**2
            check('class rank',Jk<=k*3*V*a**4)
            check('fourth class',Xk**2<=k*(3*V)**2*int(mass.sum()))
        Jtot += Jk
        Xtot += Xk
        fourth += int(mass.sum())
    check('all translations',Jtot<=5*3*V*a**8 and Xtot**2<=5*(3*V)**2*a**4*fourth)
grid()

def colors():
    X = diag(F0,F1)
    for O in (rot,cyc,rot*cyc):
        # One signed hop, complex spectral parameter and two free copies.
        H = Matrix.vstack(Matrix.hstack(eye(3),-O),Matrix.hstack(-O.T,-eye(3)))
        Hf = kron(Matrix([[1,-1],[-1,-1]]),eye(6))
        Z = ((1+I)*eye(6)-H).inv()
        Zf = ((1+I)*eye(12)-Hf).inv()
        Q = H*X-X*Hf
        check('resolvent',tidy(X.T*(Z*X-X*Zf)-Zf*X.T*Q*Zf-Zf*Q.T*Z*Q*Zf).is_zero_matrix)
        B = O*F1-F0
        for g,h in product((F0.T,F1.T*rot,F1.T*cyc),repeat=2):
            first = (g.T*F0.T*B*h).trace()
            square = (B*B.T).trace()
            residual = (B*(h*g.T-eye(6))*F0.T).trace()
            check('trace split',first==-square/2+residual)
            check('projection',((eye(6)-g*g.T)*g).is_zero_matrix)
            check('trace cost',residual**2<=square*(((h*g.T-eye(6))*F0.T).norm()**2))
colors()

# Two invariant trivalent tensors, three pair or path entries.
perms = list(permutations(range(3)))
def graph(mats):
    return sum(sign(p)*sign(q)*prod(m[p[j],q[j]] for j,m in enumerate(mats))
               for p,q in product(perms,repeat=2))
for u in (F(1,2),F(1,9),F(1,50)):
    c,s = (1-u*u)/(1+u*u),2*u/(1+u*u)
    T = Matrix([[c,-s,0],[s,c,0],[0,0,1]])
    mats = [T,cyc*T*cyc.T,rot*T.T*rot.T]
    test_graph = graph(mats)
    check('invariance',graph([rot.T*M*cyc for M in mats])==test_graph)
    cost = 0
    for pattern in product((0,1),repeat=3):
        term = [M-eye(3) if k else eye(3) for k,M in zip(pattern,mats)]
        val = graph(term)
        if sum(pattern)==1:
            check('linear scalar',val==2*term[pattern.index(1)].trace())
        if any(pattern):
            cost += abs(val)
    check('quadratic',abs(test_graph-6)<=cost<=200*u*u)

for n in (6,12,18):
    z = np.indices((n,)*4).reshape(4,-1).T
    for k in (0,1,n//3,n//2):
        t = (z-np.array([k,k,0,k]))%n
        dist = np.minimum(z,n-z).sum(axis=1)
        other = np.minimum(t,n-t).sum(axis=1)
        shells = Counter(zip(dist.tolist(),other.tolist()))
        for a,l in product((1,3),(0,1)):
            value = sum(F(count*(a+i+j)**l,(a+i)**3*(a+j)**3)
                        for (i,j),count in shells.items())
            check('shell',value*(a+3*k)**(2-l)<=200)

for h in range(1,13):
    for r in (2,3,9):
        eps,cut = F(1,r**(h+3)),F(1,r**4)
        check('balance',eps**4/cut**h==cut**3)
        for v in (eps,cut,F(1),F(3)):
            if h>=2:
                check('interpolation',(1+1/v**2)*(1+1/v)**(h-2)<=2**h*(1+1/v**h))
            for length in (1,3,5,25,256):
                check('component',length**2*F(1,length)**3<=1)

# Vacuum average with two saturated sectors. Values are singular values.
weights = (2,3,7,11)
fields = ((1,2,4,6,8,9),(3,1,1,2,8,10),(0,1,2,5,6,8),(0,0,1,3,6,9))
for cut in range(1,8):
    rank = first = second = susceptibility = 0
    for p,field in zip(weights,fields):
        vals = [F(t*t,100) for t in field]
        vacuum = prod(vals)
        p2 = sum((1-v)*prod(vals[:i]+vals[i+1:]) for i,v in enumerate(vals))
        susceptibility += p*p2
        if vacuum:
            inv = [F(10,t) for t in field if t<=cut]
            rank += 4*p*vacuum*len(inv)
            first += 4*p*vacuum*sum(inv)
            second += 4*p*vacuum*sum(x*x for x in inv)
        else:
            check('forced susceptibility',(p2>0)==(field.count(0)==1))
    check('low moment',first**2<=rank*second<=8*rank*susceptibility)
print(dict(tests))
print(sum(tests.values()),'independent exact checks passed')
```

```text
{'skew': 12, 'orientation': 12, 'null pair': 64, 'saturation': 1, 'ordered contact': 770, 'rectangular': 1, 'circle': 1, 'charge': 1, 'cut': 5, 'spin transpose': 5, 'residual': 10, 'two ends': 20, 'cross site cut': 3, 'dense basis': 1, 'coverage': 81, 'class rank': 405, 'fourth class': 405, 'all translations': 1, 'resolvent': 3, 'trace split': 27, 'projection': 27, 'trace cost': 27, 'invariance': 3, 'linear scalar': 9, 'quadratic': 3, 'shell': 48, 'balance': 36, 'component': 720, 'interpolation': 132, 'forced susceptibility': 14, 'low moment': 7}
2854 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
