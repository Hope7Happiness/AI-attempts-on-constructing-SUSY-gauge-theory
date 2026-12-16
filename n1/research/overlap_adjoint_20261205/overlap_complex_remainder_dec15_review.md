# Independent review of the uncentered complex remainder for joint overlap sources

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01–D02. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(7) at the reviewed commit.** No blocking defect found. The two-phase argument bounds the product before taking a singular limit. The fixed-threshold width improvement is measured against the enlarged positive insertion in (7). Its absolute gauge integral in the original vacuum units remains open.

I authored neither reviewed file and contributed no part of this proof. I previously reviewed exterior marks, massless exterior, threshold erasure, fine susceptibility, the translated spectrum, blocked propagators and local currents. I also contributed upstream geometric transport and observations in the local spectral law and two-sided counts. My earlier issue review of rational mass removal for a blocked pair is separate. This review checks the joint exterior estimate and accompanying checker only. It makes no grade decision.

## Immutable sources

Input main is the sole parent. The diff adds only the first two files. The remaining project files agree byte for byte with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 refers to the raw Git payload. I checked the last row against the manifest and read lines 14–63 of the local `work/oe_Overlap.lean` copy of the [November source](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63). I used the full-operator audit for the temporal-only seam. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main and sole parent | `9f374cc12c16ec9a550708be44304d79e2bf9203` | `ce619b8f7ca6bc1cfa58a5029e74705cab2d299a` | `96c0d7827cb50b02413eb2b252c2042025af8f84c579651f5dd02a9859c2c2b0` | `9899e7de3a052dd99d1f14620de4d6850b5d835f92e56d2d04cf31e864b3e7f3` |
| Reviewed | `45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c` | `c38ed80e746be30070783f51f14c9acb065cd8df` | `6ba5c45d5475fffe0101f89de369665dcbda5e93f00a365809e9781382ff8807` | `a8e6ce5a17e03d147f07ced2025606e3c75fd38e4c096789ac35dca4f11c2b8b` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_complex_remainder_dec15.md` | `89603f455d46b4ae8c4baeaca4134a0f8a0e3098` | `f11a1c3ecdcfcb99bb12407dc3a2733c10c52c643f88af1ae83705896072e5e7` |
| `check_overlap_complex_remainder_dec15.py` | `6f7be14bcdee1f73368c0b438c959977b4537992` | `13acee15671d4512fd5eab47ce94a40e1cdb8a72e0713f738c69a3ad71a5876a` |
| `overlap_joint_high_dec13.md` | `742808ca060c27177223fd7ffa3184691f66f911` | `c214393ee5fcd50f58eb7e957680e8f51550f6cf09ce63381f3ec8f0de425a24` |
| `overlap_joint_complex_contact_dec14.md` | `3747304b6640e4e8f13cf361193d6b7e5b6367ec` | `47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |

## Full contact and high rank cost

Take the original thermal adjoint half overlap $D$ with periodic links and spatial spin, antiperiodic temporal spin and the untwisted smooth collar $d\mu_\beta$. The fine side is $N=32\cdot3^i$ with $V=N^4$. At ternary width $3\le b\le N/32$ the original real coisometry $Q$ onto $2R$ tested coordinates uses the composed tree paths, spin identity and the transported seam. Thus $QQ^T=1$ and $P=Q^TQ$ is a projection. With charge $C$ the centered blocking noise has ordered covariance $-c_b C^{-1}$, $c_b=(1-b^{-1})/2$. The ordinary terminal field has conditional mean $b^{-1/2}Q\lambda$ for fine gluino $\lambda$. Left odd tags reverse the ordered covariance sign. The independent auxiliary $\chi$ has exponent $-\chi^TC\chi/2$ with divisor $\operatorname{Pf}(-C)$ and contributes the same Gaussian to both norms.

With fine weight $\sqrt{s}$, $s\ge0$, and finite real terminal weights $W_t$ constant on each charge pair, take nonnegative weights by sign changes of tags. Put $s_b=(1+b^{-1})/2$, $x=2/(b+1)$, $H=s_bW_t^2$ and $A=\binom{\sqrt{s}\,1}{\sqrt{x}\,H^{1/2}Q}$. Then

$$
 \sqrt{x}\,H^{1/2}=b^{-1/2}W_t,\quad (1-x)H=c_bW_t^2,\qquad
 U=AA^T+\operatorname{diag}(0,(1-x)H)
 =\begin{pmatrix}
 s1&\sqrt{sx}\,Q^TH^{1/2}\\
 \sqrt{sx}\,H^{1/2}Q&H
 \end{pmatrix}.
$$

On invertible fields, the positive Majorana exponent gives the joint source matrix $(U+AKA^T)C^{-1}$ with $K=D^{-1}-1$ and the combined charge. The contact Gaussian $G$ keeps both mixed entries of $U$ as well as the auxiliary. The norm $\|\cdot\|_1$ is the square root of the sum of squared coefficient moduli. The full source $F(1)$ remains undivided.

Write $\Gamma$ for spin chirality on the relevant lists. The donor circle, $\Gamma D\Gamma=D^\dagger$ and $D^TC=CD$ imply $K^\dagger=-K$, $\Gamma K\Gamma=-K$ and $K^TC=CK$. Since $D^\dagger D=(D+D^\dagger)/2$ commutes with chirality and $D$ and has the charge transpose symmetry, these relations hold also for $K_{\rm hi}$ restricted to singular values above $0<h\le1$ and zero elsewhere. This restriction is defined even at a singular field. With $L=\operatorname{diag}(1,H^{1/2})$ and $E$ the high block matrix of §1,

$$
 LEL=AK_{\rm hi}A^T-\operatorname{diag}(sK_{\rm hi},0).
$$

This is the perturbation before the charge factor. The pure fine quadratic stays in $F(0)$. No high vacuum factor is divided out. With $\mathrm{HS}$ denoting the Hilbert–Schmidt norm, $\|K_{\rm hi}\|\le h^{-1}$ and $\|Q\|_{\rm HS}^2=2R$ give

$$
 \begin{aligned}
 \|E\|_{\rm HS}^2
 &=2sx\|QK_{\rm hi}\|_{\rm HS}^2+x^2\|QK_{\rm hi}Q^T\|_{\rm HS}^2
 \le \frac{2R(2sx+x^2)}{h^2},\\
 d&=\frac{\|E\|_{\rm HS}^2}{2(1-x)^2}
 \le d_*=\frac{R(2sx+x^2)}{(1-x)^2h^2}.
 \end{aligned}
$$

The equality uses anti-Hermiticity. The rank of $E$ is at most $4R$ by its last rows and columns. Both $d,d_*$ are independent of $W_t$.

## Fischer inequality and the two contractions

For complex $z$, $F(z)$ multiplies $F(1)$ by the exponential with skew matrix $(z-1)LELC^{-1}$. Put $Y=AKA^T+(z-1)LEL$. It anticommutes with $\Gamma$, while $U$ commutes. On invertible fields let $p_0=\operatorname{Pf}(CD)$. The skew Gaussian identity follows by unitary congruence into pairs of singular value $r$, each contributing $1+r^2$ to the squared norm. The right charge is unitary. Hence with $B=\left(\begin{smallmatrix}1&U\\-U&1\end{smallmatrix}\right)$ and $J=(1+U^2)^{-1/4}$,

$$
 \frac{\|F(z)\|_1^4}{\|G\|_1^4}
 = |p_0|^4\frac{\det[1+(U+Y)^\dagger(U+Y)]}{\det(1+U^2)}
 = |p_0|^4\det(1+T).
$$

In fact for $J_2=\operatorname{diag}(J,J)$ the polar unitary is $B_{\rm u}=BJ_2^2$, commuting with $J_2$. Multiply the perturbed two-copy matrix on both sides by $J_2$ and on the left by $B_{\rm u}^\dagger$. This gives

$$
 T=B_{\rm u}^\dagger
 \begin{pmatrix}0&JYJ\\-(JYJ)^\dagger&0\end{pmatrix}.
$$

Under the two-copy chirality $T$ is off diagonal. The matrix $(1+T)^\dagger(1+T)$ therefore has exactly the diagonal blocks of $1+T^\dagger T$ in the chiral splitting. The latter matrix is chiral block diagonal. Fischer's inequality gives

$$
 |\det(1+T)|^2\le\det(1+T^\dagger T)
 =\det[1+(JYJ)^\dagger JYJ]^2 .
$$

The last equality uses the two orders of the product with its adjoint in the **copy** splitting. Taking roots leaves exponent $1/4$ on the last determinant for the norm ratio. No anti-Hermiticity of $Y$ at nonreal $z$ was used.

The scalar inequality $\sqrt{1+r^2}\ge (1+r)/\sqrt2$ on the spectrum of $U$ yields

$$
 1\ge J(1+U)J/\sqrt2\ge (1-x)JL^2J/\sqrt2 .
$$

Thus $\|JL\|^2\le\sqrt2/(1-x)$ even if some weights vanish. For $M=s1+xP$, complete $Q$ orthogonally with spin identity. An untested row contributes $s/\sqrt{1+s^2}\le s$ to $A^TJ^2A$. For a tested row with $H$ entry $t$, let $U_t$ denote its two-dimensional block, $A_t=(\sqrt{s},\sqrt{xt})^T$ and $\lambda_\pm$ the ordered eigenvalues with $\lambda_-\le\lambda_+$. For $s>0$ the first column of $U_t$ is $\sqrt{s}A_t$, so the lower eigenprojection $P_-$ obeys

$$
 \|P_-A_t\|^2\le\lambda_-^2/s\le s,\qquad
 A_t^T(1+U_t^2)^{-1/2}A_t
 \le s+\frac{xt}{\sqrt{1+\lambda_+^2}}\le s+x .
$$

Here $0\le\lambda_-\le s$ and $\lambda_+\ge t$. Continuity covers $s=0$. This verifies (3) with no need to equate weights across opposite chiralities.

It follows that $JA$ factors through $M^{1/2}$ by a contraction, extended by zero on the null space. The two-sided multiplication preserves the individual singular-value upper bounds even for singular $M$. For $B_1=JAKA^TJ$, $B_2=(z-1)JLELJ$, complex Cauchy–Schwarz at $0<\epsilon\le1$ yields

$$
 \begin{aligned}
 (JYJ)^\dagger JYJ
 &\le(1+\epsilon)B_1^\dagger B_1+(1+1/\epsilon)B_2^\dagger B_2,\\
 \|B_2\|_{\rm HS}^2
 &\le |z-1|^2\|JL\|^4\|E\|_{\rm HS}^2\le4d|z-1|^2.
 \end{aligned}
$$

Factoring the identity plus the first positive summand and using $\log(1+r)\le r$ on the second gives the exponential $\exp((1+1/\epsilon)d|z-1|^2)$ after the fourth root. For the doubled-field mass polynomial $p$ of exterior marks §1, its Pfaffian square is $\det[D+(1-D)M]$ at mass $M$. With $K^\dagger=-K$, for $t\ge0$,

$$
 \begin{aligned}
 |p(tM)|^4
 &=|p_0|^4|\det(1+tKM)|^2\\
 &=|p_0|^4\det[1+t^2(M^{1/2}KM^{1/2})^\dagger M^{1/2}KM^{1/2}].
 \end{aligned}
$$

This is the first determinant at the comparison mass $t=\sqrt{1+\epsilon}$ after singular-value majorization. The mass multiplies **all** of $M$. Positivity holds for the original field by completion of the transported rows on site and color and exterior marks §1.

## Kernel exchange in (1)

The projection $\Pi_0$ onto the kernel satisfies $\Pi_0^TC=C\Pi_0$ by polynomial interpolation in $D^\dagger D$. It commutes with $D,\Gamma$ and reduces the high restriction. Replacing zero there by $(1-e^{\pm i\theta})/2$, $0<\theta<\pi$, preserves charge transpose and the circle separately. The new $K_\pm$ have kernel values $\pm i\cot(\theta/2)$, so $\Gamma K_+\Gamma=-K_-$. Keeping the same $K_{\rm hi}$ gives $\Gamma Y_+\Gamma=-Y_-$. The involution exchanging the two phase calculations and applying $\Gamma$ preserves the contacts, reverses the sign of the direct-sum perturbation and acts on both determinant copies. Thus Fischer applies to the product regardless of the separate kernel chiralities.

To see the importance of taking the product, in an algebraic two-dimensional test use imaginary unit $i$ and

$$
 U=\operatorname{diag}(3/4,4/3),\qquad J^2=\operatorname{diag}(4/5,3/5),\qquad
 Y_\pm=\begin{pmatrix}\pm3i&1+i\\-1-i&0\end{pmatrix}.
$$

For the plus and minus signs respectively,

$$
 \frac{\det[1+(U+Y_\pm)^\dagger(U+Y_\pm)]}
 {\det(1+U^2)\det(1+J^2Y_\pm^\dagger J^2Y_\pm)}
 \ \text{takes the values}\quad
 \frac{7681}{6001},\quad\frac{3073}{6001}.
$$

The first exceeds one. The product is below one. Tensoring with two-dimensional spin-pair identity gives charge transpose symmetry. This illustrates the abstract determinant step only.

The squared perturbation norm on the direct sum is twice the original cost. Write $F_\pm,p_\pm$ for the source and insertion with each deformed matrix. Auxiliary completion and charge transpose still give the squared Pfaffian identity, by polynomial continuation even beyond unit mass. Thus

$$
 \frac{\|F_+(z)\|_1\|F_-(z)\|_1}{\|G\|_1^2}
 \le e^{2(1+1/\epsilon)d|z-1|^2}
    |p_+(\sqrt{1+\epsilon}\,M)p_-(\sqrt{1+\epsilon}\,M)|.
$$

All entries of the bordered source Pfaffians converge with the high quadratic fixed. The limiting left side is the square of the desired ratio. The original nonnegative mass polynomial is recovered on the right. The square root proves (1) for each weight and then the supremum. No division by a singular vacuum, no lower bound on the image of $\Pi_0$ and no limit exchange with a weight supremum occurs.

## Cauchy remainder, count and width

The exponential multiplying $F(1)$ is a finite polynomial in the exterior algebra. For integer $k\ge1$ and radius $r>1$ about one, Cauchy's integral in the coefficient Hilbert space bounds the tail at zero by the circle supremum times

$$
 \sum_{\substack{j\ge k\\\mathrm{Taylor\ orders}}}r^{-j}
 =\frac{r^{-k}}{1-r^{-1}} .
$$

This proves (4) for the Taylor polynomial $T_{k-1}$. In (5) take $k=1$ and $r=\sqrt{\epsilon/d_*}\ge2$ when $0<d_*\le\epsilon/4$. The exponent is at most $1+\epsilon\le2$ and the prefactor at most $2\sqrt{d_*/\epsilon}$. At $d=0$, $F(z)$ is constant.

The real ray polynomial $p(tM)$ is nonnegative coefficientwise and even. For evenness, the untwisted index and even chiral kernel dimensions make the total nullity divisible by four. The scalar Pfaffian is even by the quartet factorization. Nonnegativity in the completed frame forces every odd-degree coefficient to vanish separately. At $p(M)>0$ the mean half-degree $\bar j$ is the derivative of $\log p(\sqrt w M)$ at $w=1$. On invertible deformations the second derivative of the logarithm of the modulus is

$$
 -\frac14\sum_{\rho\ \mathrm{singular\ values}}
      \frac{\rho^4}{(1+w\rho^2)^2}\le0
$$

where $\rho$ runs with multiplicity over $M^{1/2}K_\pm M^{1/2}$. Concavity passes to the pointwise logarithmic limit on $w>0$ since the original polynomial is positive along this ray. The tangent gives $p(\sqrt{1+\epsilon}M)\le p(M)e^{\epsilon\bar j}$. At $p(M)=0$ the entire ray vanishes and (1) annihilates $F(z)$ for each weight.

Taking $\epsilon=1/(1+\bar j)$ with $d$ in place of $d_*$ proves (6) under $d(1+\bar j)\le1/4$. A single derivative estimate needs no tail sum. Radius $1/\sqrt{d(1+\bar j)}$ works for all $d>0$ when $p(M)>0$. These are pointwise counts. A growing count can still raise the error.

For $\beta/\log N$ in a fixed compact positive interval and $s\le C_0N^{-2}$,

$$
 d_*=\frac{R x^2(1+2s/x)}{(1-x)^2h^2}
 \le \frac{24N^4}{b^4(b-1)^2 h^2}
       \left(1+\frac{C_0(b+1)}{N^2}\right),
 \qquad R\le6N^4/b^4 .
$$

Thus $b^3h/N^2\to\infty$ permits (5) eventually at any fixed allowed $\epsilon$. The supremum is measurable by continuity at finite weights and restriction to a countable dense set. Integrating the pointwise majorant against $d\mu_\beta/Z_0$, where $Z_0=\int p_0\,d\mu_\beta>0$, proves (7) including a common spectator bounded by one.

At $b=N/32$, $h=L_0/b$, one gets $N^2/(b^3h)=32^2/L_0$. With $s=0$ the tested rank $2R$ gives degree at most $R$ by the determinant square, so $\bar j\le R/2$ and $p(\sqrt{1+\epsilon}\,xP)\le(1+\epsilon)^{R/2}p(xP)$. Here $R\le6\cdot32^4$ is fixed as an upper bound. The threshold $L_0$ must be sufficiently large with $L_0\le b$. For growing $R$, joint high §4 gives a different denominator, and its uncorrected range $b/N^{4/5}\to\infty$ cannot be replaced there by the new fixed-$h$ range $b/N^{2/3}\to\infty$ using (7) alone. The missing estimate is uniform control of the integrated enlarged insertion in $Z_0$ units. C14, C18, D01 and D02 remain open at the stated physical scope.

## Reproduction

I replayed the committed checker from the project repository with Python 3.13.2. Strict KaTeX parsed all 19 displays and 144 inline expressions of the manuscript.

```sh
rev=45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_complex_remainder_dec15.md check_overlap_complex_remainder_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_complex_remainder_dec15.py" | python3 -I -B -
```

```text
45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c c38ed80e746be30070783f51f14c9acb065cd8df 9f374cc12c16ec9a550708be44304d79e2bf9203
9f374cc12c16ec9a550708be44304d79e2bf9203 ce619b8f7ca6bc1cfa58a5029e74705cab2d299a 587d1052ba508fb9ea28f99c89eb09eb8854f7e2 356cb3932d1746fd9a22e965fba3c80828533b47
A n1/research/overlap_adjoint_20261205/check_overlap_complex_remainder_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_complex_remainder_dec15.md
89603f455d46b4ae8c4baeaca4134a0f8a0e3098
f11a1c3ecdcfcb99bb12407dc3a2733c10c52c643f88af1ae83705896072e5e7  -
6f7be14bcdee1f73368c0b438c959977b4537992
13acee15671d4512fd5eab47ce94a40e1cdb8a72e0713f738c69a3ad71a5876a  -
{'polar weights': 40, 'Fischer single': 80, 'Fischer exchange': 120, 'roots': 884, 'contact determinant': 884, 'contact sum': 884, 'projection norm': 884, 'mass argument': 884, 'noise': 884, 'zero fine': 320, 'circle': 49, 'inverse': 49, 'phase': 49, 'singular quartet': 49, 'count': 80, 'log concavity': 80, 'dilation': 960, 'Young': 6720, 'radius': 6720, 'width cost': 28, 'terminal': 7}
Overlap complex remainder: 20655 exact checks passed
```

## Independent bordered Pfaffian diagnostic

Run this standalone Python block with `python3 -I -B -` and SymPy 1.14.0. For eight fine slots and four terminal tags, every even tag subset is evaluated by the corresponding principal Pfaffian retaining all eight fine coordinates. The matrix before restriction is

$$
 \begin{pmatrix}
 CD&-A^T\\ A&[\operatorname{diag}(0,c_bW_t^2)+(z-1)LEL]C^{-1}
 \end{pmatrix}.
$$

The auxiliary source Gaussian cancels. A separate sixteen-slot Pfaffian evaluates $p(M)$ with $\operatorname{Pf}(-C)=1$ in the fixture. The parameters are $b=9$, $h=1/2$, $\epsilon=9/16$ and $\sqrt s$ equal to zero or $2/3$. The real compression models the block algebra. The fixtures include an invertible mixed spectrum, image ranks zero, two and four at nonzero nullity, a kernel of one chirality and an entirely singular matrix. These are finite matrix tests outside the thermal size sequence.

For exact arithmetic the code checks the stronger fixture bounds using $1+c\le e^c$ for $c\ge0$ and $8\le e^3$. The mass ray has degree at most four by the determinant square. At most four powers of $z-1$ occur because the perturbing skew form has rank at most eight. The centered derivative stencil is therefore exact. The last test reports deliberate failures of the separate phase inequalities while requiring every paired comparison to pass. No gauge integration or asymptotic conclusion comes from the diagnostic.

```python
from collections import Counter
from functools import lru_cache
from itertools import product
from math import lcm,prod
from sympy import I,Matrix,Rational as Q,diag,eye,zeros,expand,Symbol,Poly,interpolate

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

def norm2(f):
    return sum((sq(t) for t in f.values()),Q(0))

J = Matrix([[0,1],[-1,0]])
C4 = diag(-J,J)
C = diag(C4,C4)
Ct = diag(C,C4)
G4 = diag(1,1,-1,-1)
G = diag(G4,G4)
Gt = diag(G,G4)
T = Matrix.vstack(Matrix.hstack(zeros(2),eye(2)),Matrix.hstack(-eye(2),zeros(2)))
eps,x = Q(9,16),Q(1,5)
def insertion(D,M):
    u = C*M
    border = Matrix.vstack(Matrix.hstack(C*D+u,u),Matrix.hstack(u,u-C))
    return grid(border,16).get(0,Q(0))

def run(name,D,N,Khi,Qm,w):
    s = w*w
    W = diag(2,2,Q(3,4),Q(3,4))
    M = s*eye(8)+x*Qm.T*Qm
    test('charge',D.T*C==C*D and D.H==G*D*G)
    test('circle',2*D.H*D==D+D.H and N*D==zeros(8))
    test('real rows',Qm*Qm.T==eye(4) and Qm*C==C4*Qm and Qm*G==G4*Qm)
    A = Matrix.vstack(w*eye(8),W*Qm/3)
    noise = diag(zeros(8),4*W**2/9)
    U = A*A.T+noise
    test('contact',U[:8,8:]==w*Qm.T*W/3 and U[8:,8:]==5*W**2/9)
    Z = A*Khi*A.T-diag(s*Khi,zeros(4))
    test('high',Gt*Z*Gt==-Z and Z[:8,:8]==zeros(8))
    d = (2*s*x*sum(t*t for t in Qm*Khi)+
         x*x*sum(t*t for t in Qm*Khi*Qm.T))/(2*(1-x)**2)
    test('cost',d<=2*(2*s*x+x*x)*4/(1-x)**2)
    g2 = norm2(grid(-U*Ct,0))
    test('Gaussian',g2**2==(eye(12)+U**2).det())
    p = insertion(D,5*M/4)
    test('positive',p>=0 and p**2==(D+(eye(8)-D)*(5*M/4)).det())
    ranks = {'regular':0,'visible':4,'hidden':0,'partial':2,'chiral':2,'full kernel':4}
    test('image',(Qm*N).rank()==ranks[name])
    t = Symbol('t')
    ray = Poly(interpolate([(j,insertion(D,j*M)) for j in range(5)],t),t)
    test('degree',ray.is_zero or ray.degree()<=(2 if not w else 4))
    test('polynomial',ray.eval(Q(5,4))==p and
         all(c>=0 and not k%2 for (k,),c in ray.terms()))
    y = Poly(sum(c*t**(k//2) for (k,),c in ray.terms()),t)
    for v in (Q(1,8),1,13):
        test('log concavity',y.diff().eval(v)**2>=y.eval(v)*y.diff().diff().eval(v))
    vals = {}
    for z in (-1,0,1,2,3,4,I,2-I):
        R = noise+(z-1)*Z
        F = grid(Matrix.vstack(Matrix.hstack(C*D,-A.T),Matrix.hstack(A,-R*Ct)),8)
        test('support',(not F)==(p==0))
        if N!=zeros(8):
            test('saturation',all(k.bit_count()>=N.rank() for k in F))
        if z==1:
            test('undilated',norm2(F)<=g2*insertion(D,M)**2)
        c = (1+1/eps)*d*sq(Q(0)+z-1)
        test('comparison',norm2(F)<=g2*p**2*(1+c)**2)
        vals[z]=F
    if p:
        mean = y.diff().eval(1)/y.eval(1)
        test('degree mean',0<=mean<=(2 if w else 1))
        masks = set().union(*vals.values())
        def cost(coeff):
            return sum(sq(sum(a*vals[z].get(i,Q(0)) for z,a in coeff.items()))
                       for i in masks)
        test('rank tail',cost({-1:-1,0:5,1:-10,2:10,3:-5,4:1})==0)
        scale = g2*y.eval(1)**2*d*(1+mean)
        deriv = cost({-1:1,0:-8,2:8,3:-1})/144
        test('derivative',deriv<=64*scale)
        if d*(1+mean)<=Q(1,4):
            test('difference',cost({0:1,1:-1})<=256*scale)
    if p and w and not N.rank():
        test('active',vals[0]!=vals[1])
    if N.rank() and N.rank()<8:
        Dp = (D+N/(1+3*I)).inv()-eye(8)
        Dn = (D+N/(1-3*I)).inv()-eye(8)
        test('opposite phases',G*Dp*G==-Dn and Dp.H==-Dp)
        test('fixed high',N*Khi==Khi*N==zeros(8))

D1 = (eye(4)+T).inv()
D2 = (eye(4)+2*T).inv()
H = diag(T,zeros(4))
Qm = Matrix.hstack(3*eye(4),4*eye(4))/5
Qa = Matrix.hstack(eye(4),zeros(4))
for w in (Q(0),Q(2,3)):
    run('regular',diag(D1,D2),zeros(8),H,Qm,w)
    run('visible',diag(D1,zeros(4)),diag(zeros(4),eye(4)),H,Qm,w)
    run('hidden',diag(D1,zeros(4)),diag(zeros(4),eye(4)),H,Qa,w)
    run('partial',diag(zeros(2),D1,zeros(2)),
        diag(eye(2),zeros(4),eye(2)),diag(zeros(2),T,zeros(2)),Qa,w)
    run('chiral',diag(zeros(2),eye(2),zeros(2),eye(2)),
        diag(eye(2),zeros(2),eye(2),zeros(2)),zeros(8),Qm,w)
    run('full kernel',zeros(8),eye(8),zeros(8),Qm,w)

# Chiral off-diagonal complex disturbance with opposite diagonal phases.
from sympy import kronecker_product as kron
U = diag(Q(3,4),Q(4,3))
J2 = diag(Q(4,5),Q(3,5))
test('polar',J2**2*(eye(2)+U**2)==eye(2))
unit = eye(2)
violations = 0
for r,z in product((0,1,3,17),(1,I,1+I,2-I)):
    factors = []
    ys = []
    for sign in (1,-1):
        Y = Matrix([[sign*I*r,z],[-z,0]])
        Y4 = kron(Y,eye(2))
        test('phase charge',Y4.T*C4==C4*Y4)
        ys.append(Y4)
        ratio = (unit+(U+Y).H*(U+Y)).det()/(unit+U**2).det()
        cost = (unit+J2*Y.H*J2*Y).det()
        factors.append(expand(ratio/cost))
        if not r:
            test('single',factors[-1]<=1)
        if factors[-1]>1:
            violations += 1
    if r==3 and z==1+I:
        print('Individual determinant ratios',factors)
    test('exchange',G4*ys[0]*G4==-ys[1])
    test('product',0<prod(factors)<=1)
test('phase needed',violations>0)
print(dict(count))
print('Individual phase inequalities violated',violations)
print(sum(count.values()),'independent exact checks passed')
```

```text
Individual determinant ratios [7681/6001, 3073/6001]
{'charge': 12, 'circle': 12, 'real rows': 12, 'contact': 12, 'high': 12, 'cost': 12, 'skew': 192, 'Gaussian': 12, 'positive': 12, 'image': 12, 'degree': 12, 'polynomial': 12, 'log concavity': 36, 'support': 96, 'comparison': 96, 'undilated': 12, 'degree mean': 8, 'rank tail': 8, 'derivative': 8, 'difference': 4, 'saturation': 80, 'opposite phases': 8, 'fixed high': 8, 'active': 1, 'polar': 1, 'phase charge': 32, 'single': 8, 'exchange': 16, 'product': 16, 'phase needed': 1}
Individual phase inequalities violated 6
763 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
