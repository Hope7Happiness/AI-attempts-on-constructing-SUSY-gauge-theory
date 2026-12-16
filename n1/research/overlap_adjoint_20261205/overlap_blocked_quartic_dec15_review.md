# Independent review of four transported massless overlap sources

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01–D02. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1) and (2) at `4a2987836b6f1ec9fc6ef8602c7585647a37fd05`.** No blocking defect remains. Equation (1) covers all placements in §1. Equation (2) requires two separately invariant bilinears, two slots per root, fixed shapes and the full relative displacement average. Uniform susceptibility bounds, convergence at fixed physical width and higher-degree saturation remain open.

I authored neither file. I asked the author to distinguish the two absorptions following (7). The reviewed diff resolves that point. I used the rational pair settings and checked the translated estimates directly. The rational pair manuscript has a separate review. My earlier work includes reviews of exterior marks, massless exterior, threshold erasure, fine susceptibility, translated spectrum, blocked propagators, local currents, the complex remainder and the issue proposals on rational mass removal. I also contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This review concerns only the quartic proof and checker. It makes no grade decision.

## Immutable sources

Each commit after input main has the preceding row as sole parent. The quartic parent adds the manuscript and checker. The reviewed commit changes only the paragraph following (7). The checker is identical in both. The rational pair file agrees with its own commit. All other listed project inputs agree with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the Git object identifiers, all manuscript pins and the two local November files against the manifest. I checked [WilsonFrame lines 21–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L51) and [overlap lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) with the temporal seam qualification of the full-operator audit. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9f374cc12c16ec9a550708be44304d79e2bf9203` | `ce619b8f7ca6bc1cfa58a5029e74705cab2d299a` | `96c0d7827cb50b02413eb2b252c2042025af8f84c579651f5dd02a9859c2c2b0` | `9899e7de3a052dd99d1f14620de4d6850b5d835f92e56d2d04cf31e864b3e7f3` |
| Complex remainder | `45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c` | `c38ed80e746be30070783f51f14c9acb065cd8df` | `6ba5c45d5475fffe0101f89de369665dcbda5e93f00a365809e9781382ff8807` | `a8e6ce5a17e03d147f07ced2025606e3c75fd38e4c096789ac35dca4f11c2b8b` |
| Rational pair | `8a33b66cd85f1b401ff473c30c21f6531a1408ac` | `0f51052952f70a396b8b394522561789ef88faea` | `67113a7b4c1b41a9e517498e45796087546763f978b0af8985841072430835c5` | `af666cc00345db47d5609c1564d53421a4e1c6186ad1b8a77cb8346391a9c923` |
| Quartic parent | `be71c4f08692874bc754169fefd5c708f9e41f2a` | `52535931245929ca9b9d0f5bdeaad1ef9fc773ff` | `a69bd415902860ead194655840eb2c367c8a528358d4fc11bda653a0adf3fe4a` | `45417c9fee7602195e7fd34a651bc6be7afa9f246ec25fdabb113b2685cf7380` |
| Reviewed | `4a2987836b6f1ec9fc6ef8602c7585647a37fd05` | `30f2d5da2e19d0a4e266d0143e4f4930de754e54` | `973be2353eacc10704c9414e902a6f14c9612651c8bbc51da9047cb0a8322a76` | `a925cba6d6bd9a75f8bb23623dc068e8d376a0f42fe04eb249bb282b855dcaba` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_blocked_quartic_dec15.md` (parent) | `465ef0e29da8938f61fb63349dbd2b30290e9572` | `d82f801e98c69b5e2ff73e1dbc8db6ad6a6f2ff5f693293a234fcc547559972e` |
| `overlap_blocked_quartic_dec15.md` | `e37c85991d033f22676b6be010f3e246d3bc99ea` | `5be521f9c720ae3eb680759f13def9080df5b4080178ca3ec5bf92044d14bfd3` |
| `check_overlap_blocked_quartic_dec15.py` | `d15bf094003322908c6ef9403fb2dd854dbf602c` | `b7bf1d5ccce2d3a9c4d34e88c0884240615f4d71425085fdefc565847bd4dab2` |
| `overlap_rational_pair_dec15.md` | `9c47f59c74bd0fbf456c1c3537d2c95c35ef9bb4` | `9b9197fe31686e21eb63f8b65c570bf058d804bca88257c2e5331daf1e085191` |
| `overlap_blocked_propagator_dec14.md` | `40d77329acb863991456d35dea7ec7704b1ca9d6` | `e4ebb729e4d1a02012af485e695cb21f8fa3df18a1c9706ec6af28500dd091a9` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_quartic_saturation_dec13.md` | `397acd0e2b7d16fecad1773d5dcbeca28651e754` | `a135d074ef509f5ce326d7c082e8d6dfd6424958e1a6a7876ba868271bfaa79d` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_fixed_degree_dec13.md` | `385d87a1586e3661f588f5f1f63d8d722995d220` | `aca1cc5a30f6826d7a3b8ee857dc0746c557a970ba5d1e7c321a4d3673fc469c` |
| `overlap_local_current_dec14.md` | `dac3c93a9b9d1ef4a77e5e63c1553806bdd3f886` | `7fc506bf46460529b1dad4e0a852ec299605b37266419c1adde32b72e9b153d5` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_translated_spectrum_dec14.md` | `0ec961909caaebe438388e53ada4805f15831c3c` | `7773e12f218c0d5f6dc20b76fa00f060bcef422dd5fd8d349acf19b49bce65e1` |
| `overlap_repeated_continuum_dec13.md` | `55f545fb44eae53dff68655b03c04dc28a06e692` | `c85d4954ef88b122d1ece35f1b953d4d94b639fdc279cb248c7e6a5a23c10f9a` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Ordered coefficient, positive vacuum and contacts

Use the manuscript's adjoint thermal half overlap $D$, charge $C$, positive exponent and smooth collar $d\mu_\beta$. Space and links are periodic, spin time antiperiodic. For $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval and ternary width $1\le a\le N/32$, the observed period is $n=N/a$. With $\tau=\beta^{-1/2}$, $u_0=\sqrt{\log\beta/\beta}$, $q=u_0^2/\tau$ and $a u_0\le1$, eventually

$$
  \tau\le u_0\le q,\qquad a\tau\le1,\qquad
  q^2=(\log\beta)^2/\beta\longrightarrow0.
$$

Exact blocking gives the real, spin-independent coisometry $Q_a$, the physical projection $a^{-1/2}Q_a$ and the noise coefficient $c_a=(1-a^{-1})/2$. One further step sends $c_a$ to $(1+c_a)/3=c_{3a}$ starting at $c_1=0$. The plus exponent gives negative inverse covariance. With $\Pi$ the spectral projection of $|D|=(D^\dagger D)^{1/2}$ through $\tau$ on invertible links,

$$
 \begin{aligned}
 \Sigma_>&=-[c_a1+a^{-1}Q_aD^{-1}(1-\Pi)Q_a^T]C^{-1},\\
 \Sigma_<&=-a^{-1}Q_aD^{-1}\Pi Q_a^T C^{-1},\qquad
 \Sigma=\Sigma_>+\Sigma_< .
 \end{aligned}
$$

Normality, $D^TC=CD$ and $|D|^2=(D+D^\dagger)/2$ imply $\Pi^TC=C\Pi$ and $[\Pi,D]=0$. Thus both pieces are skew. The low part uses the full inverse, including its identity component. Each fixed coordinate contribution to the normalized ordered coefficient, with subscripts labeling source positions, is

$$
 \Sigma_{12}\Sigma_{34}-\Sigma_{13}\Sigma_{24}+\Sigma_{14}\Sigma_{23}.
$$

This alternating expression includes coincident blocks and vanishes on a repeated coordinate. The remaining finite sums keep the prescribed rotation-invariant tensors, paths of length at most $C_* a$ and spin entries. Orthogonality bounds their contraction costs uniformly. The free comparison uses the same period, width, signs and path shapes with the complete free inverse.

Write $p_0,p_2$ for the coefficients of $1,m^2$ in $\operatorname{Pf}(C[D+m(1-D)])$ and $P_0,P_2$ for their integrals. For squared singular values $v_l$ once per quartet the mass polynomial is $\prod_{l\ {\rm quartets}}[v_l+m^2(1-v_l)]$. The one-mark probability $\pi_1$ weights $l$ by $(1-v_l)\prod_{k\ne l}v_k/P_2$ against $d\mu_\beta$. The positive vacuum expectation $\mathbb E_0$ uses $p_0\,d\mu_\beta/P_0$. The costs $S_N,S_0$ multiply the probabilities of $0<v_l\le\tau^2$ and $v_l=0$, respectively, by $P_2/(VP_0)$.

For **every** gauge event $E$, erasing just the marked positive factor gives

$$
 \begin{aligned}
 \frac1V\mathbb E_0[\mathbf1_E\operatorname{Tr}(\Pi|D|^{-2})]
 &=\frac4{VP_0}\int\mathbf1_E
   \sum_{\substack{l\ {\rm quartets}\\0<v_l\le\tau^2}}
       \prod_{k\ne l}v_k\,d\mu_\beta\\
 &=\frac{4P_2}{VP_0}\mathbb E_{\pi_1}
       \frac{\mathbf1_E\mathbf1_{0<v_l\le\tau^2}}{1-v_l}
 \le \frac{8P_2}{VP_0}\Pr_{\pi_1}(E,\ 0<v_l\le\tau^2).
 \end{aligned}
$$

Another zero annihilates that product. The cutoff includes equality, excludes zero and eventually satisfies $\tau^2\le1/2$. The fraction is set to zero away from the marked event. This proves (3) and its exceptional-set version.

## 2. Uniformity in all four roots

For the twelve columns $J_X$ of $Q_a^T$ at a root $X$, each of the $a^4$ fine translation classes partitions the torus by disjoint cells. Fix the field. For the normal matrix $D^{-1}\Pi$, the polar factor commutes with its modulus $\Pi|D|^{-1}$. Splitting the positive square root gives

$$
 \|\Sigma_<(X,Y)\|_{\rm HS}^2\le a^{-2}
   \operatorname{Tr}(J_X^\dagger\Pi|D|^{-1}J_X)
   \operatorname{Tr}(J_Y^\dagger\Pi|D|^{-1}J_Y).
$$

Here $\rm HS$ denotes the Hilbert–Schmidt norm. Cauchy–Schwarz in a single grid at fixed displacement and $\sum_{X\ {\rm roots}}J_XJ_X^\dagger\le1$ bound the first mean. For the second moment drop $J_XJ_X^\dagger$ in the squared norm. With $\langle\cdot\rangle$ the simultaneous translation mean,

$$
 \begin{aligned}
 \langle\|\Sigma_<(X,Y)\|_{\rm HS}\rangle
 &\le \frac{\operatorname{Tr}(\Pi|D|^{-1})}{a n^4}
 \le\frac{a^3}{V}\sqrt{\operatorname{rank}\Pi\,
                         \operatorname{Tr}(\Pi|D|^{-2})},\\
 \langle\|\Sigma_<(X,Y)\|_{\rm HS}^2\rangle
 &\le \frac1{a^2 n^4}\operatorname{Tr}(\Pi|D|^{-2}).
 \end{aligned}
$$

Rectangle moments (1) and the all-rank count give $\operatorname{rank}\Pi\le C_1 V(\tau+u_0)^4$ on the common event and $12V$ times its failure probability in the exceptional mean. Hence $\mathbb E_0\operatorname{rank}\Pi\le C_1' V u_0^4$. Signed translations inside the original integral and (3) give (4), with first and second costs $C_1 a^3u_0^2\sqrt{S_N}$ and $C_1 a^2 S_N$.

Blocked propagators (3) at order two gives the high-only comparison with the full free coefficient. The cost obeys

$$
 (a u_0)^2+(a\tau)^3+\frac{(a u_0)^4}{(a\tau)^2}
 \le 3a^2 q^2 .
$$

For (5) I checked the single-block estimate before multiplying entries in blocked propagators (8)–(12). The comparison is bounded after clipping the first variation and restoring spin and contact. The projection correction is bounded with first mean $C_1[a(\tau+u_0)]^3$. The inverse between two error columns has second norm $C_1(a u_0)^2/(a\tau)$. The second moment of the removed part of the variation $Y_{ij}$ is bounded by the fourth moment of $Y_{ij}$, at most $C_1(a u_0)^4$. Taking the comparison zero on failure, the total second moment is bounded by

$$
 C_1\left([a(\tau+u_0)]^3+
 (a u_0)^4[1+(a\tau)^{-2}]
 +(1+(a\tau)^{-1})^2 e^{-V\beta^{-1-1/440}}\right)
 \le C_1'a^2q^2.
$$

The translated joint law suffices. Projection of the actual high block onto a fixed Hilbert–Schmidt ball containing the comparison gives a signed-translation covariant choice of $\widetilde T$ with no larger distance. All errors are retained. For each pairing the costs of one low block with $\widetilde T$, one with its residual, and two low blocks are bounded in total by

$$
 C_1\left(a^3u_0^2\sqrt{S_N}+a^2q\sqrt{S_N}+a^2S_N\right)
 \le C_1'a^2(q^2+S_N)
$$

by Cauchy–Schwarz, $a u_0^2\le q$ and $2q\sqrt{S_N}\le q^2+S_N$. This verifies the invertible part of (1).

## 3. Undivided singular coefficient and the common grid

The untwisted center index is divisible by four. Both chiral kernel dimensions are even by the antiunitary symmetry squaring to $-1$. Their sum differs from the index by twice an even integer. Nullity greater than four therefore kills the four-slot coefficient. At nullity four the complementary skew Pfaffian has modulus

$$
 \prod_{\substack{l\ {\rm quartets}\\v_l>0}}(\sqrt{v_l})^2=p_2,
 \qquad
 \int_{\dim\ker D=4}p_2\,d\mu_\beta=P_2\Pr_{\pi_1}(v_l=0)=VP_0S_0 .
$$

All four slots must be physical. A noise contact or any nonzero-mode pair leaves too few kernel slots. The four projection factors give $a^{-2}$. For an orthonormal kernel frame $U$, the exterior determinant is bounded by the product in (6) by Hadamard's inequality. Since the columns $J_X$ are real, conjugating the kernel frame leaves each operator norm unchanged. Each norm is at most one, with

$$
 \sum_{X\ {\rm roots}}\|U^\dagger J_X\|_{\rm op}^2
 \le\operatorname{Tr}(U^\dagger Q_a^TQ_aU)\le4.
$$

At arbitrary fixed relative positions, drop two factors. The other two lists each run once over the grid as the common origin varies. Cauchy–Schwarz gives $4/n^4$ even for identical roots. For two bilinears with both slots at their respective roots, $(X,d)\mapsto(X,X+d)$ is a bijection onto ordered pairs modulo $n$ **at fixed links and offset**. It includes the diagonal. Thus

$$
 \frac1{n^8}\sum_{\substack{X\ {\rm roots}\\d\ {\rm displacements}}}
 \|U^\dagger J_X\|_{\rm op}^2\|U^\dagger J_{X+d}\|_{\rm op}^2
 =\left(\frac1{n^4}\sum_{X\ {\rm roots}}\|U^\dagger J_X\|_{\rm op}^2\right)^2
 \le\frac{16}{n^8}.
$$

Signed translation gives the same absolute coefficient under the gauge integral. The singular free subtraction vanishes since $p_0=0$. The respective costs before fixed tensor constants are

$$
 a^{-2}VS_0\,\frac4{n^4}=4a^2 S_0,\qquad
 a^{-2}VS_0\,\frac{16}{n^8}=16\,\frac{a^6}V S_0 .
$$

This finishes (1) for the undivided coefficient and proves the singular term in (2), with no restriction $a u_0\le1$ needed in these last estimates.

## 4. Exchange terms and the amended powers

At fixed offset either exchanged product has absolute mean bounded by $C_1 n^{-8}\|\Sigma\|_{\rm HS}^2$ because $\Sigma(Y,X)=-\Sigma(X,Y)^T$. This includes the full contact at $X=Y$. Contraction by $Q_a$ and unitarity of $C$ give

$$
 \frac{\mathbb E_0\|\Sigma\|_{\rm HS}^2}{n^8}
 \le \frac{24c_a^2}{n^4}
       +\frac{2\mathbb E_0\operatorname{Tr}|D|^{-2}}{a^2n^8}.
$$

For dyadic lower edges $r=\tau,2\tau,\ldots$ below one the occupied band $(r,2r]$ costs at most $C_1r^{-2}(r+u_0)^4$ per volume by the mean count. The exceptional contribution is included via the rank bound $12V$. Geometric summation gives

$$
 \sum_{\substack{\tau\le r<1\\{\rm dyadic\ bands\ from}\ \tau}}
       r^{-2}(r+u_0)^4
 \le C_1\left(1+\frac{u_0^4}{\tau^2}\right)=C_1(1+q^2).
$$

The free thermal count $C_1Vr^4$ down to the antiperiodic gap gives a bounded free sum. Using (3) below the cutoff, $n^{-4}=a^4/V$ and $V/(a^2 n^8)=a^6/V$ proves (7) for both exchanged comparisons, without requiring any cancellation.

For $e=(a u_0)^2+a^3u_0^2(q+\sqrt{S_N})$ the parent cited $Vu_0^4\ge1$ following (7). I requested the additional justification for the constant term. The reviewed paragraph now separates

$$
 \frac{a^6}{V}
 \le\frac{(a u_0)^2}{V u_0^6}\le e,\qquad
 \frac{a^6 S_N}{V}
 \le\frac{e^2}{Vu_0^4}\le e^2 .
$$

Indeed $a^4\le u_0^{-4}$ and $Vu_0^6=N^4(\log\beta/\beta)^3\to\infty$, $Vu_0^4\to\infty$ throughout the stated coupling interval.

## 5. Direct product and both exceptional laws

Keep the manuscript's $D_i=\overline{|b_i-f_i|}$ and $L_i=\overline{|l_i|}$, the absolute differences of high and free readings and the absolute low readings averaged over a single grid. The free reading $f_i$ is bounded. Each bilinear is separately invariant, so blocked propagators (3) applies to it at order one. Taking $\mathbb E$ over links in $\mathbb E_0$ and the uniform offset, all origins are included. By that estimate and (4),

$$
 \mathbb E D_i\le C_1[(a u_0)^2+(a\tau)^3+a^3u_0^4/\tau]\le C_1'e,
 \qquad \mathbb E L_i\le C_1a^3u_0^2\sqrt{S_N}\le C_1e .
$$

On the common event, the high inverse above $1/a$ costs at most one after scaling. For the rest the polar split on the diagonal and the disjoint supports give (9) at **every** offset. Below $u_0$ use the rank at $u_0$ and the norm $1/\tau$. From $u_0$ through $1/a$ the costs per volume are at most $C_1r^3$ per dyadic band. Thus

$$
 \begin{aligned}
 D_i&\le C_1\left[1+\frac{a^3}V
   \operatorname{Tr}(\mathbf1_{\{\tau<|D|\le1/a\}}|D|^{-1})\right]
 \le C_1'[1+a^3(u_0^4/\tau+a^{-3})]\le C_1''(1+e),\\
 L_i^2&\le C_1\frac{a^6}{V^2}
   \operatorname{rank}\Pi\,\operatorname{Tr}(\Pi|D|^{-2}).
 \end{aligned}
$$

The second inequality holds on all invertible links. On the event these give second moments bounded by $C_1(1+e)\mathbb E D_i$ and $C_1 a^6u_0^4 S_N\le C_1 e^2$.

Let $E$ now denote failure of rectangle moments (1). Its probability is at most $\exp(-V\beta^{-1-1/440})$ in both $\mathbb E_0$ and $\pi_1$. The latter has gauge marginal $p_2/P_2$, covered since the free symbol has a positive-volume region with squared singular values bounded away from zero and one, hence $j_{\rm f}(1/2)\ge1$ eventually. Here $j_{\rm f}$ is the expected free quartet count of coefficient laws §1. The high residual is deterministically bounded by $C_1(1+1/(a\tau))$. For the low residual use $\operatorname{rank}\Pi\le12V$ and the indicator form of (3). Therefore

$$
 \mathbb E[\mathbf1_E(D_i^2+L_i^2)]
 \le C_1\left[(1+1/(a\tau))^2+a^6\frac{P_2}{VP_0}\right]
                    \exp(-V\beta^{-1-1/440}).
$$

To verify absorption without a susceptibility hypothesis, let $Z_m$ be the original partition and $p_{m,{\rm f}}$ the free mass polynomial. The free count gives

$$
 \log\frac{p_{1/\beta,{\rm f}}}{p_{0,{\rm f}}}
 \le\beta^{-2}\sum_{l\ {\rm free\ quartets}}
       \frac{1-v_{l,{\rm f}}}{v_{l,{\rm f}}}\le C_1V\beta^{-2}.
$$

The Lipschitz pressure correction of coefficient laws (3) changes by at most $C_1V\beta^{-2}$. With the uniform pressure error there, positivity gives

$$
 \frac{P_2}{P_0}\le \beta^2\frac{Z_{1/\beta}}{Z_0}
 \le \beta^2\exp(C_1V\beta^{-221/220}),\qquad
 C_1\beta^{-442/440}-\beta^{-441/440}
 \le -\tfrac12\beta^{-441/440}
$$

eventually. Since $a\le1/u_0$, $\tau^{-1}=\sqrt\beta$ and $e\ge u_0^2$, this absorbs both exceptional costs in $C_1'e$ and proves (8).

Finally the absolute mean of the direct difference is at most

$$
 C_1\mathbb E[D_1+L_1+D_2+L_2+(D_1+L_1)(D_2+L_2)]
 \le C_1'(e+e^2)
$$

by the fixed-field, fixed-offset bijection of §3 followed by Cauchy–Schwarz in the **joint** law. Each local reading has two equal seam signs. Both exchanges have matching signs on the two copies of each root. A common spectator of modulus at most one can be removed in the absolute upper bound before averaging, even for displacement-dependent choices. No factorization of the offset or the gauge law is used. Adding the exchanged and undivided singular costs proves (2).

## Reproduction

I replayed the identical checker at both quartic commits with Python 3.13.2. Each run passed 16,535 assertions. Strict KaTeX parsed all 18 displays and 109 inline expressions of the revised manuscript. The following command runs at the project repository root.

```sh
rev=4a2987836b6f1ec9fc6ef8602c7585647a37fd05
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^" "$rev^^^^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
git diff-tree --no-commit-id --name-status -r "$rev^" | tr '\t' ' '
for f in overlap_blocked_quartic_dec15.md check_overlap_blocked_quartic_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_blocked_quartic_dec15.py" | python3 -I -B -
```

```text
4a2987836b6f1ec9fc6ef8602c7585647a37fd05 30f2d5da2e19d0a4e266d0143e4f4930de754e54 be71c4f08692874bc754169fefd5c708f9e41f2a
be71c4f08692874bc754169fefd5c708f9e41f2a 52535931245929ca9b9d0f5bdeaad1ef9fc773ff 8a33b66cd85f1b401ff473c30c21f6531a1408ac
8a33b66cd85f1b401ff473c30c21f6531a1408ac 0f51052952f70a396b8b394522561789ef88faea 45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c
45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c c38ed80e746be30070783f51f14c9acb065cd8df 9f374cc12c16ec9a550708be44304d79e2bf9203
9f374cc12c16ec9a550708be44304d79e2bf9203 ce619b8f7ca6bc1cfa58a5029e74705cab2d299a 587d1052ba508fb9ea28f99c89eb09eb8854f7e2 356cb3932d1746fd9a22e965fba3c80828533b47
M n1/research/overlap_adjoint_20261205/overlap_blocked_quartic_dec15.md
A n1/research/overlap_adjoint_20261205/check_overlap_blocked_quartic_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_blocked_quartic_dec15.md
e37c85991d033f22676b6be010f3e246d3bc99ea
5be521f9c720ae3eb680759f13def9080df5b4080178ca3ec5bf92044d14bfd3  -
d15bf094003322908c6ef9403fb2dd854dbf602c
b7bf1d5ccce2d3a9c4d34e88c0884240615f4d71425085fdefc565847bd4dab2  -
{'saturated oriented determinant': 837, 'two blocks': 837, 'coincidence': 31, 'unit': 250, 'one translation': 2125, 'two translations': 250, 'single gain': 750, 'two gains': 750, 'exactly four': 1280, 'erasure': 1280, 'positive cost': 1280, 'same grid': 624, 'same grid absolute': 624, 'low trace': 624, 'class mean': 624, 'exchange': 624, 'mixed cost': 624, 'cut cost': 624, 'high exchange': 624, 'low exchange': 624, 'low product': 624, 'direct product': 624, 'exception exponents': 1}
Overlap blocked quartic: 16535 exact checks passed
```

## Independent finite diagnostic

Run the standalone block with `python3 -I -B -` and SymPy 1.14.0. I reused the exact integer Pfaffian recursion from my complex remainder review. The cases and comparisons below are new. They use no submitted test routine.

At $a=9$ the real coisometry in the code is `B`. For sixteen fine coordinates and eight terminal tags, retain all fine coordinates and each even tag subset of

$$
 \begin{pmatrix}CD&-Q_a^T/3\\ Q_a/3&(4/9)C^{-1}\end{pmatrix}.
$$

The left-tag pair coefficient equals $-p_0\Sigma_{ij}$, while the four-tag coefficient has the positive ordered Pfaffian sign. The regular example has squared singular values $1/2,1/5,1/10,1$ and $\tau^2=1/5$. I compare all $8^4$ ordered words and check nonzero mixing. Singular examples include nullity four with image ranks zero, two and four, a single-chirality kernel and nullity eight. Varying the contact tests whether it can affect the four-tag coefficient on that stratum. No singular inverse is taken. A separate weighted quartet enumeration extracts the linear coefficient in $m^2$ by interpolation and tests erasure with and without an indicator.

The last example uses $N=6$, $a=3$, $n=2$, all 81 offsets, increasing-coordinate transport by cyclic color rotations and the signed temporal seam. The normalized site wave in the first color, tensored with spin identity, supplies four orthonormal columns. The code's `w[b]/den` is the squared projected operator norm at root `b`. The exchange test uses the inverse equal to identity plus the wave projection times the skew spin matrix `T`, so the two identity contributions to the covariance have total magnitude $2/3$. The printed variance numerator is the number of offsets times the sum of squared class totals minus the square of their sum. Its strict positivity detects an incorrect replacement of the conditional two-root average by a product of separate all-origin averages. These finite tests are outside the thermal size sequence and establish no asymptotic estimate.

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from math import lcm,prod
from sympy import I,Matrix,Rational as Q,diag,eye,zeros,expand,kronecker_product as kron

count = Counter()
def test(k,v):
    if not v:
        raise AssertionError(k)
    count[k] += 1

def sq(x):
    return expand(x*x.conjugate())

def grid(B,n):
    # First n slots are integrated, the others are the left tags.
    test('skew',B == -B.T)
    a = [t.as_real_imag() for t in B]
    den = lcm(*(int(t.q) for z in a for t in z))
    entries = [[(int(u*den),int(v*den)) for u,v in a[i*B.cols:(i+1)*B.cols]]
               for i in range(B.rows)]
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return 1,0
        j = mask.bit_length()-1
        rest = mask^(1<<j)
        w,sign,re,im = rest,1,0,0
        while w:
            bit = w & -w
            u,v = entries[bit.bit_length()-1][j]
            if u or v:
                x,y = pf(rest^bit)
                re += sign*(u*x-v*y)
                im += sign*(u*y+v*x)
            sign = -sign
            w ^= bit
        return re,im
    out = {}
    for m in range(1<<(B.rows-n)):
        if m.bit_count()%2:
            continue
        u,v = pf((m<<n)+(1<<n)-1)
        if u or v:
            out[m] = (u+I*v)/den**((n+m.bit_count())//2)
    pf.cache_clear()
    return out

J = Matrix([[0,1],[-1,0]])
C4 = diag(-J,J)
C = kron(eye(4),C4)
Ct = kron(eye(2),C4)
G = kron(eye(4),diag(1,1,-1,-1))
T = Matrix.vstack(Matrix.hstack(zeros(2),eye(2)),Matrix.hstack(-eye(2),zeros(2)))
D1,D2,D3 = [(eye(4)+r*T).inv() for r in (1,2,3)]
phase = (3+4*I)/5
U = diag(phase,phase.conjugate(),1,1,1,1,I,-I,*([1]*8))
R = Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
U = U*kron(R,eye(4))
A = Matrix([[3,-4],[4,3]])*Matrix([[3,4,0,0],[0,0,5,0]])/25
B = kron(A,eye(4))
test('frame',(U.H*U).applyfunc(expand)==eye(16) and (U.T*C*U).applyfunc(expand)==C and U*G==G*U)
test('rows',B*B.T==eye(8) and B*C==Ct*B)
def border(D,c):
    M = Matrix.vstack(Matrix.hstack(C*D,-B.T/3),Matrix.hstack(B/3,c*Ct.inv()))
    return grid(M,16)

def slots(p):
    return sum(1<<j for j in p)

def form(M,p):
    i,j,k,l = p
    return expand(M[i,j]*M[k,l]-M[i,k]*M[j,l]+M[i,l]*M[j,k])

def physical(K,H):
    D = (H*K*H.H).applyfunc(expand)
    test('charge',D.T*C==C*D and D.H==G*D*G)
    test('circle',(2*D.H*D).applyfunc(expand)==D+D.H)
    return D

c = Q(4,9)
K = diag(D1,D2,D3,eye(4))
D = physical(K,U)
g = border(D,c)
p0 = Q(1,100)
test('vacuum',g[0]==p0)
P = U*diag(zeros(4),eye(8),zeros(4))*U.H
P = P.applyfunc(expand)
test('threshold',(P**2).applyfunc(expand)==P and P.H==P and expand((D.H*D*P).trace())==Q(6,5))
Din = (U*K.inv()*U.H).applyfunc(expand)
test('inverse',(D*Din).applyfunc(expand)==eye(16))
S = (-(c*eye(8)+B*Din*B.T/9)*Ct.inv()).applyfunc(expand)
L = (-B*Din*P*B.T*Ct.inv()/9).applyfunc(expand)
H = S-L
test('split',H.T==-H and L.T==-L)
for i,j in combinations(range(8),2):
    test('pair sign',expand(g.get(slots((i,j)),0)+p0*S[i,j])==0)
mixed = False
for w in combinations(range(8),4):
    mix = expand(form(S,w)-form(H,w)-form(L,w))
    mixed |= mix!=0
    test('mixed',expand(form(H-L,w)-form(S,w)+2*mix)==0)
test('nonzero mixed',mixed)
for w in product(range(8),repeat=4):
    sign = (-1)**sum(i>j for k,i in enumerate(w) for j in w[k+1:])
    z = sign*g.get(slots(w),0) if len(set(w))==4 else 0
    test('all orders',expand(z-p0*form(S,w))==0)

chiral = diag(zeros(2),eye(2),zeros(2),eye(2),D1,D2)
for K,H,p2,r in [(diag(zeros(4),D1,D2,D3),U,Q(1,100),4),
                 (diag(D1,D2,eye(4),zeros(4)),eye(16),Q(1,10),0),
                 (chiral,eye(16),Q(1,10),2),
                 (chiral,U,Q(1,10),4),
                 (diag(zeros(8),D1,D2),U,0,8)]:
    D = physical(K,H)
    Z = [i for i in range(16) if K[i,i]==0]
    F = B*H[:,Z]
    test('kernel rank',F.rank()==r and (D*H[:,Z]).applyfunc(expand)==zeros(16,len(Z)))
    ff = [border(D,s) for s in (c,0,1)]
    test('minimal degree',all(m.bit_count()>=len(Z) for g in ff for m in g))
    active = 0
    for w in combinations(range(8),4):
        z,t,v = [g.get(slots(w),Q(0)) for g in ff]
        test('contact independence',z==t==v)
        expected = p2*F[list(w),:].det()/81 if len(Z)==4 else Q(0)
        test('kernel determinant',sq(z)==sq(expected))
        active += z!=0
    test('visibility',bool(active)==(r==len(Z)==4))

# Indicator insertion in the original one-mark marginal.
from math import comb
threshold = Q(1,5)
for flag in (False,True):
    tr = low = erased = zero = marked_zero = weighted = 0
    for m,v in enumerate(product((Q(0),Q(1,10),threshold,Q(1,2),Q(1)),repeat=4)):
        if flag and (m%5!=4 or m%7==1):
            continue
        weight = 1+(11*m+5)%17
        p = lambda t: prod(x+t*(1-x) for x in v)
        p2 = sum((-1)**(j+1)*comb(4,j)*(p(j)-p(0))/j for j in range(1,5))
        selected = [(x,(1-x)*prod(v[:j]+v[j+1:])) for j,x in enumerate(v)]
        test('mass coefficient',p2==sum(r for x,r in selected))
        weighted += weight*p2
        if p(0):
            tr += 4*weight*p(0)*sum(1/x for x in v if x<=threshold)
        else:
            zero += weight*p2
        for x,r in selected:
            if 0<x<=threshold:
                low += weight*r
                erased += 4*weight*r/(1-x)
            if x==0:
                marked_zero += weight*r
    test('erasure',0<tr==erased<=8*low)
    test('zero mark',0<zero==marked_zero<weighted-low)

# Four-spin rank-four frame with a nonuniform color wave.
a,n = 3,2
N = a*n
sites = set(product(range(N),repeat=4))
def wave(y):
    return 1+(y[0]+3*y[1]+5*y[2]+7*y[3])%11
den = a**4*sum(wave(y)**2 for y in sites)
def cell(x):
    u = [0,0,0]
    used = set()
    for h in product(range(a),repeat=4):
        y = list(x)
        color = 0
        for j in range(4):
            for step in range(h[j]):
                color = (color+y[(j+1)%4]+j)%3
                y[j] = (y[j]+1)%N
        z = tuple(y)
        used.add(z)
        u[color] += (-1)**((x[3]+h[3])//N)*wave(z)
    test('cell size',len(used)==a**4)
    return u,used
rows = {x:cell(x) for x in sites}
roots = list(product(range(n),repeat=4))
spin = [(int(t),int(s)) for t,s in zip(C4.inv(),T*C4.inv()) if t or s]
totals = []
for offset in product(range(a),repeat=4):
    used = set()
    cols = {}
    for b in roots:
        x = tuple(j+a*k for j,k in zip(offset,b))
        cols[b],support = rows[x]
        test('disjoint',used.isdisjoint(support))
        used.update(support)
    test('partition',used==sites)
    w = {b:sum(t*t for t in cols[b]) for b in roots}
    total = sum(w.values())
    test('compression',0<total<=den)
    totals.append(total)
    visited = set()
    saturated = exchange = 0
    for d in roots:
        fixed = 0
        for b in roots:
            y = tuple((j+k)%n for j,k in zip(b,d))
            visited.add((b,y))
            fixed += w[b]*w[y]
            # Numerator of -3 times the covariance block, denominator den.
            dot = 0
            for i,u in enumerate(cols[b]):
                for j,v in enumerate(cols[y]):
                    contact = 2*den*(b==y and i==j)
                    dot += sum((contact*t+u*v*s)**2 for t,s in spin)
            test('exchange block',dot==48*den**2*(b==y)+4*w[b]*w[y])
            exchange += dot
        test('fixed displacement',fixed<=den**2)
        saturated += fixed
    test('all root pairs',visited==set(product(roots,repeat=2)))
    test('saturation mean',saturated==total**2)
    test('exchange mean',exchange==48*den**2*n**4+4*total**2)
gap = len(totals)*sum(t*t for t in totals)-sum(totals)**2
test('offset variance',gap>0)
print('Distinct offset sums',len(set(totals)),'of',len(totals))
print('Variance numerator',gap)
print(dict(count))
print(sum(count.values()),'independent exact checks passed')
```

```text
Distinct offset sums 81 of 81
Variance numerator 434973559564728
{'frame': 1, 'rows': 1, 'charge': 6, 'circle': 6, 'skew': 16, 'vacuum': 1, 'threshold': 1, 'inverse': 1, 'split': 1, 'pair sign': 28, 'mixed': 70, 'nonzero mixed': 1, 'all orders': 4096, 'kernel rank': 5, 'minimal degree': 5, 'contact independence': 350, 'kernel determinant': 350, 'visibility': 5, 'mass coefficient': 732, 'erasure': 2, 'zero mark': 2, 'cell size': 1296, 'disjoint': 1296, 'partition': 81, 'compression': 81, 'exchange block': 20736, 'fixed displacement': 1296, 'all root pairs': 81, 'saturation mean': 81, 'exchange mean': 81, 'offset variance': 1}
30710 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
