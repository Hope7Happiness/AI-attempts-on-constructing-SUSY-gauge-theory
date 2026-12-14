# Independent technical review of the translated overlap spectrum and missing terminal marks

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(6) and the corrected checker.** I found no blocking defect. The improved spectral estimate uses the mean over translated original grids on a common event. The fixed-origin version follows in expectation in the translation-invariant laws. The conditional deletion bound is used on the common event at positive coefficient weight. The results leave the absolute terminal normalization open.

I authored neither reviewed file and contributed no part of the present proof. I authored the geometric transport input for the rectangle range, contributed the loss observation credited in local spectral law §3, and previously reviewed rectangle moments, binary averages, the fourth moment, momentum trace, absolute terminal counts, exterior marks and mark covariance. I checked the new translation, spectral and conditioning arguments independently.

## Immutable inputs

The reviewed commit adds exactly the first two files. All project paths are relative to `n1/research/overlap_adjoint_20261205`. The remaining project files agree with the sole parent and input main. SHA-256 uses raw Git payloads without headers. I read the [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) source copies `work/oe_Overlap.lean` and `work/we_Gap.lean`, corresponding to the last two rows. I computed both hashes from each copy and matched the Git identifiers to the project manifest. The full-operator audit supplies the adjoint temporal seam. I used no remote retrieval or Lean build.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `6fd28f3af25777c433c325f7bbaa1538a0fc91b9` | `757db6bdd56353d786b89c8bc3a8e07c3eb36ba3` | `8373b1b96c9125134bdd79b08d973b4b561a1062b11d8a92333324c462a3b342` | `97d6251284a75b4700925d31cd56787dab7623e6a5dc4a0be22aa027f21b51ec` |
| Sole parent | `6ac589a683ddd890b3ea77659c37a3417ed16230` | `98624273ae704616bb7f8a4f8af7609a3ad59378` | `ff1e62a97ae74f559bfde513e190e7c9d4b820cef9b81aaf9d66197bf307844d` | `1ae732f3f064a359157a864c30ce575695238e0def220fe3a0b41677c03d0daa` |
| Reviewed | `abbba740f07878efea32f967feb8e2288b077fb0` | `a2beb29668c7381f58cc38228bca8f2c803810a4` | `ff006da01ced2ac0ca2b764b7ef9ab0a7aa51d9f6e995267f01bf2d07ef9f2a2` | `f6fbfef74cff57d9a09dacf4ec1e38a9af869f34c9dd8e717669bb4ff1fcc0ed` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_translated_spectrum_dec14.md` | `0ec961909caaebe438388e53ada4805f15831c3c` | `7773e12f218c0d5f6dc20b76fa00f060bcef422dd5fd8d349acf19b49bce65e1` |
| `check_overlap_translated_spectrum_dec14.py` | `13429372e775fe02b06d628139d8abac53ce371d` | `5ab4fddc3f90db2f8dc9290fcc94f125b0716df13d645ee118f8001dc61fe84c` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_high_row_trace_dec13.md` | `01acb663e0ebae9e9586416a7209c520889d170a` | `5029aee4d32c9dfa37639578658eb0fcf571fa8d342997bf750e38722fb10565` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `two_sided_low_mode_count.md` | `d99972aa42c991a3c4990bc64b7ed5df99848bba` | `f982e1cfdb4a1f41908a8259c8fd010016ef997acee9e0c4724192a49ddc96fc` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `overlap_absolute_counts_dec13.md` | `2814d09204ee2e969a8bedd9978b0345f462bcb8` | `6722b69e19f37fb70bf2ab46fb4d6985c033cf3ef3d1176d8542081412d7a4d6` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## Translated paths and the seam in (3)

Keep the positive-exponent half overlap $D$, periodic gauge and spatial spin, antiperiodic time, the smooth gauge collar and $\beta/\log N$ in a compact positive interval. Here $N=32b$, $b=3^i$, $V=N^4$. For ternary width $a\le b$ the repeated grid $Q_{a,x}$ at fine origin $x$ has rank $r=12(N/a)^4$. Exact blocking §3 gives one coefficient $a^{-2}$ per fine site, multiplying the original ordered transport into the cell root. In $Y_x=(a^2/\sqrt{12})Q_{a,x}^T$ the occupied block at each site is therefore a signed orthogonal matrix divided by $\sqrt{12}$. The color resolution $F$ tensored with spin satisfies $FF^\dagger=1$, so $W_x=F^\dagger Y_x$ has the same site Hilbert–Schmidt norm one even when $F$ is rectangular.

Use $\|\cdot\|_2^2$ for the mean square over origins and sites. At fixed site $y$, every offset of $y$ inside the cell arises from exactly $(N/a)^4$ origins. Thus after fixing the offset, $y$ is uniform. For a shift of length $1\le l<a$ on axis $i$, the fraction leaving the cell is $l/a$. For a smallest common ternary parent of side $d=3,\ldots,a$ along powers of three, the exact fraction is

$$
\min(1,3l/d)-\min(1,l/d)\le3l/d.
$$

The first term counts crossings of a child boundary and the second removes crossings of the parent boundary. In the same parent the paths from the cell root to its root are identical. Upon transposition this common prefix multiplies both occupied blocks on the right. Orthogonality removes it from the squared difference even for noncommuting links. Each remaining path has length at most $4(d-1)$. For a lifted time coordinate $y_4$ the ratio of endpoint signs across the joining segment is

$$
(-1)^{\lfloor(y_4+l\mathbf1_{\{i=4\}})/N\rfloor-\lfloor y_4/N\rfloor}.
$$

This is exactly the sign of the free shift $S_i^l$. A lift of the parent exists since $d<N$, so the path comparison adds no winding sign.

For a bond from $y$ to $y'$ with color transport $O(y,y')$ into $y$, the outgoing difference is $F(y')^\dagger O(y,y')^\dagger-F(y)^\dagger$. Its squared Hilbert–Schmidt site mean is at most $Cu_0^2$ by color resolution (1), where $u_0=\sqrt{\log\beta/\beta}$. At a fixed offset each hop is at a fixed translate of $y$. Telescoping and the triangle inequality in the site mean give root mean square at most $Cdu_0$ on the two paths together. The endpoint bound is two. Consequently

$$
\begin{aligned}
\|(S_i^l-1)W\|_2^2
&\le4l/a+Cl\sum_{\substack{3\le d\le a\\\mathrm{ternary\ sides}}}
                 \min(d^{-1},du_0^2),\\
\sum_{\substack{d\le1/u_0\\\mathrm{ternary\ sides}}}du_0^2
&\le3u_0/2,\qquad
\sum_{\substack{d>1/u_0\\\mathrm{ternary\ sides}}}d^{-1}\le3u_0/2 .
\end{aligned}
$$

For $l\ge a$ use the bound four. This proves (3) with $\rho=u_0+1/a$, including $a=1$. The shared rectangle event supplies both the hopping and fourth-moment estimates, with no probability cost per width or origin.

## Smoothing, physical energy and (1)

For $\rho<t\le1$ take $L=\lceil1/t\rceil$. Then $1/t\le L\le2/t<N/4$ eventually. The four commuting free averages defining $W'$ are contractions and preserve the site norm bound. Telescoping their product, using Jensen and canceling adjacent shifts gives

$$
\begin{aligned}
\|W-W'\|_2^2
 &\le\frac4L\sum_{i\ \mathrm{axes}}\sum_{\substack{0\le h<L\\\mathrm{shifts}}}
       \|(S_i^h-1)W\|_2^2\le CL\rho,\\
\|(S_i-1)W'\|_2^2&\le L^{-2}\|(S_i^L-1)W\|_2^2\le C\rho/L.
\end{aligned}
$$

For $Z=FW'$ use $Y=FW$ and the physical forward shift $T_i$. At a bond the commutator between the two spaces multiplies $W'$ at the neighbor by the signed hopping error. The site norm bound gives

$$
\begin{aligned}
\|Y-Z\|_2^2&\le\|W-W'\|_2^2,\\
(T_i-1)Z&=F(S_i-1)W'+(T_iF-FS_i)W',\\
\|(T_i-1)Z\|_2^2&\le C(\rho/L+u_0^2).
\end{aligned}
$$

This proves (4). The cancellation takes place entirely on the free copies.

In `Gap.lean` lines 21–51 the spin involution $\gamma_i$ commutes with the shift, and the directional increment of $H_0+1$ is

$$
\frac{1+\gamma_i}{2}(1-T_i^\dagger)
+\frac{1-\gamma_i}{2}(1-T_i).
$$

The increment and its adjoint have identical squared norm on a spinor $v$, equal to $\|(1-T_i)v\|^2$ by the complementary projections and unitarity. Each increment equals one minus a unitary. Thus $\|H_0\|\le3+4=7$, also giving the paper’s bound nine. The collar gap and `Overlap.lean` lines 14–63 imply $H_0=(2D-1)|H_0|$ with $2D-1$ unitary. In fact $H=\mathrm{chir}\,H_0$ has $H^2=H_0^\dagger H_0$ and $\mathrm{chir}\,\operatorname{sign}H=H_0|H_0|^{-1}$. Therefore

$$
\begin{aligned}
(|H_0|-1)v&=(|H_0|+1)^{-1}[H_0^\dagger(H_0+1)-(H_0^\dagger+1)]v,\\
2Dv&=(1+H_0)v+(2D-1)(1-|H_0|)v,\\
2\|Dv\|&\le9\sum_{i\ \mathrm{axes}}\|(1-T_i)v\|.
\end{aligned}
$$

The squared estimate is $\|Dv\|^2\le81\sum_{i\ \mathrm{axes}}\|(1-T_i)v\|^2$. For $\Pi_t=\mathbf1_{[0,t]}(|D|)$ and $\overline P_a$ the origin mean of $P_{a,x}=Q_{a,x}^TQ_{a,x}$, the normalization $a^4/(12V)=1/r$ gives

$$
\begin{aligned}
r^{-1}\operatorname{Tr}[\overline P_a(1-\Pi_t)]
&=\|(1-\Pi_t)Y\|_2^2\\
&\le2\|Y-Z\|_2^2+2t^{-2}\|DZ\|_2^2\\
&\le C[L\rho+t^{-2}(\rho/L+u_0^2)]\le C'\rho/t .
\end{aligned}
$$

Here $u_0^2\le\rho t$. For $t\le\rho$ the trace fraction is at most one. This proves (1) with zero modes retained. In each translation-invariant field law, signed covariance gives equality of the expected fixed-origin trace and the expected mean trace. The exceptional probability $\exp(-V\beta^{-1-1/440})$ is absorbed since $\min(1,\rho/t)\ge u_0$ eventually. The massless top at a specified origin has only the stated common-event guarantee for the mean.

## Fractional rank in (2)

Take $t=\min(1,C_1\rho)$ with $C_1$ at least twice the constant in (1). If the minimum is one, $\Pi_1=1$. Otherwise (1) captures at least half the trace. All rank inverse §4 gives

$$
0<\operatorname{rank}\Pi_t\le CV(t^4+u_0^4)\le C'V\rho^4 .
$$

For the leading eigenvalue sum $\operatorname{Tr}_K$ with fractional last weight, the positive contraction $\min(1,K/\operatorname{rank}\Pi_t)\Pi_t$ has trace at most $K$. It gives directly

$$
\frac{\operatorname{Tr}_K\overline P_a}{r}
\ge \frac12\min(1,K/\operatorname{rank}\Pi_t).
$$

This proves (2) for all real $0<K\le12V$. At $a=b=N/32$ one has $\rho\le2u_0$ eventually. Hence $K=V/\beta^2$ captures at least $c/(\log\beta)^2$, and $K=C V(\log\beta/\beta)^2$ captures at least half for sufficiently large fixed $C$. The first lower bound survives integration with the event probability. Since $\beta^{1/220}/(\log\beta)^2\to\infty$, the earlier $C_\epsilon\beta^{-1/220}$ bound cannot persist there. This is consistent with $V/\beta^2>N^{4-\epsilon}$ eventually for every fixed $\epsilon>0$.

## Diagonal and conditional missing marks in (5)–(6)

At $a=b$ let $R=r/2$ and $m=x_b t$ with $x_b=2/(b+1)$ and $0<m\le1$. The two-mass polynomial has nonnegative coefficients for terminal degree $A\le R$ and even total degree $S$. Write $v_i$ for squared singular values once per quartet and $\Pi_i$ for their four-dimensional projections. The diagonal field density relative to the smooth collar is $\prod_i[v_i+m^2(1-v_i)]/Z_m$, where $Z_m$ integrates the numerator. Conditioning on $S=2j$ selects the coefficient $p_{2j}$ of the numerator and its integral in the denominator because the common factor $m^{2j}$ cancels. Both field laws are translation invariant.

For the diagonal law let $q_i=m^2(1-v_i)/(v_i+m^2(1-v_i))$. For the conditional law let $q_i$ be the inclusion probability among $j$ selected quartets at this field. By the terminal mass derivative in exterior marks (7)–(8), the fieldwise mean of $A$ under the respective law is

$$
\frac12\operatorname{Tr}\left(P_{b,0}
          \sum_{i\ \mathrm{quartets}}q_i\Pi_i\right).
$$

Indeed the degree-$2j$ coefficient of the product times $q_i$ in the diagonal expression selects exactly the terms marking $i$. Divide by $R$ to get the trace fraction with divisor $r$. Equal spectral values have equal probabilities, so the summed matrix is covariant without a choice among degenerate eigenvectors. This justifies replacing $P_{b,0}$ by $\overline P_b$ after integration. No invariance conditional on $A$ enters.

For (6), stay on the common event at positive $p_{2j}$. At most $CVu_0^4\le j/2$ quartets have $v_i\le u_0^2$. Above this threshold the all-rank count gives

$$
\sum_{\substack{i\ \mathrm{quartets}\\v_i>u_0^2}}\frac{1-v_i}{v_i}
\le C V\sum_{\substack{h=u_0,2u_0,\ldots\\ h<1,\ \mathrm{dyadic\ bands}}}h^2
\le C'V .
$$

Fix $i$ and let $B_k$ sum size-$k$ weights on all other labels. Deleting one high label from a size-$j$ set counts that term at least $j/2$ times. Inserting a high label back multiplies a predecessor by its odds. Thus $(j/2)B_j\le C'V B_{j-1}$. For $0<v_i<1$ the denominator below is positive, which by the deletion estimate also forces $B_{j-1}>0$. Therefore

$$
q_i=\frac{(1-v_i)B_{j-1}}{(1-v_i)B_{j-1}+v_i B_j}
\ge\frac{j(1-v_i)}{j(1-v_i)+CVv_i}.
$$

The endpoints $v_i=0,1$ give forced inclusion and exclusion. No step divides by the massless vacuum. This is a good-event bound in the conditional argument.

Use $z=m$ on the diagonal and $z=\sqrt{j/V}$ conditionally. Both bounds have the form $q_i\ge z^2(1-v_i)/(z^2(1-v_i)+Cv_i)$, with $C=1$ on the diagonal. Conditionally $j\le3V$, so choose $C\ge3$. The denominator is then at least $z^2$. Hence $1-q_i\le C\min(1,v_i/z^2)$. The scalar identity $\min(1,v_i/z^2)=2z^{-2}\int_0^z h\mathbf1_{\{h<\sqrt{v_i}\}}\,dh$ gives by (1)

$$
\frac2{rz^2}\int_0^z h\operatorname{Tr}[\overline P_b(1-\Pi_h)]\,dh
\le C\min(1,u_0/z).
$$

The tail vanishes for $h>1$. In the other direction choose $h=C_2u_0$ to capture half the trace, with $h^2\le1/2$ eventually. On that band $q_i\ge z^2/(z^2+2Ch^2)$. This gives the presence fraction at least $c z^2/(z^2+u_0^2)$ after integration. The good event has probability at least one half eventually. Its complement adds at most the exponentially small failure probability to the deficit, uniformly since $z\le\sqrt3$.

This proves both lines of (5)–(6). As $A$ is integer and $R=6\cdot32^4$ is fixed, $\mathbf1_{\{A<R\}}\le R-A$ gives the two high-probability conclusions. For $j\le N^{4-\epsilon}/4$ the bound in absolute counts (1) applies at $S=2j$ and $\mathbf1_{\{A>0\}}\le A$. This range lies below $C_0Vu_0^4$ eventually. The physical terminal choice $m=x_b$ has $x_b/u_0\to0$, so the diagonal saturation implication does not apply there.

## Reproduction

Run from the project repository with Python 3.13.2. Strict KaTeX 0.16.21 parsed 16 displayed and 144 inline formulas in the manuscript. The author disclosed a precommit draft testing physical masses through $10/6$. I inspected the committed guard `if z <= 6`. It restricts the physical test to $z/6\le1$ and retains the larger values only for the tail integral. The distinction matters. For example at $v_i=1$, $m=10/6$ gives $1-q_i=1>v_i/m^2=9/25$, outside the range of the unit-constant physical estimate.

```sh
rev=abbba740f07878efea32f967feb8e2288b077fb0
sub=n1/research/overlap_adjoint_20261205
base=6fd28f3af25777c433c325f7bbaa1538a0fc91b9
git show -s --format='%H %T %P' "$rev" "$rev^" "$base"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_translated_spectrum_dec14.md check_overlap_translated_spectrum_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_translated_spectrum_dec14.py" | python3 -I -B -
```

```text
abbba740f07878efea32f967feb8e2288b077fb0 a2beb29668c7381f58cc38228bca8f2c803810a4 6ac589a683ddd890b3ea77659c37a3417ed16230
6ac589a683ddd890b3ea77659c37a3417ed16230 98624273ae704616bb7f8a4f8af7609a3ad59378 6fd28f3af25777c433c325f7bbaa1538a0fc91b9
6fd28f3af25777c433c325f7bbaa1538a0fc91b9 757db6bdd56353d786b89c8bc3a8e07c3eb36ba3 24b09ec0a21a1b1775dd57cdc3cb8a5342f88762 3fafe84030406dc7b500f488c66e3d4e70acbee4
A n1/research/overlap_adjoint_20261205/check_overlap_translated_spectrum_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_translated_spectrum_dec14.md
0ec961909caaebe438388e53ada4805f15831c3c
7773e12f218c0d5f6dc20b76fa00f060bcef422dd5fd8d349acf19b49bce65e1  -
13429372e775fe02b06d628139d8abac53ce371d
5ab4fddc3f90db2f8dc9290fcc94f125b0716df13d645ee118f8001dc61fe84c  -
{'parent': 33033, 'outer': 363, 'fraction': 1641, 'geometric': 1995, 'noncommuting': 1, 'telescope': 15552, 'endpoint': 15552, 'seam': 9072, 'prefix': 2268, 'box': 1484, 'Jensen': 1484, 'rank': 1484, 'tail': 70, 'missing': 42, 'presence': 30, 'deletion': 17885, 'conditional': 15617, 'forced': 3158}
120731 exact checks passed
```

## Independent exact diagnostic

Run with `python3 -I -B -`, NumPy 2.2.6 and SymPy 1.14.0. I use integer matrices for two real color copies with $5F$ integral, noncommuting links depending only on site parity, and all $9^4$ offsets at $N=288$. Both parities are sampled exactly and lifted roots cross the temporal cut. The grid and four-axis averaging test uses a smaller $6^4$ thermal torus. Spin copies cancel in the squared norm comparisons. Integer entries in the box sums are bounded by $4\cdot3^4$ before multiplication by the color frame, well within signed 64-bit arithmetic. The Wilson checks use rational commuting phases.

For the mark test the six squared singular values are `raw` entries divided by ten. Each quartet has two copies of a conjugate pair $v_i\pm i\sqrt{v_i(1-v_i)}$. Spin-trivial mixing by the real terminal projection leaves the normalized mass polynomial equal to the squared modulus of the determinant on one copy. The test computes this bivariate determinant, compares all supported count derivatives with direct subset weights, and checks the probability of a missing mark. Signed cyclic translations give an exact rational spectrum of the averaged projections in these examples. The finite models test algebraic steps. They impose no gauge realization and supply no probabilistic estimate for the original collar.

```python
from collections import Counter
from itertools import combinations,product
from math import prod,isqrt
import numpy as np
from sympy import I,Matrix,Poly,Rational as F,diag,eye,symbols

checks = Counter()
def test(key,ok):
    if not ok:
        raise AssertionError(key)
    checks[key] += 1

# Integer numerators. O maps neighbor into base, F is scaled by five.
E = np.eye(3,dtype=np.int64)
A = np.array([[0,-1,0],[1,0,0],[0,0,1]],dtype=np.int64)
B = np.array([[1,0,0],[0,0,-1],[0,1,0]],dtype=np.int64)
O = np.array([[A,B,A@B,B@A],[E,A.T,B.T,A]])
frame = np.array([np.hstack((3*A,4*B)),np.hstack((3*B.T,4*A.T))])
def tr(X):
    return X.swapaxes(-1,-2)
def sq(X):
    return (X*X).sum(axis=(-2,-1))
def total(X):
    return int(sq(X).sum())
test('coisometry',np.all(frame@tr(frame)==25*E))
test('transport',np.all(O@tr(O)==E) and np.any(A@B!=B@A))

def walk(root,offset,steps):
    # Each row is one lifted path. Color depends only on site parity.
    y = root.copy()
    U = np.tile(E,(len(y),1,1))
    cost = np.zeros(len(y),dtype=np.int64)
    for h in steps:
        for i in range(4):
            for k in range(2*h):
                active = (offset[:,i]//h%3)*h>k
                p = y[active].sum(axis=1)%2
                L = O[p,i]
                cost[active] += sq(L@frame[1-p]-frame[p])
                U[active] = tr(L)@U[active]
                y[active,i] += 1
    test('endpoint',np.array_equal(y,root+offset))
    return U,cost

def paths():
    # All offsets at N=288, both color parities, time on the last axis.
    a,N = 9,288
    offsets = np.indices((a,)*4).reshape(4,-1).T
    edge = max(total(O[:,i]@frame[::-1]-frame) for i in range(4))
    accum = Counter()
    for p in range(2):
        base = np.tile([N-6+p,N-4,N-2,N-5],(a**4,1))
        y = base+offsets
        U,c = walk(base,offsets,(3,1))
        V,d = walk(y-offsets%3,offsets%3,(1,))
        R = tr(frame[y.sum(axis=1)%2])
        sign = 1-2*(y[:,3]//N)
        signed = (R@U)*sign[:,None,None]
        test('site mass',np.all(sq(signed)==75))
        for i,l in product(range(4),range(1,a)):
            start = np.flatnonzero(offsets[:,i]+l<a)
            end = start+l*a**(3-i)
            seam = 1-2*((y[start,3]%N+l*(i==3))//N)
            loss = sq(signed[start]-signed[end]*seam[:,None,None])
            test('seam',np.array_equal(loss,sq(R[start]@U[start]-R[end]@U[end])))
            same = offsets[start,i]//3==offsets[end,i]//3
            test('prefix',np.array_equal(loss[same],
                 sq(R[start[same]]@V[start[same]]-R[end[same]]@V[end[same]])))
            test('offset fractions',len(start)==(a-l)*a**3 and
                 same.sum()==max(0,3-l)*a**4//3)
            length = offsets[start]+offsets[end]
            length[same] = offsets[start[same]]%3+offsets[end[same]]%3
            cost = np.where(same,d[start]+d[end],c[start]+c[end])
            test('path loss',np.all(loss<=length.sum(axis=1)*cost))
            accum[i,l] += int(loss.sum())+150*l*a**3
    for (i,l),loss in accum.items():
        near = max(0,3-l)*a**4//3
        far = (a-l)*a**3-near
        cap = sum(k*min(600,(8*h)**2*edge) for k,h in ((near,3),(far,9)))
        test('translated energy',loss<=300*l*a**3+cap)
paths()

def boxes():
    # Full grid, spin multiplicity suppressed, on a small thermal torus.
    n = 6
    y = np.indices((n,)*4).reshape(4,-1).T
    p = y.sum(axis=1)%2
    offset = (y-2)%3
    U,c = walk(y-offset,offset,(1,))
    sign = 1-2*((y[:,3]-offset[:,3])<0)
    slots = ((y-2)%n//3)@np.array([8,4,2,1])
    Y = np.zeros((n**4,3,48),dtype=np.int64)
    Y.reshape(n**4,3,16,3)[np.arange(n**4),:,slots,:] = U*sign[:,None,None]
    test('grid',np.all(Y.reshape(-1,48).T@Y.reshape(-1,48)==81*np.eye(48,dtype=np.int64)))
    W = tr(frame[p])@Y
    test('copy lift',np.array_equal(frame[p]@W,25*Y))
    def shift(X,i,l):
        target = y.copy()
        target[:,i] += l
        ix = np.ravel_multi_index((target%n).T,(n,)*4)
        return X[ix]*(1-2*(target[:,3]//n))[:,None,None]
    for L in (1,2,3):
        H = L**4
        Wp = W
        for i in range(4):
            Wp = sum(shift(Wp,i,h) for h in range(L))
        Z = frame[p]@Wp
        test('box',np.all(sq(Wp)<=75*H*H) and total(25*H*Y-Z)<=25*total(H*W-Wp))
        test('smoothing',total(H*W-Wp)<=4*L**7*sum(total(shift(W,i,h)-W)
                            for i,h in product(range(4),range(L))))
        for i in range(4):
            grad = shift(Wp,i,1)-Wp
            test('derivative',total(grad)<=L**6*total(shift(W,i,L)-W))
            error = O[p,i]@frame[1-p]-frame[p]
            physical = O[p,i]@shift(Z,i,1)-Z
            test('product rule',np.array_equal(physical,frame[p]@grad+error@shift(Wp,i,1)))
            test('physical energy',total(physical)<=50*total(grad)+150*H*H*total(error))
boxes()

# Four freely commuting phases in the Wilson symbol.
for p in product((0,F(1,128),F(1,16),1,2),repeat=4):
    cos = [F(1-t*t,1+t*t) for t in p]
    sine = [F(2*t,1+t*t) for t in p]
    lap = sum(1-x for x in cos)
    re = lap-1
    square = re**2+sum(y*y for y in sine)
    test('Wilson energy',1<=square<=49 and (re+1)**2+sum(y*y for y in sine)<=8*lap)
    # Square the polar bound only after fixing signs.
    if 324*lap<1:
        test('polar low',re<=0 and re**2>=square*(1-324*lap)**2)
    else:
        test('polar',re<=0 or re**2<=square*(324*lap-1)**2)

# A bivariate determinant for six quartets with a mixing terminal projector.
M,V = 6,2
x,y = symbols('x y',real=True)
J = Matrix(M,M,lambda i,k: (-1 if i==0 else 1) if i==(k+1)%M else 0)
def projector(cols):
    X = Matrix.hstack(*(Matrix(c) for c in cols))
    return X*(X.T*X).inv()*X.T

def polynomial(v,P):
    D = diag(*(F(t,10)+I*F(isqrt(t*(10-t)),10) for t in v))
    W = y*eye(M)+(x-y)*P
    g = (D+(eye(M)-D)*W).det(method='domain-ge')
    coeff = Poly(g*g.conjugate(),x,y).as_dict()
    test('full polynomial',all(i+j<=2*M and i<=2*P.trace() and (i+j)%2==0
                               and c>0 for (i,j),c in coeff.items()))
    return coeff

def fractions(v,P,coeff):
    R = 2*P.trace()
    def moment(table,q):
        mass = sum(table.values())
        value = sum(i*c for (i,k),c in table.items())/mass
        trace = sum(q[i]*P[i,i] for i in range(M))/P.trace()
        test('mark derivative',value==R*trace)
        missing = sum(c for (i,k),c in table.items() if i<R)/mass
        test('missing',0<=missing<=R-value)
        return trace
    def spectral(q,z2,C,t):
        test('deficit',all(1-a<=C*min(1,b/z2) for a,b in zip(q,v)))
        cuts = sorted({0,z2,*[b for b in v if b<z2]})
        integral = sum((y-x)*sum(P[i,i] for i,b in enumerate(v) if b>x)
                       for x,y in zip(cuts,cuts[1:]))/z2/P.trace()
        test('tail integral',1-t<=C*integral and
             integral==sum(P[i,i]*min(1,b/z2) for i,b in enumerate(v))/P.trace())
        for cutoff in (F(1,5),F(1,2)):
            part = sum(P[i,i] for i,b in enumerate(v) if b<=cutoff)/P.trace()
            test('presence',t>=part*z2/(z2+2*C*cutoff))
    for m in (F(1,11),F(2,3),F(1)):
        q = [m*m*(1-b)/(b+m*m*(1-b)) for b in v]
        tab = {(i,k):c*m**(i+k) for (i,k),c in coeff.items()}
        test('diagonal',sum(tab.values())==prod(b+m*m*(1-b) for b in v))
        spectral(q,m*m,1,moment(tab,q))
    for j in range(1,M+1):
        choices = {S:prod(1-b if i in S else b for i,b in enumerate(v))
                   for S in combinations(range(M),j)}
        mass = sum(choices.values())
        tab = {(i,k):c for (i,k),c in coeff.items() if i+k==2*j}
        test('conditional mass',sum(tab.values())==mass)
        if not mass:
            continue
        q = [sum(c for S,c in choices.items() if i in S)/mass for i in range(M)]
        test('forced',all((a==1 if b==0 else a==0 if b==1 else 0<=a<=1)
                          for a,b in zip(q,v)))
        t = moment(tab,q)
        if 2*sum(1 for b in v if b<=F(1,5))<=j:
            C = max(F(3),F(2,V)*sum((1-b)/b for b in v if b>F(1,5)))
            test('conditional lower',all(a*(j*(1-b)+C*V*b)>=j*(1-b)
                                        for a,b in zip(q,v)))
            spectral(q,F(j,V),C,t)

for cols in ([[1,0,2,0,3,0]],[[2,0,-1,0,3,0],[0,2,0,1,0,2]]):
    P = projector(cols)
    orbit = [J**k*P*(J.T)**k for k in range(M)]
    avg = sum(orbit,P*0)/M
    vals = sorted([v for v,n in avg.eigenvals().items() for _ in range(n)],reverse=True)
    test('rank trace',all(t.is_Rational and 0<=t<=1 for t in vals)
         and sum(vals)==P.trace() and J**M==-eye(M))
    for raw in ((0,1,2,5,8,9),(5,0,8,8,5,10),(2,5,1,5,2,1),
                (0,0,8,5,10,10),(1,2,2,2,1,2),(10,9,8,5,8,9)):
        v = [F(t,10) for t in raw]
        test('mixing',P*diag(*v)!=diag(*v)*P)
        for cutoff in sorted(set(v)):
            band = [i for i,b in enumerate(v) if b<=cutoff]
            captured = sum(avg[i,i] for i in band)
            if 2*captured<P.trace():
                continue
            for h in range(1,3*M+1):
                K = F(h,3)
                top = sum(vals[:h//3])+(F(h%3,3)*vals[h//3] if h<3*M else 0)
                test('fractional rank',top>=captured*min(1,K/len(band)))
        for k,U in enumerate(orbit):
            rotated = raw[k:]+raw[:k]
            coeff = polynomial(raw,U)
            test('translated polynomial',coeff==polynomial(rotated,P))
            fractions(v,U,coeff)

print(dict(checks))
print(sum(checks.values()),'independent exact checks passed')
```

```text
{'coisometry': 1, 'transport': 1, 'endpoint': 5, 'site mass': 2, 'seam': 64, 'prefix': 64, 'offset fractions': 64, 'path loss': 64, 'translated energy': 32, 'grid': 1, 'copy lift': 1, 'box': 3, 'smoothing': 3, 'derivative': 12, 'product rule': 12, 'physical energy': 12, 'Wilson energy': 625, 'polar low': 16, 'polar': 609, 'rank trace': 2, 'mixing': 12, 'fractional rank': 576, 'full polynomial': 144, 'translated polynomial': 72, 'diagonal': 216, 'mark derivative': 588, 'missing': 588, 'deficit': 348, 'tail integral': 348, 'presence': 696, 'conditional mass': 432, 'forced': 372, 'conditional lower': 132}
6117 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
