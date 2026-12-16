# Independent review of the mixed centered minor with the full kernel

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(4), both conditional laws and the stated scope at `792f0251698116775eeefdae589d4a0af403343e`.** No blocking defect remains. The argument is pointwise at fixed links. It does not estimate the interacting sum in (4).

I authored neither reviewed file. I requested the explicit restriction of §3 to (1) in the initial submission. I checked that the sole change at the reviewed head is the sentence “Assume (1) throughout this section.” The checker is byte-identical. I previously reviewed the ordered positions, prescribed points, single-site occupation, contact order and terminal distances, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The table follows the sole-parent chain after input main. I checked all listed project dependencies against input main and every subsequent commit through the reviewed head. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` | `eea52219328d66c4ceaef9567ccb55c0683ba51a0ee19b8c768a8e0ac261d760` | `0a080e2c0fa8f841f9045565a6a09fe39022439071602d0b2f039e41b331f768` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` | `80adb9645e64f7ea4276ef0867303d2d9a7420d5659c96d9bd8cfb7dfd2cc659` | `569e2b4e1d317ab3a53134bd44d1d1a510742d26be9454c127393b70f61acb1c` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` | `ca743b7d4e4fdecf0065c3e1895bcaade6c5f64bb31d668614a0e0d543d29745` | `a02826b79ad10450d22965137f552710c0e91105daaa5364bc3f044d376c854b` |
| Contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` | `c99a555e4b18149db754f575ff336a8a3dcc4a91bc7f0a337f904d7c5b99038f` | `739119e658e70d63becab97c6f1c26c4885c4a30400b634dc2216d7357b92355` |
| Covariant variation | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `908bcb4b49a6e5f50566a504aa678156a4282de3` | `ff850001ac70aa1137628200356715e59fec54f7d9af864900f7d75e6a5a94c0` | `801b2ce006e56805e779d8f0ea2e9c9a592beb17864ac2b4752f9379dd8a84f4` |
| Terminal distances | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `b6bca7023c8a13d8672513cc9eec6253b8d05683` | `352b5f8f38fdaa2fe0a9674198937e82b69ee4d8576112578366b099e9a2e529` | `a1e279587653416044e580b2e6b0248d2ad73a9dfa0db915f9fd6ba8a62e03ff` |
| Terminal contact order | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` | `f086acabd705564626abb5a54848e2aa96478eb7` | `3dd1ddff769364a84f86a6b2138e87b70b3d5392728f19d40e812fbfe0bcc70e` | `35c306ecab92d293263f14b2561877bfd9c07733b3c145596e8b3917a63c4e5e` |
| Initial submission and sole parent | `d679671136c65476fb702a7b2124d01640b5ccc4` | `c79c3e3258a64ec6f4cd6905ee1d7cb85873108c` | `7b05645da08f64922ff7eeaff50922b5a3d485f8d6e8b3ab9e25f7b9bf866e52` | `a06024efb3cff664a3b9446c399640a925a2b3881b33c1ef44d742c6868c9d48` |
| Reviewed | `792f0251698116775eeefdae589d4a0af403343e` | `2cb132e606e8afedcda9d5be84fd469b0f69b30f` | `4fd5a264f7c36f076c505f93d2ec0469e25c69a9d2940408982518a490f1680d` | `e60ae2d166417a79267627cd2bda9de07a980b00b5cbbb7c2b5a7f7af04707ad` |

| Source | Git blob | SHA-256 |
|---|---|---|
| Initial `overlap_centered_minors_dec15.md` | `408ed0b62eff9cde92087f12a6e87cb06c8bbcf3` | `67a3d2c8f946584ba534612162492d74864ea41f1f15da671fa5590c4e70cbc6` |
| `overlap_centered_minors_dec15.md` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `check_overlap_centered_minors_dec15.py` | `ddbe30be4110361b755af59c4aacbbf12af0aa65` | `61e145b92698d729490e98d4049f916f8772d9c8f8fc742e2d776dfafe1b0ae2` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `profile_ordered_terminal_source.md` | `9f78f2452f12f2c231836867c4c2dcbc4851b49d` | `09311a9c67bf28382b464efa55421599345ef5eed351dd15d6f07debfff98c5d` |
| `terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `separation_moment_physical_source.md` | `a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30` | `bb201ede997ccdd682f030606180195df12a3d9ee483213109ece93dd3ff4ed8` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` | `2ee741968a6989b5b7875a93bce773272598f12fedb4bea1a5f57a7b39e8a213` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Sign, kernel lift and centering

The massless thermal half overlap $D$ obeys $D^*D=DD^*=(D+D^*)/2$ and $D^*=\mathrm{chir}\,D\,\mathrm{chir}$, with $\mathrm{chir}$ the spin grading. Its kernel is preserved by the grading and by $\mathrm{spinJ}$ followed by conjugation, using the real seam and real adjoint links. For the charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ and positive exponent $\lambda^TCD\lambda/2$, the spin block gives Pfaffian $-1$. The spin and color reordering contributes $(-1)^{18}=1$ per site. Thus $\operatorname{Pf}(C)=(-1)^{3N^4}=1$ on the declared even lattice.

Let $E=(E_+,E_-)$ span the full kernel in paired orthonormal columns. Its chiral line counts are $h_\pm$ and $h=h_++h_-$. The kernel projection $EE^*$ and each selected chiral line projection $P_i$ are self-adjoint, paired and commute with the grading. Each thus satisfies $P_i^TC=CP_i$, and likewise for $EE^*$. For $0<\eta\le1$,

$$
 \operatorname{Re}(D+\eta EE^*)=D^*D+\eta EE^*>0 .
$$

The segment to identity is strictly accretive, paired and charge compatible. The real Pfaffian cannot vanish or change sign along it. On the complex kernel of dimension $2h$ the singular value of the lift is $\eta$. The remaining singular values are unchanged. Therefore, with $p_{\rm red}$ the product of square roots of the nonzero singular values counted over complex coordinates,

$$
 \operatorname{Pf}(C(D+\eta EE^*))=p_{\rm red}\eta^h .
$$

This determines the relative sign for both kernel chiralities without factoring the measure into separately oriented pieces. On the complement multiply $D+D^*=2D^*D$ on the left by $(D^*)^{-1}$ and on the right by $D^{-1}$. For the inverse $D^+$ extended by zero on the kernel this yields

$$
 \begin{aligned}
 D^++(D^+)^*&=2(1-EE^*),\\
 K&=D^+-(1-EE^*),\qquad
 \mathrm{chir}\,K\,\mathrm{chir}=K^*=-K,\\
 (D+\eta EE^*)^{-1}-1&=K+(\eta^{-1}-1)EE^* .
 \end{aligned}
$$

Let $R=(R_+,R_-)$ include the selected chiral lines, numbering $k_\pm$ with $k=k_++k_-$. Write $S_i=\lambda^TCP_i\lambda/2$. Its alternating matrix has rank two, so $S_i^2=0$. At common strength $u$ the product of $1+u(S_i-1)$ is $(1-u)^k$ times the exponential of the quadratic with projector $RR^*$ and coefficient $u/(1-u)$. Dividing by the lifted vacuum and squaring gives, for $A=R^*KR$ and $Z=R^*E$,

$$
 \begin{aligned}
 &(1-u)^{2k}
 \det_{\mathbb C}\left(1+\frac{u}{1-u}R^*(D+\eta EE^*)^{-1}R\right)\\
 &\qquad=\det_{\mathbb C}\left(1+u[A+(\eta^{-1}-1)ZZ^*]\right).
 \end{aligned}
$$

Here $R^*R=1$ has complex dimension $2k$. The polynomial identity extends across $u=1$. For $u\ge0$ the Hermitian part of the final matrix is at least identity. The unsquared polynomial is real by charge reality on $0\le u<1$ and polynomial continuation. Starting at one and never vanishing, its coefficient at degree $k$ is nonnegative by taking the limit after division by $u^k$ as $u\to+\infty$. This includes the case in which its degree drops. The degree-$k$ term selects all centered factors once. There is no ordering factorial.

## 2. Augmentation, zero selection and the square minor

The top coefficient at degree $2k$ of the squared polynomial is the square of the coefficient at degree $k$. Restoring the lifted vacuum and taking $\eta\downarrow0$ gives the undivided coefficient $B(R_+,R_-)\ge0$. For $0<\eta<1$ the lower block has complex dimension $2h$, so

$$
 \begin{aligned}
 &(1-\eta)^{2h}\det_{\mathbb C}
 \begin{pmatrix} A&Z\\-Z^*&\eta(1-\eta)^{-1}1\end{pmatrix}\\
 &\quad=(1-\eta)^{2h}
   \left(\frac{\eta}{1-\eta}\right)^{2h}
   \det_{\mathbb C}\!\left(A+\frac{1-\eta}{\eta}ZZ^*\right)
   \longrightarrow \frac{B(R_+,R_-)^2}{p_{\rm red}^2}.
 \end{aligned}
$$

The sign in the Schur complement is positive. Before regrouping, the limiting matrix in the order $R_+,R_-,E_+,E_-$ is

$$
 \begin{pmatrix}
 0&R_+^*K_{+-}R_-&R_+^*E_+&0\\
 -R_-^*K_{+-}^*R_+&0&0&R_-^*E_-\\
 -E_+^*R_+&0&0&0\\
 0&-E_-^*R_-&0&0
 \end{pmatrix},
$$

where $K_{+-}$ maps minus to plus. The simultaneous row and column permutation to $R_+,E_-,R_-,E_+$ preserves its determinant and gives off-diagonal blocks $T,-T^*$, with

$$
 T=\begin{pmatrix}
 R_+^*K_{+-}R_-&R_+^*E_+\\
 -E_-^*R_-&0
 \end{pmatrix}.
$$

Its quaternionic dimensions are $k_++h_-$ by $k_-+h_+$. Unequal dimensions force a kernel in the augmented matrix. Even for equal dimensions a deficit $k_\pm<h_\pm$ forces rank loss in the corresponding kernel columns. This proves necessity of $k_+-h_+=k_--h_-=m\ge0$. When square,

$$
 \det_{\mathbb C}
 \begin{pmatrix}0&T\\-T^*&0\end{pmatrix}
 =\det_{\mathbb C}(T^*T)=|\det_{\mathbb C}T|^2 .
$$

The two signs from block exchange and $-T^*$ cancel. Nonnegativity gives (2) with the full absolute complex determinant. This also handles dependent images, zero selections and the empty determinant. Paired unitary changes of basis within the selected and kernel spaces have determinant of modulus one.

## 3. Conditional laws and the scope correction

The initial submission referred to $m$ and the square $T$ but left (1) implicit in §3. For invertible $D$, $k_-=0$ and $k_+=1$, (1) gives $B=0$. If one applied the Gram product outside (1) by taking the null dimension on the minus side alone, both determinants would be empty and the result would be $p_{\rm red}>0$. The revised explicit restriction excludes this misapplication.

Assume (1). Failure of full row rank of $E_-^*R_-$ kills every minor by the bottom block. Otherwise let $J$ be the paired isometry onto its null space, with $m$ columns, and let $J_\perp$ complete it to a unitary. Moving the kernel columns first and rotating the other columns gives

$$
 \begin{pmatrix}
 R_+^*E_+ & R_+^*K_{+-}R_-J & R_+^*K_{+-}R_-J_\perp\\
 0&0&-E_-^*R_-J_\perp
 \end{pmatrix}.
$$

The first two column groups have combined size $h_++m=k_+$. The bottom right block times its adjoint is $E_-^*R_-R_-^*E_-$ since $J_\perp J_\perp^*=1-JJ^*$. For a nonnegative paired matrix $\det_{\mathbb H}$ is its nonnegative complex determinant square root. Writing $Y_+=(E_+,K_{+-}R_-J)$, the absolute complex determinant of the top left square is $\det_{\mathbb H}(Y_+^*R_+R_+^*Y_+)$. Multiplying proves (3). Replacing $J$ by another paired orthonormal basis changes this expression by unitary congruence only.

For a projection $P$ onto available fine plus basis lines, expand the paired determinant in a separate strength per line as in positions §3. It is homogeneous of degree $k_+$ and affine in each strength by the rank-two skew Pfaffian expansion. A set of $k_+$ lines isolates its coefficient by setting the strengths there to one and the others to zero. Thus

$$
 \sum_{\substack{I\ {\rm available\ plus\ sets}\\|I|=k_+}}
 B(I,R_-)
 =p_{\rm red}\det_{\mathbb H}(E_-^*R_-R_-^*E_-)
                \det_{\mathbb H}(Y_+^*P Y_+) .
$$

With all lines available, the conditional probability of the plus set with inclusion $R_+$ is

$$
 \frac{\det_{\mathbb H}(Y_+^*R_+R_+^*Y_+)}
      {\det_{\mathbb H}(Y_+^*Y_+)}
$$

exactly when the total is positive. Congruence by $(Y_+^*Y_+)^{-1/2}$ gives the stated normalized frame. A rank-deficient $Y_+$ has zero total.

Exchanging the signs replaces $T$ by $-T^*$. For fixed $R_+$ one requires full row rank of $E_+^*R_+$, takes $J$ onto its null space and obtains $Y_-=(E_-,-K_{+-}^*R_+J)$. The fixed factor becomes $p_{\rm red}\det_{\mathbb H}(E_+^*R_+R_+^*E_+)$ and the probability becomes

$$
 \frac{\det_{\mathbb H}(Y_-^*R_-R_-^*Y_-)}
      {\det_{\mathbb H}(Y_-^*Y_-)}
$$

under the same positivity condition. All set sums count each set once.

## 4. Ordered transported expansion

For a square quaternionic matrix $T$ fix every row except one. Left quaternionic dependence among the fixed rows makes the complex determinant zero for all moving rows. Otherwise the right null space of the fixed rows is one quaternionic line. Complete a unit vector $v$ on it to a right unitary with final column $v$. Move the varying row $r$ last. The transformed matrix is block triangular, with fixed square corner $M$ and last entry $rv$. Thus

$$
 |\det_{\mathbb C}T|^{1/2}
 =|\det_{\mathbb C}M|^{1/2}|rv| .
$$

A single quaternion has complex determinant equal to its squared norm. The triangle inequality and left homogeneity in the row follow, with right homogeneity for a column by adjunction. The argument uses only complex determinants and the quaternion norm.

At width $b=N/32$, each terminal coordinate pulled back by $Q_b^*$ expands in fine line isometries with right quaternion coefficients of norm at most $b^{-2}$. This follows from the unitary adjoint transport and real seam. A plus coefficient enters on the left, conjugated, in the whole corresponding row of $T$, including $R_+^*E_+$. A minus coefficient enters on the right in the whole corresponding column, including $-E_-^*R_-$. Their order in the common entry stays fixed.

Expanding the $k_+$ rows and then $k_-$ columns gives $b^{-2(k_++k_-)}$ after taking the square root of (2). The same $\sqrt{p_{\rm red}}$ multiplies every term. An identical line chosen twice in a list gives dependent rows or columns, even if the paired bases of the two copies differ. Distinct color lines at a single site can give a nonzero minor. The zero assigned to repeated lines is an extension of the minor. For the actual repeated centered insertion, $(S_i-1)^2=1-2S_i$, whose integral at $D=1$ is $-1$.

After dropping coefficient weights and extending to every ordered fine list $I,J$ of the prescribed lengths, the surviving terms satisfy

$$
 \sum_{I,J\ {\rm ordered\ fine\ lists}}\sqrt{B(I,J)}
 = k_+!k_-!
 \sum_{\substack{I,J\ {\rm fine\ sets}\\ |I|=k_+,\ |J|=k_-}}\sqrt{B(I,J)} .
$$

The permutation factors therefore remain in (4) if written in terms of sets. Outside (1) every term has zero weight. All contributions to $K_{+-}$ remain inside each fine entry before taking the minor. There is no independent estimate on the integrated positive sum.

## Submitted checker

I ran the following shell block at the repository root with Python 3.13.2 and SymPy 1.14.0. All 1,177 checks passed. The final manuscript passed strict KaTeX parsing of 8 displays and 68 inline expressions. The submitted checker compensates for the orientation sign of its three toy spin blocks. Its two-line expansion test does not by itself test repeated lists or the two conditional laws.

```sh
rev=792f0251698116775eeefdae589d4a0af403343e
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^" "$rev~4" "$rev~5" "$rev~6" "$rev~7" "$rev~8"
git diff-tree --no-commit-id --name-status -r "$rev^" | tr '\t' ' '
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_centered_minors_dec15.md check_overlap_centered_minors_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_centered_minors_dec15.py" | python3 -I -B -
```

```text
792f0251698116775eeefdae589d4a0af403343e 2cb132e606e8afedcda9d5be84fd469b0f69b30f d679671136c65476fb702a7b2124d01640b5ccc4
d679671136c65476fb702a7b2124d01640b5ccc4 c79c3e3258a64ec6f4cd6905ee1d7cb85873108c d3374ee8adaa2cd8a87c5371585d840d558a8fb8
d3374ee8adaa2cd8a87c5371585d840d558a8fb8 f086acabd705564626abb5a54848e2aa96478eb7 fc4338c7aa4071ddbacb08315db08954652b09f3
fc4338c7aa4071ddbacb08315db08954652b09f3 b6bca7023c8a13d8672513cc9eec6253b8d05683 0635345fb8ec9d40df364cd8c1fd797b563082e7
0635345fb8ec9d40df364cd8c1fd797b563082e7 908bcb4b49a6e5f50566a504aa678156a4282de3 8559b8b6f4a404d19de8111c8db56e0be763ace9
8559b8b6f4a404d19de8111c8db56e0be763ace9 93fa45d42dac924f6ffb0b25d785a3568a9a9899 93da907258df042776b5be09364ccbf1cde8d337
93da907258df042776b5be09364ccbf1cde8d337 1beffb1eedd30bfcd415f7fb24eda9e19ee246e4 4c34c70862bfc82025c6ef68ffc940619ce7daf4
4c34c70862bfc82025c6ef68ffc940619ce7daf4 1068fd8806f505faaac3ed2177c9cadceb1c3493 8609bef29759ff6a5b72832e53b27aed12bca160
8609bef29759ff6a5b72832e53b27aed12bca160 dfd352b9afd8a14e29809b9d0b11f3e2f07fca93 e44ad93339fb660ee185daee73dc0e9892415fd5 aa164e599ba4a5db65a8eb04706d309f05c5d535
A n1/research/overlap_adjoint_20261205/check_overlap_centered_minors_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md
M n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md
33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c
1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926  -
ddbe30be4110361b755af59c4aacbbf12af0aa65
61e145b92698d729490e98d4049f916f8772d9c8f8fc742e2d776dfafe1b0ae2  -
{'GW': 8, 'kernel': 8, 'charge': 8, 'positive': 512, 'minor': 102, 'imbalance': 410, 'lost rank': 1, 'expansion': 128}
1177 exact checks passed
```

## Independent diagnostic

I ran the next block under `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 1,236 checks passed.

The first model has eight complex Grassmann coordinates and $\operatorname{Pf}(C)=1$. Exterior multiplication by each quadratic monomial builds the exponential directly. I multiplied the centered factors in reversed order and read off the full occupied coefficient for all 16 subsets and all nine kernel count pairs. The models test the paired matrix identities, including algebraic kernel dimensions outside the untwisted index sectors. They do not assert the existence of particular gauge fields.

The second model uses three fine lines per chirality, noncommuting quaternion units and explicit null frames in both directions. I tested every available subset, normalized weights and loss of rank in the fixed projection or induced frame. Common positive factors are canceled only in comparisons of these finite identities.

For (4) the test retains three active lines per chirality and extends the kernel and $K$ by zero off that support. Two colors are at one site and a third at another. At $b=3$ the full pulled-back lines use unitary color matrices with paired basis changes at all $b^4$ sites. Omitted lines have zero minor. The code tests one or two selected lines per sign and compares all ordered active lists. Its list weight is the complex minor determinant with $p_{\rm red}$ removed. Integer square roots round each scaled square root down, so the final squared inequality certifies the bound with rational arithmetic.

```python
from collections import Counter
from itertools import combinations, product
from math import factorial
import sympy as s

counts = Counter()
def check(k,ok):
    if not ok:
        raise AssertionError(k)
    counts[k] += 1

def clean(A):
    return A.applyfunc(s.expand)

e = s.eye(2)
J = s.Matrix([[0,1],[-1,0]])
H = s.diag(s.I,-s.I)
W = H*J
def choose(U,L):
    return U[:,[2*i+t for i in L for t in (0,1)]]

def det(A):
    return s.expand(clean(A).det(method='domain-ge'))

def minor(X,Y,L,E,F):
    return (X.H*L*Y).row_join(X.H*E).col_join(
            (-F.H*Y).row_join(s.zeros(F.cols,E.cols)))

# Exterior multiplication on eight generators, encoded by occupied bits.
def wedge(P,Q):
    out = Counter()
    for i,a in P.items():
        for j,b in Q.items():
            if i&j:
                continue
            swaps = sum((j & ((1<<r)-1)).bit_count() for r in range(8)
                        if (i>>r)&1)
            out[i|j] += (-1)**swaps*a*b
    return {i:s.expand(z) for i,z in out.items() if z}

def quad(A):
    A = clean(A)
    assert A == -A.T
    return {(1<<i)|(1<<j):A[i,j] for i,j in combinations(range(8),2)
            if A[i,j]}

def weight(A):
    out = {0:1}
    for pair,z in quad(A).items():
        out = wedge(out,{0:1,pair:z})
    return out

def direct():
    C = s.diag(-J,-J,J,J)
    check('orientation',weight(C)[255] == 1)
    U = s.diag(J,H)*s.kronecker_product(s.Matrix([[3,-4],[4,3]])/5,e)
    V = s.diag(W,J)*s.kronecker_product(s.Matrix([[5,-12],[12,5]])/13,e)
    Z = s.diag(e,W)*s.kronecker_product(s.Matrix([[4,-3],[3,4]])/5,e)
    R = s.diag(Z,U)
    lines = []
    for i in range(4):
        x = choose(R,[i])
        lines.append({0:-1,**quad(C*x*x.H)})
        check('square zero', not wedge(quad(C*x*x.H),quad(C*x*x.H)))
    for factor in lines:
        check('actual repeat',wedge(wedge(weight(C),factor),factor).get(255,0) == -1)
    for hp,hm in product(range(3),repeat=2):
        E,F = U[:,:2*hp],V[:,:2*hm]
        P = s.diag(E*E.H,F*F.H)
        L = s.zeros(4)
        D = s.eye(8)-P
        red = s.Integer(1)
        for i in range(2-max(hp,hm)):
            t = s.Rational(2+i,4)
            A,B = choose(U,[hp+i]),choose(V,[hm+i])
            M = A*(J if i else W)*B.H
            L += t*M
            delta = (-t*t*A*A.H).row_join(-t*M).col_join(
                    (t*M.H).row_join(-t*t*B*B.H))
            D += delta/(1+t*t)
            red /= 1+t*t
        K = s.zeros(4).row_join(L).col_join((-L.H).row_join(s.zeros(4)))
        check('chirality', clean(D.H*D-(D+D.H)/2) == s.zeros(8))
        check('kernel', clean(D*P) == s.zeros(8))
        vac = weight(C*D)
        for eta in (s.Integer(1),s.Rational(3,8)):
            reg = D+eta*P
            check('inverse', clean(reg*(s.eye(8)+K+(1/eta-1)*P)) == s.eye(8))
            check('lift', weight(C*reg).get(255,0) == red*eta**(hp+hm))
        for mask in range(16):
            picked = [i for i in range(4) if (mask>>i)&1]
            X = choose(Z,[i for i in picked if i<2])
            Y = choose(U,[i-2 for i in picked if i>=2])
            top = vac
            for i in reversed(picked):
                top = wedge(top,lines[i])
            b = top.get(255,0)
            check('positive',b >= 0)
            if X.cols-2*hp != Y.cols-2*hm or X.cols < 2*hp:
                check('selection',b == 0)
            else:
                check('minor',b == red*abs(det(minor(X,Y,L,E,F))))
            if hp == hm == 0 and mask == 1:
                check('scope',b == 0 and red > 0)
            if X.cols and Y.cols:
                A = s.diag(X,Y)
                T = clean(A.H*K*A)
                Z0 = clean(A.H*s.diag(E,F))
                lifted = T.row_join(Z0).col_join((-Z0.H).row_join(
                         s.zeros(Z0.cols)))
                check('augmentation',det(lifted) == (b/red)**2)
                eta = s.Rational(3,8)
                shift = s.diag(s.zeros(T.cols),eta/(1-eta)*s.eye(Z0.cols))
                check('Schur',eta**Z0.cols*det(T+(1/eta-1)*Z0*Z0.H) ==
                      (1-eta)**Z0.cols*det(lifted+shift))
direct()

def conditionals():
    O = s.Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3
    O = s.kronecker_product(O,e)
    left,right = [J,H,e],[W,J,H]
    U,V = s.diag(*left)*O,s.diag(*right)*O
    E,F = U[:,:2],V[:,:2]
    L = U[:,2:]*s.diag(2*W,3*H)*V[:,2:].H
    basis = s.eye(6)
    check('orthogonal',clean(E.H*L) == s.zeros(2,6) and
                       clean(L*F) == s.zeros(6,2))
    for side in (0,1):
        A,B,M,T = (E,F,L,right) if side == 0 else (F,E,-L.H,left)
        for n in (1,2,3):
            sets = list(combinations(range(3),n))
            for I in sets:
                Y = choose(basis,I)
                if n == 1:
                    Z = s.zeros(2,0)
                elif n == 2:
                    i,j = I
                    d = [1,2,2]
                    Z = (T[i]*d[j]).col_join(-T[j]*d[i])/s.sqrt(d[i]**2+d[j]**2)
                else:
                    Z = (V if side == 0 else U)[:,2:]
                check('null frame',clean(B.H*Y*Z) == s.zeros(2,2*(n-1))
                      and clean(Z.H*Z) == s.eye(Z.cols))
                prefactor = det(B.H*Y*Y.H*B)
                for block in (M,s.zeros(6)):
                    frame = clean(A.row_join(block*Y*Z))
                    law = {}
                    for G in sets:
                        X = choose(basis,G)
                        value = det(minor(X,Y,block,A,B))
                        law[G] = value
                        gram = det(frame.H*X*X.H*frame)
                        check('conditional '+str(side),value >= 0 and
                              value**2 == prefactor*gram)
                        if block == M:
                            rev = det(minor(Y,X,-block.H,B,A))
                            check('exchange',value == rev)
                    for mask in range(8):
                        avail = [i for i in range(3) if (mask>>i)&1]
                        R = choose(basis,avail)
                        total = sum(w for G,w in law.items() if set(G)<=set(avail))
                        check('subset',total**2 == prefactor*det(frame.H*R*R.H*frame))
                    total = sum(law.values())
                    if total:
                        for G,w in law.items():
                            X = choose(basis,G)
                            check('normalized',(w/total)**2*det(frame.H*frame)
                                  == det(frame.H*X*X.H*frame))
                    else:
                        check('lost frame',frame.rank() < frame.cols)
        for G in combinations(range(3),1):
            X = choose(basis,G)
            Y = choose(basis,[1])
            check('lost fixed',det(minor(X,Y,s.zeros(6),A,choose(basis,[0]))) == 0)
conditionals()

def expansion():
    from math import isqrt
    b = 3
    O = -s.Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3
    check('color',O.det() == 1 and O.T*O == s.eye(3))
    O = s.kronecker_product(O,e)
    U,V = s.diag(J,H,e)*O,s.diag(W,J,H)*O
    E,F = U[:,:2],V[:,:2]
    L = U[:,2:]*s.diag(2*W,3*H)*V[:,2:].H
    check('quaternions',H*J == -J*H and H*J != J*H)
    # Active fine lines are colors 0,1 at one site and 2 at a second.
    # Complete both sites and all other sites by their omitted unitary rows.
    sig = s.diag(e,e,-e)
    A = sig*s.diag(H,W,e)*O*s.diag(J,W,H)
    B = sig*s.diag(J,e,H)*O*s.diag(H,e,W)
    for R in (A,B):
        check('completion',clean(R.H*R) == s.eye(6))
        for i,j in product(range(3),repeat=2):
            Q = R[2*i:2*i+2,2*j:2*j+2]/b**2
            check('entry',Q*J == J*Q.conjugate() and
                  0 <= det(Q) <= s.Rational(1,b**4))
    base = s.eye(6)
    for k in (1,2):
        X,Y = choose(A,range(k))/b**2,choose(B,range(k))/b**2
        actual = det(minor(X,Y,L,E,F))
        check('visible',actual > 0)
        lists = list(product(range(3),repeat=k))
        values = {}
        for I,G in product(lists,repeat=2):
            x,y = choose(base,I),choose(base,G)
            m = det(minor(x,y,L,E,F))
            values[I,G] = m
            check('positive list',m >= 0)
            if len(set(I))<k or len(set(G))<k:
                check('repeated',m == 0)
                x,y = x*s.diag(H,W),y*s.diag(J,H)
                check('dependent',det(minor(x,y,L,E,F)) == 0)
            elif I == G == (0,1):
                check('same site',m > 0)
        scale = 10**6
        lo = {pair:isqrt(int(scale**2*t)) for pair,t in values.items()}
        for (I,G),w in values.items():
            check('order',w == values[tuple(sorted(I)),tuple(sorted(G))])
        sets = list(combinations(range(3),k))
        check('multiplicity',sum(lo.values()) == factorial(k)**2*sum(
            lo[I,G] for I,G in product(sets,repeat=2)))
        check('ordered bound',actual*scale**2*b**(8*k) <= sum(lo.values())**2)
expansion()
print(dict(counts))
print(sum(counts.values()),'independent checks passed')
```

```text
{'orientation': 1, 'square zero': 4, 'actual repeat': 4, 'chirality': 9, 'kernel': 9, 'inverse': 18, 'lift': 18, 'positive': 144, 'minor': 26, 'selection': 118, 'scope': 1, 'augmentation': 81, 'Schur': 81, 'orthogonal': 1, 'null frame': 14, 'conditional 0': 38, 'exchange': 38, 'subset': 224, 'normalized': 56, 'lost frame': 8, 'lost fixed': 6, 'conditional 1': 38, 'color': 1, 'quaternions': 1, 'completion': 2, 'entry': 18, 'visible': 2, 'positive list': 90, 'order': 90, 'multiplicity': 2, 'ordered bound': 2, 'repeated': 45, 'dependent': 45, 'same site': 1}
1236 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
