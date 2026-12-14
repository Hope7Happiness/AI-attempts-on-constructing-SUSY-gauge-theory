# Independent technical review of the two massless overlap current bounds

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at B08.5, D01 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(13) at the revised head.** I found no remaining blocking defect. The exact positive low-mark term governs the normalized mean square of the uncontracted noncontact error. For the current pair it gives upper bounds. The rational part admits both endpoint estimates without assuming a bound on the massless susceptibility.

I checked the [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7698264315) from `work/github_7698264315.txt`, Git blob `1afe3b6535c051feffd712be3de6f91afd59db14`, SHA-256 `bc07db692a28807fe185ef5bdbfbffdeac7209927ec98454b674aca6d53cae79`. Its rational decomposition, forced-zero subtraction and position average are in §5 through (11). The clover tail, fixed endpoints, strict positive low term and threshold comparison go beyond that proposal.

I flagged the wording about unitary transport in §5.1 of the sole parent's proof, blob `7abfc3a39d29e76559c53603a20884bf7de52491`, SHA-256 `37d56fc701ffedc32e511c3b35e0282275389ad30d30f1165cf3b27ef2f315b5`. The revision changes only that passage, citing geometric transport §2 and making the convex average explicit. I verified the edit and replayed the unchanged checker on both commits.

I authored neither reviewed file. My contribution here was the transport query. I authored the upstream geometric transport argument and contributed the loss observation credited in local spectral law §3 and the entropy argument credited in two-sided counts §3. The entropy argument is separate from the exceptional probability used here. Earlier reviews include rectangle moments, binary averages, the fourth moment, momentum trace, exterior marks, massless exterior, threshold erasure, narrow marks, fine susceptibility, translated spectrum and blocked propagators. I checked this application independently. This is internal AI review with no change to any scientific grade.

## Immutable inputs

The table follows the first-parent chain in chronological order. The sole parent adds the two reviewed files to the corrected blocked-propagator proof. Project paths are relative to `n1/research/overlap_adjoint_20261205`. All project inputs below the first two rows agree with that corrected revision. All except the blocked-propagator note also agree with input main and proposal main, including both proposal pins. SHA-256 uses raw Git payloads. I checked the [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) copies `work/oe_Overlap.lean` and `work/we_Gap.lean` against the manifest and computed both hashes in the last two rows. I used the adjoint full-operator audit for the temporal-only seam and checked the issue, milestone scope and obstruction register. I did no Lean build.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Proposal main | `f0a0b119e40a09a186974ba501f9e57ac80a4a61` | `fdb105b7fbb30455906f652bb3a3d43b068ff883` | `39f8ada44f6a1e9c71300076bbfd117d2d895a354d70bedec87f908b13ab81e7` | `1bd8d8f2277523eb5b5a75d5f9c885a9c915d937ec9a2ba35ee8c94852676948` |
| Input main | `1a0a748d3c970f62291a0e917bde8c9b18f16e15` | `28b6db2dab37b0cbbf67f2d996cd220fce09b9a9` | `f565dccfd601863b80058869ed30886e7bba3454650e2aed71db436dfd4ca3af` | `a6e1b77acebb4f7f88d1b8f1afb865f853b8c70e63cf3e94ac497faab3176956` |
| Blocked proof | `64c3cad199a10bf3d386657e76a2775aca0ed514` | `c84b362b2a27db3a495b151d4eff0d132c8ca8a1` | `05115e2da799e6a06e5b58ff0ae3693b530bc710cb5370e28a1cf086af0d1654` | `42961b8ec735137339ce71393cada509050acbe47f8d703be6f9d2d25014b687` |
| Blocked correction | `c4776647e8da55235ce35973cbdf9221b48f0247` | `af15b56911f585d739afe72abf55067aefb9d9fd` | `21c9d761a4e4c427be2104f7220c69f73bdd6bf29bb07f32e70aad161d5b2b46` | `9f7ce9d5013a524b340d074c06207a0585b0cc1d4d66af029fdc44d7e5a9a97a` |
| Sole parent | `aeee4cde2d99b113bf6ef2af3ed417276da9b031` | `92a95e1309bbc498e54e459aac8bf73f0df6ccdc` | `858fa5a47ddb1c33063f0f69eb54049bc370690f16df462d8e325ab2e4e53b97` | `6014b2752fdea336b7c744b24b6ce93326606ebb2afc6e36d28d7170bf1e9e23` |
| Reviewed | `948894486702e0ea45f63d1ad304a8df22737e09` | `cec56d329177823c2cf071cdd7c7819d13283e70` | `1806838d2638fb58df7325e323ad0c41cf7c081e4a6889fb7e7ce142a7c37dde` | `e3d9dd520d90dd8dcef41223131caf9f192a5ea3b28e9c4f71cb9c6c456439e5` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_local_current_dec14.md` | `dac3c93a9b9d1ef4a77e5e63c1553806bdd3f886` | `7fc506bf46460529b1dad4e0a852ec299605b37266419c1adde32b72e9b153d5` |
| `check_overlap_local_current_dec14.py` | `d910eb21758ec5225529945c9c35bc525e6feade` | `a70e826adefd782dcbed34445a6b6c6a5b6c2161ad74d853601425eff82bdfd2` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../joint65_20261211/overlap_gauge_rows_dec12_followup.md` | `2277cc396713cb102fe5996a32d5200752d9bfaa` | `a238216c910bc4d5233e48575373da14bc728c0eb69a6bd8cc461ec0cd72ea3f` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_blocked_propagator_dec14.md` | `40d77329acb863991456d35dea7ec7704b1ca9d6` | `e4ebb729e4d1a02012af485e695cb21f8fa3df18a1c9706ec6af28500dd091a9` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `../joint65_20261211/whole_coarse_haar_covariance_20261212.md` | `811434d856895a272c14a55992e59a220797a380` | `14fbca4f3be439652d0ecfcecb9094e958d52467a4454cfbbabde585ed7e55b6` |
| `overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` | `e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_fine_susceptibility_dec14.md` | `1c02ecf7185b8a5dafeed5474473c7b7d565c215` | `43e9e1f3d7e75869bad4b186a632f4ca3d65ad7f1306912e431a46466f71e762` |
| `overlap_repeated_continuum_dec13.md` | `55f545fb44eae53dff68655b03c04dc28a06e692` | `c85d4954ef88b122d1ece35f1b953d4d94b639fdc279cb248c7e6a5a23c10f9a` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | `cda0a113fefa2af668108ba4b8bef181db24f0164b7d3d79c4b8e750eb23d45e` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## Original law and contact

Use the thermal adjoint half overlap $D$ with periodic gauge and spatial spin, antiperiodic time spin and the smooth gauge collar $d\mu_\beta$. The side $N=32\cdot3^i$ tends to infinity with $\beta/\log N$ in a compact positive interval, fine volume $V=N^4$ and $g^2\beta=4$. The probe $D_m=D+m(1-D)$ leaves the sea mass zero. In `Gap.lean` lines 21–51 the signed shifts commute with spin. In `Overlap.lean` lines 14–63 the Hermitian sign squares to the identity on the collar. With spin chirality $\mathrm{chir}$, unitarity of $2D-1$ and $D^\dagger=\mathrm{chir}\,D\,\mathrm{chir}$ imply

$$
D^\dagger D=DD^\dagger=(D+D^\dagger)/2=(\mathrm{chir}\,D)^2,\qquad
A^\dagger A=(D^\dagger D)^{-1}-1,\quad A=D^{-1}-1
$$

on invertible fields. The positive exponent $\lambda^T C D\lambda/2$ with unitary skew charge $C$ gives the ordered two-field contraction $-D^{-1}C^{-1}$. A skew pair of upper entry $s$ gives $1/s$ by Berezin integration. Two odd sources placed on the left give the opposite sign from commuting the second past the first field. The absolute bound uses ordinary transpose on the second current. It includes the identity contact from $D^{-1}=1+A$.

By the center-index formula at zero twist and the even chiral nullities $n_\pm$ of spectral mass,

$$
n_+ + n_-=(n_+-n_-)+2n_-\in4\mathbb Z .
$$

At positive nullity every two-source complementary minor vanishes by rank. A four-source minor can survive at nullity four. For $v_l$ the squared singular values once per quartet, the coefficients $p_k$ of $m^k$ and their integrals $P_k$ satisfy

$$
\operatorname{Pf}(CD_m)=\prod_{l\ \mathrm{quartets}}[v_l+m^2(1-v_l)],
\qquad P_k=\int p_k\,d\mu_\beta,\qquad P_0=Z_0>0.
$$

Thus the normalized pair uses expectation $\mathbb E_0$ under $p_0\,d\mu_\beta/P_0$ with no contribution missing. The one-mark law $\pi_1$ assigns density $(1-v_l)\prod_{r\ne l}v_r/P_2$ against the gauge weight and quartet counting. The free thermal gap and an open neighborhood of free links give positive $P_2$ as well.

## Clover tail and translation in (2)–(4)

For $X=\beta|1-U_f|^2$ on one face and $X_x$ its translates, let $\mathbb E_{\rm g}$ denote pure gauge expectation with normalization $Z_{\rm g}$. Use the pure exponential estimate of rectangle moments §1 **before** the simultaneous event. For the constants $c_0,c>0$ there, Jensen, translation and Cauchy–Schwarz give

$$
\begin{aligned}
c_0 V\mathbb E_0[X\mathbf1_{X\ge t}]
&\le 2\log\mathbb E_0\exp\left(\tfrac{c_0}2
  \sum_{x\ \mathrm{sites}}X_x\mathbf1_{X_x\ge t}\right)\\
&\le\log\mathbb E_{\rm g}(Z_{\rm g}p_0/P_0)^2+
\log\mathbb E_{\rm g}\exp\left(c_0\sum_{x\ \mathrm{sites}} X_x\mathbf1_{X_x\ge t}\right)\\
&\le C_1[V\beta^{-221/220}+N^3(1+\log\beta)+Ve^{-ct}] .
\end{aligned}
$$

Coefficient laws (3) covers zero sea mass. The boundary term divided by $V$ is at most $\beta^{-221/220}$ eventually. This proves (2). For $0\le t\le 4\beta$ the exact layer identity is

$$
 X^2\mathbf1_{X\ge t}
 =tX\mathbf1_{X\ge t}+\int_t^{4\beta}X\mathbf1_{X\ge s}\,ds.
$$

The constant tail costs $4\beta\cdot\beta^{-221/220}=4\beta^{-1/220}$. The exponential tail costs at most $C_1 e^{-ct/2}$. The integrand vanishes above the support.

For the four oriented leaves of current and Ward (4), the color vector of $F_{\rho\sigma}(x)$ is half the sum of the quaternion vectors in the basis $-i\sigma_j$ with Pauli matrices $\sigma_j$. Each vector square is at most $|1-U_p|^2$ for leaf $p$. Cauchy–Schwarz on four leaves and then six planes gives, for a deterministic spinor of norm at most one, the squared full current row $Y_i(x)=\|F_i(x)\|^2$ with its $1/g$ factor,

$$
Y_i(x)\le\frac6{g^2}\sum_{\substack{\rho<\sigma\\\mathrm{planes}}}
 |F_{\rho\sigma}(x)|_{\rm color}^2
\le \frac32\sum_{p\ \mathrm{clover\ leaves}}X_p
\le36\max_{p\ \mathrm{clover\ leaves}}X_p .
$$

Consequently $Y_i^2\mathbf1_{Y_i\ge t}\le36^2\sum_{p\ \mathrm{clover\ leaves}}X_p^2\mathbf1_{X_p\ge t/36}$, proving (3) with multiplicities even when faces overlap.

For the site block $B(x,y)$ of any comparison matrix let $b_B(x,y)$ be the vacuum expectation of the absolute current contraction with $B(x,y)C^{-1}$. A gauge spectator bounded by one is harmless. Two applications of Cauchy–Schwarz give

$$
 b_B(x,y)^2
 \le \left(\mathbb E_0 Y_i(x)^2\,\mathbb E_0 Y_j(y)^2\right)^{1/2}
             \mathbb E_0\|B(x,y)\|_{\rm HS}^2 .
$$

Here the Hilbert–Schmidt square sums all squared entry moduli. Under simultaneous translation of the block norms in law, the sum of the last factor over either endpoint is $V^{-1}\mathbb E_0\|B\|_{\rm HS}^2$, proving (4). Arbitrary deterministic tests stay at their prescribed sites.

For the color comparison $F$, binary paths use periodic color. Translation moves their output and permutes input site labels at each level. The row square loses the permutation, so its trace cutoff and inverse square root translate exactly. A free choice of orthonormal rows occurs only at zero cosine, where it drops out. The starting identity row uses the translated site copy. Concatenation therefore induces one common permutation of all copies. It commutes with the copied free inverse. The temporal seam requires the same signed site translation on each spin space. The permutation and sign on physical slots have determinant one because there are twelve slots per site. The gauge and Pfaffian laws are invariant. This gives joint covariance of the physical spectral functions and $A'=F(D_{\rm f}^{-1}-1)F^\dagger$, with $D_{\rm f}$ the free thermal matrix at the same size.

## Positive low spectrum and the two fixed sites in (1), (5)–(8)

Write $\Pi_t$ for the spectral projection of $|D|=(D^\dagger D)^{1/2}$ through $t$, $\tau=\beta^{-1/2}$, $\Pi=\Pi_\tau$, $u_0=\sqrt{\log\beta/\beta}$ and $q=(\log\beta)/\sqrt\beta$. In all ranks (5), right multiplication by $F^\dagger\mathrm{chir}$ is contractive. The two output projections there are orthogonal. Since $FF^\dagger=1$ and $F$ intertwines chirality, their sum gives

$$
\begin{aligned}
 V^{-1}\mathbb E_0\|(1-\Pi_{u_0})D^{-1}-FD_{\rm f}^{-1}F^\dagger\|_{\rm HS}^2
 &\le C_1u_0^2\log(2/u_0),\\
 (1-\Pi_{u_0})A-A'
 &=(1-\Pi_{u_0})D^{-1}-FD_{\rm f}^{-1}F^\dagger+\Pi_{u_0}.
\end{aligned}
$$

By all ranks §4, $V^{-1}\mathbb E_0\operatorname{Tr}\Pi_{u_0}\le C_1u_0^4$. The exceptional cost is at most $C_1(N^2+u_0^{-2})e^{-V\beta^{-1-1/440}}$ by the thermal gap and restricted inverse. Restoring $\tau<|D|\le u_0$ costs at most $C_1u_0^4/\tau^2=C_1q^2$ in expected squared norm per volume. Both preceding costs are bounded by $C_1'q^2$.

With $R_1=P_2/(VP_0)$ and $S_N=R_1\Pr_{\pi_1}(0<v_l\le1/\beta)$, multiplication before integration gives on invertible fields

$$
 p_0\|\Pi A\|_{\rm HS}^2
 =4\sum_{\substack{l\ \mathrm{quartets}\\0<v_l\le\tau^2}}
        (1-v_l)\prod_{r\ne l}v_r .
$$

The right side vanishes on singular fields since any strictly positive mark leaves a zero factor. Division by $VP_0$ after integration gives $4S_N$. Thus (5) and the reverse triangle inequality in the joint matrix and vacuum square norm give (6),

$$
 \left|\left(V^{-1}\mathbb E_0\|A-A'\|_{\rm HS}^2\right)^{1/2}
             -2\sqrt{S_N}\right|\le C_1 q .
$$

This proves the equivalence for that matrix norm. For the free odds $\alpha_N=p_{2,{\rm f}}/(Vp_{0,{\rm f}})$, threshold erasure (1) with $j=0,k=1,h=\tau$ yields

$$
 \left|\frac{R_1\Pr_{\pi_1}(v_l>\tau^2)}{\alpha_N}-1\right|
 \le e^{C_1q^2}-1 .
$$

The uniform upper bound on $\alpha_N$ and the disjoint partition into zero, positive through $\tau^2$, and above $\tau^2$ give (7). In particular the mass exactly at the positive threshold belongs to $S_N$.

Blocked propagator §2 gives the free kernel bound $C_1(1+d)^{-3}$ at periodic graph distance $d$. Its dyadic Fourier terms of momentum scale $s$ cost at most $C_1s^3\min(1,(sd)^{-4})$ for $d>0$ by four differences and the thermal count. For $d=0$ use $C_1s^3$. Direct sums preserve operator norm and both site compressions are contractions. Subtracting the identity affects only $x=y$. Equation (3) then gives the first line of (1) and the contact bound. Squared decay is summable by the site count $C_1(1+d)^3$. Applying (4) to (6) proves the second line.

For the last line of (1), apply (4) above $\tau$. Below and at $\tau$, the squared norm of the block row of $\Pi$ is $\operatorname{tr}\Pi(x,x)$, the trace over twelve slots. Since $\Pi A=\Pi(\Pi A)$, Cauchy–Schwarz and translation give (8),

$$
 b_{\Pi A}(x,y)^2\le\mathbb E_0[Y_i(x)Y_j(y)\operatorname{tr}\Pi(x,x)]
          \,\mathbb E_0\|(\Pi A)(\cdot,y)\|_{\rm HS}^2
 =4S_N\mathbb E_0[Y_i(x)Y_j(y)\operatorname{tr}\Pi(x,x)] .
$$

For either squared row norm $Y$ use $T=K\log\beta$ with $K$ sufficiently large. Since $0\le\operatorname{tr}\Pi(x,x)\le12$,

$$
 \mathbb E_0[Y^2\operatorname{tr}\Pi(x,x)]
 \le T^2V^{-1}\mathbb E_0\operatorname{Tr}\Pi+
       12\mathbb E_0[Y^2\mathbf1_{Y\ge T}]
 \le C_1[(\log\beta)^4/\beta^2+\beta^{-1/220}].
$$

Use $2Y_iY_j\le Y_i^2+Y_j^2$, then take the root. The cost is $C_1\beta^{-1/440}\sqrt{S_N}$ with all correlations retained. Bounded $S_N$ suffices for both the uniform square sum and decay at diverging lattice distance. The pointwise error alone tends to zero already for $S_N=o(\beta^{1/220})$.

## Rational probe and full average in (9)–(11)

For $0<m\le1/2$ put $B_m=D_m^\dagger D_m=D^\dagger D+m^2(1-D^\dagger D)$. Normality gives on all fields

$$
 A_m=(1-D)D^\dagger B_m^{-1}
 =\frac{D^\dagger-D}{2}B_m^{-1}
 =\frac{D_m^{-1}-(D_m^{-1})^\dagger}{2(1-m)} .
$$

For $d_l=v_l/[v_l+m^2(1-v_l)]$ the probe and remainder multiply $A$ by $d_l$ and $1-d_l$ on each invertible quartet. The squared singular value of the probe is $v_l(1-v_l)/[v_l+m^2(1-v_l)]^2\le [v_l+m^2(1-v_l)]^{-1}$. Multiplying the two squared traces by $p_0$ gives four times the one-mark weights times the respective squares. One forced zero leaves only its own mark, with $d_l=0$ and $(1-d_l)^2=1$. Two or more zeros kill every one-mark weight. Thus

$$
 \frac{\mathbb E_0\|A_m\|_{\rm HS}^2}{4V}=R_1\mathbb E_{\pi_1}d_l^2,\qquad
 \frac{\mathbb E_0\|A-A_m\|_{\rm HS}^2}{4V}
 =R_1[\mathbb E_{\pi_1}(1-d_l)^2-\Pr_{\pi_1}(v_l=0)] .
$$

This checks the subtraction in (9) and keeps the original denominator.

Write $E$ for the full sum of half-trace deficits, so $\sum_{f\ \mathrm{faces}}|1-U_f|^2=2E$. Every face occurs four times in the clovers. Hence $\sum_{x\ \mathrm{sites}}Y_i(x)\le48E/g^2$ for either list. Cauchy–Schwarz over site pairs gives the product of the Hilbert–Schmidt norm and the geometric mean of the two row sums. Use coarse volume $V_c=V/81$, pressure bound $H=C+11000+6\log\beta/V_c$ with the pressure constant of current hierarchy (1), and $\beta\ge2\cdot960^2$. Cauchy–Schwarz under the vacuum and hierarchy (3) give the multiplier in (10),

$$
 \frac{48}{g^2 V^2}(\mathbb E_0 E^2)^{1/2}
 \le\frac{48}{g^2 V^2}\frac{2(HV_c+2)}{\beta}
 =\frac{24}V\left(\frac{H}{81}+\frac2V\right).
$$

The diagonal contact uses the first moment $2HV_c/\beta$ as an upper bound and costs at most $24H/(81V)$.

The free count through $t$ is at most $C_1Vt^4$. The positive mass increases squared singular values. Each dyadic band ending at $t$ costs at most $4C_1t^2$ in free inverse-square trace per volume. Two-sided counts (1) bounds the probe square per volume by $C_1[1+(\log\beta)^3/\beta+q^4/m^2]$. At $m=q^{3/2}$ the last term is $q$. For the transported Hermitian inverse $K_m$ there, right multiplication by $\mathrm{chir}$ restores the inverse order. The anti-Hermitian part is contractive for the Hilbert–Schmidt norm and $(1-m)^{-1}\le2$. Thus comparison with $\widetilde A_m=[K_m\mathrm{chir}-(K_m\mathrm{chir})^\dagger]/[2(1-m)]$ costs at most $C_1[q+q^2(1+|\log q|)]$ in squared norm per volume on the event of two-sided counts (3).

The geometric average $Q_y(x)$ is contractive by convexity of operator norm over its orthogonal path factors. The long cutoff lies in $[0,1]$. Thus on every field $\|K_m\|_{\rm HS}^2\le\operatorname{Tr}B_{m,{\rm f}}^{-1}\le C_1V$. The complementary cost is at most $C_1(1+q^{-3})e^{-Vq^2/3}$ by two-sided counts §3. This gives (11) after (9)–(10), with the same random currents on both sides.

## Threshold probe in (12)–(13) and physical scope

Take $m=\tau$. Through $u_0$ the squared probe costs at most $C_1u_0^4/m^2=C_1q^2$ per volume. For $|D|>u_0$ the scalar remainder is at most $m^2/|D|^3$. On the good event the dyadic bands $t<|D|\le2t$ starting at $u_0$ cost

$$
 \sum_{\substack{t=2^ju_0<1\\ j\ge0,\ \mathrm{dyadic\ bands}}}
         C_1t^4m^4/t^6
 \le \frac{4C_1m^4}{3u_0^2}\le C_1'q^2.
$$

Together with the comparison at $u_0$ this proves the first part of (12).

For a fixed integer $k\ge1$, compare $d_l^k$ with $\mathbf1_{v_l>m^2}$ and $(1-d_l)^k$ with $\mathbf1_{v_l\le m^2}$. The two errors vanish at zero. At $0<v_l\le m^2$ either absolute error times $(1-v_l)/v_l$ is at most $k(1-v_l)d_l/v_l\le k/m^2$. At $m^2<v_l\le u_0^2$ use $1/v_l\le1/m^2$. Above $u_0^2$ both weighted errors are bounded by $k m^2/v_l^2$ since $1-d_l^k\le k(1-d_l)$. Counting gives total cost per volume at most

$$
 C_k[u_0^4/m^2+m^2\log(2/u_0)]\le C_k'q^2 .
$$

On exceptional fields the probe and restricted comparison have polynomial bounds, and the weighted errors are bounded by $k/m^2$ per quartet. The same exponential failure absorbs them. Multiplication by $p_0$ on the positive modes and (7) prove both scalar estimates in (12). Equations (4) and (10) give (13) at either fixed end and in the position average.

The physical current of dimension $7/2$ has lattice test factor $N^{-1/2}$ per summed site. For two bounded tests the direct absolute error estimate from the position average in (13) costs $C_1V^2 q/(N\sqrt V)=C_1N^5q$. It gives no convergence at physical smearing. The next missing estimate for the full uncontracted mean square comparison is $S_N\to0$. Uniform susceptibility also requires control of the forced-zero weight. Higher saturation, the physical hierarchy and continuum supersymmetry remain open.

## Reproduction

Run from the repository with Python 3.13.2. I replayed the two proof revisions with the same checker blob. The output below uses the revised commit. Strict KaTeX 0.16.21 parsed all 27 displayed and 162 inline formulas of each manuscript.

```sh
rev=948894486702e0ea45f63d1ad304a8df22737e09
sub=n1/research/overlap_adjoint_20261205
base=1a0a748d3c970f62291a0e917bde8c9b18f16e15
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^" "$base" "$base^1"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
git diff-tree --no-commit-id --name-status -r "$rev^" | tr '\t' ' '
git rev-parse "${rev}^:$sub/overlap_local_current_dec14.md"
git show "$rev^:$sub/overlap_local_current_dec14.md" | shasum -a 256
for f in overlap_local_current_dec14.md check_overlap_local_current_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_local_current_dec14.py" | python3 -I -B -
```

```text
948894486702e0ea45f63d1ad304a8df22737e09 cec56d329177823c2cf071cdd7c7819d13283e70 aeee4cde2d99b113bf6ef2af3ed417276da9b031
aeee4cde2d99b113bf6ef2af3ed417276da9b031 92a95e1309bbc498e54e459aac8bf73f0df6ccdc c4776647e8da55235ce35973cbdf9221b48f0247
c4776647e8da55235ce35973cbdf9221b48f0247 af15b56911f585d739afe72abf55067aefb9d9fd 64c3cad199a10bf3d386657e76a2775aca0ed514
64c3cad199a10bf3d386657e76a2775aca0ed514 c84b362b2a27db3a495b151d4eff0d132c8ca8a1 1a0a748d3c970f62291a0e917bde8c9b18f16e15
1a0a748d3c970f62291a0e917bde8c9b18f16e15 28b6db2dab37b0cbbf67f2d996cd220fce09b9a9 f0a0b119e40a09a186974ba501f9e57ac80a4a61 1526884c0879d3f1ccd5bd0ebc51a84247ba95c5
f0a0b119e40a09a186974ba501f9e57ac80a4a61 fdb105b7fbb30455906f652bb3a3d43b068ff883 6fd28f3af25777c433c325f7bbaa1538a0fc91b9 25f8d8977c52aaba0fe4ed7a4d66322dcda49f33
M n1/research/overlap_adjoint_20261205/overlap_local_current_dec14.md
A n1/research/overlap_adjoint_20261205/check_overlap_local_current_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_local_current_dec14.md
7abfc3a39d29e76559c53603a20884bf7de52491
37d56fc701ffedc32e511c3b35e0282275389ad30d30f1165cf3b27ef2f315b5  -
dac3c93a9b9d1ef4a77e5e63c1553806bdd3f886
7fc506bf46460529b1dad4e0a852ec299605b37266419c1adde32b72e9b153d5  -
d910eb21758ec5225529945c9c35bc525e6feade
a70e826adefd782dcbed34445a6b6c6a5b6c2161ad74d853601425eff82bdfd2  -
{'circle': 3003, 'mass square': 3003, 'probe real part': 3003, 'probe imaginary part': 3003, 'probe odds': 3003, 'remainder': 3003, 'high remainder': 3003, 'low norm': 3003, 'split at probe': 12012, 'upper band': 10188, 'one mark': 648, 'partition': 648, 'forced': 648, 'singular subtraction': 273, 'strict trace': 375, 'joint unconditioned': 3, 'joint regular part': 3, 'joint subtraction': 3, 'joint strict trace': 3, 'projection': 10360, 'mixed fourth': 1624, 'fixed pair': 1624, 'fixed endpoint': 280, 'opposite endpoint': 280, 'position': 280, 'tail and rank': 840, 'position constant': 1152, 'contact': 1152, 'band cost': 1152, 'geometric': 1152, 'layer integral': 4608, 'clover power': 1}
73333 exact checks passed
```

## Independent exact diagnostic

Run the following standalone code with `python3 -I -B -` and SymPy 1.14.0. On a periodic $2^4$ torus it builds all four oriented leaves, the six-plane Clifford rows and the bound with $\beta=36$, $g=1/3$. This tests algebra outside the large-coupling regime. Separate rational matrix fixtures use the charge of `measure_and_chiral.md`, direct complementary Pfaffians, zero, one and two forced quartets and $m=1/5$. Positive squared singular values include $1/65$, $1/25=m^2$ and $1/5$. I used the chirality times Clifford matrix for the skew-Hermitian part of the spectral fixtures to satisfy the charge transpose identity. A trial using the imaginary unit times a single Clifford matrix failed this identity and was discarded.

For the endpoint check the two-site shift squares to minus identity. Site labels of copies are permuted separately. The low projection has rank eight and joins both sites. The two translated current lists use the computed clover rows with deterministic spin tests tied to the sites. For squared moduli $p,q$ and proposed bound $b$ the code checks $(\sqrt p+\sqrt q)^2/4\le b$ by $4b-p-q\ge0$ and $(4b-p-q)^2\ge4pq$. These finite tests exercise matrix and source identities. They do not sample the physical gauge integral or establish uniform analytic estimates.

```python
from collections import Counter
from itertools import combinations,product
from math import prod
from sympy import I,Matrix,Rational as Q,diag,eye,zeros,expand,kronecker_product as kron

count = Counter()
def test(tag,ok):
    if not ok:
        raise AssertionError((tag,count[tag]))
    count[tag] += 1

def clean(M):
    return M.applyfunc(expand)

def sq(M):
    return expand(sum(x*x.conjugate() for x in M))

X = Matrix([[0,1],[1,0]])
Y = Matrix([[0,-I],[I,0]])
Z = diag(1,-1)
G = [kron(Y,p) for p in (X,Y,Z)]+[kron(X,eye(2))]
C = diag(-I*Y,I*Y)
H = kron(Z,eye(2))
for a,b in product(range(4),repeat=2):
    test('Clifford',G[a]*G[b]+G[b]*G[a] == 2*int(a==b)*eye(4))
    test('charge',G[a].T*C == -C*G[a] and G[a]*H == -H*G[a])

# Link numerator with common denominator 5, vector basis -i sigma.
def mul(p,q):
    w,x,y,z = p
    a,b,c,d = q
    return (w*a-x*b-y*c-z*d,w*b+x*a+y*d-z*c,
            w*c-x*d+y*a+z*b,w*d+x*c-y*b+z*a)

def link(x,j):
    return (3,)+tuple((4 if (x+j)%3 else -4)*int(k==(x*x+2*j+x*j)%3)
                      for k in range(3))

def leaf(x,steps):
    start = x
    u = (1,0,0,0)
    for j,sign in steps:
        y = x^(1<<j)
        w,*v = link(x if sign==1 else y,j)
        u = mul(u,(w,)+tuple(sign*t for t in v))
        x = y
    test('oriented leaf',start==x and sum(t*t for t in u)==5**8)
    return u

E = 0
R = {}
for x in range(16):
    weights = []
    rows = [zeros(4) for j in range(3)]
    for j,k in combinations(range(4),2):
        path = [(j,1),(k,1),(j,-1),(k,-1)]
        leaves = [leaf(x,path[l:]+path[:l]) for l in range(4)]
        Xf = [72*(1-Q(w,625)) for w,*v in leaves]
        E += Xf[0]/72
        weights.extend(Xf)
        col = [Q(sum(p[l] for p in leaves),1250) for l in (1,2,3)]
        test('plane',36*sum(t*t for t in col)<=sum(Xf))
        for l in range(3):
            rows[l] += col[l]*G[j]*G[k]
    for mu in range(4):
        row = 3*Matrix.hstack(*(M*G[mu] for M in rows))
        R[x,mu] = row
        for j in range(4):
            z = sq(row[j,:])
            test('site',z<=Q(3,2)*sum(weights)<=36*max(weights))
            for t in (0,z,2*z,500):
                test('tail',z*z*(1 if z>=t else 0)<=36**2*sum(f*f for f in weights if 36*f>=t))
for mu,j in product(range(4),repeat=2):
    test('global',sum(sq(R[x,mu][j,:]) for x in range(16))<=48*9*E)
test('energy',sum(sq(r) for r in R.values())>0 and E>0)

# Direct Pfaffians, with the original increasing-coordinate orientation.
def pf(B):
    if not B.rows:
        return 1
    return expand(sum((-1)**(j+1)*B[0,j]*pf(B.extract(L,L))
                      for j in range(1,B.rows) if B[0,j]
                      for L in [[k for k in range(1,B.rows) if k!=j]]))

def block(r):
    if r is None:
        return zeros(4),Q(0)
    v = Q(1,1+sum(t*t for t in r))
    return v*(eye(4)+H*sum((s*G[j] for j,s in enumerate(r)),zeros(4))),v

m = Q(1,5)
rays = [(8,0,0),(2,2,4),(1,0,0),(0,2,0),(0,0,1),(0,0,0)]
O = Matrix([[3,-4],[4,3]])/5
W = kron(O,eye(4))
J = kron(eye(2),C)
for pair in product([None]+rays[:4],repeat=2):
    blocks,v = zip(*(block(t) for t in pair))
    D = clean(W*diag(*blocks)*W.T)
    B = J*D
    test('skew',B.T == -B)
    marks = [(1-v[j])*v[1-j] for j in range(2)]
    p0 = pf(B)
    for z in (0,m,Q(1,2),1):
        test('Pfaffian',pf(J*(D+z*(eye(8)-D)))==prod(a+z*z*(1-a) for a in v))
    if p0:
        cov = clean(-B.inv())
    for i,j in combinations(range(8),2):
        L = [k for k in range(8) if k not in (i,j)]
        val = (-1)**(i+j-1)*pf(B.extract(L,L))
        test('ordered pair' if p0 else 'null pair',val==(p0*cov[i,j] if p0 else 0))
    if v.count(0)==1:
        test('four slots',pf(B[4:,4:])!=0 and sum(marks)>0)
    if v.count(0)==2:
        test('eight slots',B==zeros(8) and sum(marks)==0)
    Dm = D+m*(eye(8)-D)
    U = Dm.inv()
    Am = clean((U-U.H)/(2*(1-m)))
    Bmi = (Dm.H*Dm).inv()
    test('rational',Am==clean((eye(8)-D)*D.H*Bmi) and sq(Am)<=expand(Bmi.trace()))
    d = [a/(a+m*m*(1-a)) for a in v]
    for a,t in zip(v,d):
        for k in (1,3,8):
            diff = max(abs(t**k-(1 if a>m*m else 0)),
                       abs((1-t)**k-(0 if a>m*m else 1)))
            if a:
                scale = k/m**2 if a<=m*m else k*m**2/a**2
                test('powers',(1-a)*diff<=a*scale)
            else:
                test('zero powers',diff==0)
    low = sum(w for w,a in zip(marks,v) if 0<a<=m*m)
    forced = sum(w for w,a in zip(marks,v) if not a)
    test('probe',p0*sq(Am)==4*sum(w*t*t for w,t in zip(marks,d)))
    if p0:
        A = clean(D.inv()-eye(8))
        P = W*diag(*(eye(4) if a<=m*m else zeros(4) for a in v))*W.T
        test('exact split',clean(A-Am-A*m*m*(eye(8)-D.H*D)*Bmi)==zeros(8))
    test('strict low',(p0*sq(P*A) if p0 else 0)==4*low)
    test('failure',(p0*sq(A-Am) if p0 else 0)==
         4*(sum(w*(1-t)**2 for w,t in zip(marks,d))-forced))

# Two temporal sites, three colors, two copies labeled by sites.
S = -I*Y
T = kron(S,eye(12))
U = kron(S,X,eye(12))
L = Matrix([[0,1,0],[0,0,1],[1,0,0]])
f = Matrix.hstack(3*L,4*eye(3))/5
g = Matrix.hstack(4*L.T,3*L)/5
swap = kron(X,eye(3))
F = kron(diag(f,g),eye(4))
Ft = kron(diag(g*swap,f*swap),eye(4))
Af = -kron(S,eye(6),G[3])
Ap = F*Af*F.T
Qy = (3*eye(3)+4*L)/7
test('path convexity',L.T*L==eye(3) and Qy.T*Qy!=eye(3)
     and eye(3)-Qy.T*Qy==Q(12,49)*(eye(3)-L).T*(eye(3)-L))
test('copy map',F*F.T==eye(24) and Ft==T*F*U.T and T**2==-eye(24))
test('free seam',Af*U==U*Af and (eye(48)-Af)*(eye(48)+Af)==2*eye(48))
test('comparison',Ft*Af*Ft.T==T*Ap*T.T and Ap[:12,12:]!=zeros(12))

W = kron(O,eye(12))
blocks,v = zip(*(block(t) for t in rays))
D = clean(W*diag(*blocks)*W.T)
A = clean(D.inv()-eye(24))
P = W*diag(*(eye(4) if t<=m*m else zeros(4) for t in v))*W.T
test('low space',P*P==P and P.trace()==8 and P[:12,12:]!=zeros(12))
test('circle',clean(D.H*D-(D+D.H)/2)==zeros(24))
test('low odds',sq(P*A)==4*(64+24))
test('restore',clean((eye(24)-P)*A-Ap-((eye(24)-P)*D.inv()-F*(Af+eye(48))*F.T))==P)
Dm = (1-m)*D+m*eye(24)
Am = clean((Dm.inv()-Dm.H.inv())/(2*(1-m)))
for k,a in enumerate(v):
    e = W[:,4*k:4*k+4]
    test('spectral',clean((D.H*D)*e)==a*e)
    test('bands',sq(Am*e)*m**2<=4 and sq((A-Am)*e)*a**3<=4*m**4)

def site(x):
    return slice(12*x,12*x+12)

def row(x,s,h):
    return R[(x-s)%2,1+h][(x+2*h)%4,:]

M = max(sum(sq(row(x,s,h))**2 for s in range(2))/2
        for x,h in product(range(2),repeat=2))
def mean_sq_leq(p,q,b):
    r = 4*b-p-q
    return r>=0 and r*r>=4*p*q

for l,B in enumerate([P*A,(eye(24)-P)*A-Ap,Am-Ap]):
    upper = zeros(2)
    vals = []
    for x,y in product(range(2),repeat=2):
        norms = []
        mixed = 0
        pq = []
        for s in range(2):
            Zs = T**s
            V = clean(Zs*B*Zs.T)
            E0 = Zs*P*Zs.T
            a,b = row(x,s,0),row(y,s,1)
            Hxy = V[site(x),site(y)]
            pq.append(sq(a*Hxy*kron(eye(3),-C)*b.T))
            norms.append(sq(Hxy))
            mixed += sq(a)*sq(b)*E0[site(x),site(x)].trace()/2
        vals.extend(pq)
        upper[x,y] = M*sum(norms)/2
        test('endpoint',mean_sq_leq(*pq,upper[x,y]))
        if l==0:
            test('low endpoint',mean_sq_leq(*pq,mixed*sq(B)/2))
    test('nontrivial',sum(vals)>0)
    for x in range(2):
        test('row and column',sum(upper[x,:])==sum(upper[:,x])==M*sq(B)/2)
print(dict(count))
print(sum(count.values()),'independent exact checks passed')
```

```text
{'Clifford': 16, 'charge': 16, 'oriented leaf': 384, 'plane': 96, 'site': 256, 'tail': 1024, 'global': 16, 'energy': 1, 'skew': 25, 'Pfaffian': 100, 'null pair': 252, 'eight slots': 1, 'rational': 25, 'zero powers': 30, 'probe': 25, 'strict low': 25, 'failure': 25, 'four slots': 8, 'powers': 120, 'ordered pair': 448, 'exact split': 16, 'path convexity': 1, 'copy map': 1, 'free seam': 1, 'comparison': 1, 'low space': 1, 'circle': 1, 'low odds': 1, 'restore': 1, 'spectral': 6, 'bands': 6, 'endpoint': 12, 'low endpoint': 4, 'nontrivial': 3, 'row and column': 6}
2954 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
