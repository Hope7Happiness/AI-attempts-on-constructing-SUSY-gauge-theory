# Independent technical review of the square-root rank estimate and the finite terminal test

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(6).** I found no blocking defect. The phase correction is common at each field, the finite lower test survives a singular massless operator, and the calibration costs are uniform for $12V\ge384R$. The original polynomial estimate also requires $Rsx\le1$. Absolute boundedness of the pure terminal integral in massless vacuum units remains open.

I authored neither reviewed file and made no contribution to this proof. I previously reviewed fine increment, mixed normalization, joint complex contact, contact variance, anisotropic weights, calibrated samples, exterior marks and mark covariance. My geometric transport work on separate spectral counts is outside this proof. Joint complex contact supplies the exact full divisor and the positive envelope. Mixed normalization carries forward the [fine increment proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7690752824). I checked the additional phase estimate, finite test, extension of the complement calibration to growing rank, and return to the terminal divisor.

## Immutable inputs

The reviewed commit adds exactly the first two files. All project paths are relative to `n1/research/overlap_adjoint_20261205`. The other project files agree with both the sole parent and input main. SHA-256 uses raw Git payloads without headers. The last two rows give [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) identifiers checked against the project manifest and the SHA-256 values recorded in the pinned joint complex contact review. The donor blobs are absent from this project object store. I used the project’s full-operator audit for the adjoint thermal seam. This review used no remote retrieval or Lean build.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `7a038c7d8093a3654e7c7b6b8106b8771df52725` | `1da4d2dc81607fae2875fcb7d0318c365e132283` | `df6e9b95c2852af82a69dc00f3150e2c669fac80b9ad2a1c900147bb35df0f82` | `5217718076c71034d354585c16d48236f90d07fcb621613782e0d7573c4ccea2` |
| Sole parent | `373db60f1a53bc1e80090ac834f814576dc222d0` | `7119a6a41953b2bf1e14380e5183bbe888f3c854` | `536ac477171165c3f39460441ea7e911ff77680414a7a250adb51883ee58aaec` | `a8769d643b4410b5b6b7fc7c29e617697f0bee3aeecb74903bc9b85af6a2756c` |
| Reviewed | `7cc49ceac25ca640de589239ec80cf017df7075e` | `2a9ad7c25178f018d422f87c2e74aeeab7409380` | `18e9347e46862439fb875e0f2718a9faa34a34cb37ac0d841a452dace7a65e36` | `1a495df0575ac3b372a9aec24b12609b66bf4a6b963ee389f10fb7574df78f47` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_joint_displacement_dec14.md` | `8d0205c3f1a386712c93fa959864014de742af88` | `2c13107c3ee77654c1dfcb45fff10bf2bc12ac6be2ee3450691228d0f1f4ad9d` |
| `check_overlap_joint_displacement_dec14.py` | `861ea384d92d99ae2fa285546110bfebc427c9b6` | `42401e108802aa68a5da8bd066894267dba6adc88821c66f0b11889aebc4cf10` |
| `overlap_joint_complex_contact_dec14.md` | `3747304b6640e4e8f13cf361193d6b7e5b6367ec` | `47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d` |
| `overlap_mixed_normalization_dec14.md` | `08012032d23edca6f72ad207a18ce7b22dd0fdd8` | `105e847dce17f49f1b74b9b705c88a76615e3e850cf8a00da7b42a45fb2c4383` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` | `a1b38d1114ef4eae8ea8e407732327e8752cd962f0400834d154b8d17e490921` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` | `325488ab1dd0d24a08da6d3f9e08f562961e9773138f9fc70de848f292681c6c` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_fine_increment_dec14.md` | `ba30cc1a942e39e8998ca94dd7765e696ee681a3` | `21fff6b199f92da535a0307212310fdd57c3967af0f185d32418c6da881276e5` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `overlap_joint_complex_contact_dec14_review.md` | `35741f68ae12296ea6fc2cc867057075662e82ce` | `8c720af58834c926324025d6b9ffd3ee46d848e7f879eee7c76787ceb3de5ae3` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## The phase error in (1) and (3)

At fixed links I keep the positive Majorana exponent, auxiliary division by $\operatorname{Pf}(-C)$ for charge $C$, periodic gauge and spatial spin, antiperiodic spin time and the given smooth collar. The tested projection $P=Q^TQ$ extends by the spin identity. In the completed real frame joint complex contact (1)–(4) gives $J=|p(M)|$ with the full contact, including both independent fine lists and the mixed factors. This identity is undivided by the fieldwise vacuum. The massless operator $D$ can be singular.

For width $b$ put $x=2/(b+1)$, $d=1-x$. At squared fine weight $0\le s\le x$ and pair contact value $t\ge0$ the positive chirality mass is $\ell_s(t)$, the negative one its conjugate. With $f=d+x/(1+it)$ and $\rho=(1+t^2)^{-1/2}$, subtraction gives

$$
\begin{aligned}
\ell_s(t)-\ell_0(t)&=\frac{s f^2}{1+i s f},
&\ell_0(t)&=\frac{xt}{1+it},\\
c&=\frac{\ell_s(\infty)}{\ell_0(\infty)}
 =\frac{x+i s d}{x(1+i s d)},
& |c|^2&=1+\frac{(s/x)^2d^2(1-x^2)}{1+s^2d^2}.
\end{aligned}
$$

Use $it/(1+it)=1-1/(1+it)$ in $(c-1)\ell_0$. Since $|f-d|=x\rho$, $|f|\le1$ and $\operatorname{Im}f\le0$,

$$
\begin{aligned}
\ell_s-c\ell_0
&=s\left[\frac{(f-d)(f+d+i s f d)}{(1+i s f)(1+i s d)}
        +\frac{d^2}{(1+i s d)(1+it)}\right],\\
|\ell_s-c\ell_0|&\le s\rho[x(2+s)+d^2]\le3s\rho.
\end{aligned}
$$

Thus the stated $4$ suffices. For $R$ tested charge pairs write $u=R(s/x)^2$. Both $|c|$ and $|\ell_s|/x$ are at most $e^{(s/x)^2}$, the latter from $|\ell_s|^2\le x^2+2s^2$. For an ordered pure terminal product of $k\le R$ factors, the preceding replacements have moduli $x|c|\sqrt{1-\rho_i^2}$. The scalar square sum is

$$
\sum_{\substack{1\le j\le k\\\mathrm{ordered\ factors}}}
\rho_j^2\prod_{i<j}(1-\rho_i^2)=1-\prod_{i=1}^k(1-\rho_i^2)\le1.
$$

Cauchy–Schwarz bounds the total product error by $4(s/x)x^k e^u\sqrt{k}$. The constant product has zero error. In occupation (1) there are $3V$ positive reference lines at volume $V=N^4$ and $\operatorname{rank}_{\mathbb H}\Pi$ occupied lines for the positive Wilson projection $\Pi$. Subtracting their shared lines in both counts fixes the positive minus negative mismatch count. The phase of all the replacements together is

$$
(c/|c|)^{3V-\operatorname{rank}_{\mathbb H}\Pi}.
$$

This holds even for unequal ranks and different pure terminal degrees. Only the replacement phase is removed in the modulus. The factor left on each monomial satisfies $0\le |c|^k-1\le e^u-1$.

With $m_s=|\ell_s(0)|=s/\sqrt{1+s^2}$, $H=p(xP+m_s(1-P))$ and $p_*=p(xP)$, multiaffinity and coefficient positivity give $J\le e^u H$. Terms involving the complement vanish at zero fine weight and at $s$ cost at most $e^u(H-p_*)$. The preceding two errors cost $(4\sqrt u\,e^u+e^u-1)p_*$. The reverse triangle inequality gives (1) at identical terminal weights, including zero entries and fields with $p_*=0$.

## Finite determinant lower bound and rank dependence

For a common $t>0$ the squared denominator $D_t$ and the real and imaginary numerators satisfy

$$
\begin{aligned}
D_t&=1+t^2+2sxt+s^2(1+d^2t^2),\\
D_t\operatorname{Re}\ell_s(t)&=s+xt+s d^2t^2,\\
-D_t\operatorname{Im}\ell_s(t)&=s^2+2sxt+(x+s^2d^2)t^2.
\end{aligned}
$$

Rotate all positive masses by $\overline{\ell_s(t)}/|\ell_s(t)|$ and all negative ones by the conjugate. The same mismatch count preserves $|p|$. The positive complementary mass becomes $z+iv$ with $z\ge0$ since both initial masses lie in the closed fourth quadrant.

By charge transpose, $p(M)^2=\det[D+(1-D)M]$. Normality and $D^\dagger=\Gamma D\Gamma$ for chirality $\Gamma$ make $\ker(1-D)$ reducing and chirality invariant. Its determinant rows are identity rows, so compression of $M$ to the orthogonal complement is valid even if $P$ mixes these spaces. On the retained space factor out $1-D$ and multiply by $\Gamma$. The real-mass matrix $B$ and the compressed complementary form $A$ are

$$
B=\Gamma(1-D)^{-1}D+\Gamma[|\ell_s(t)|P+z(1-P)]=B^\dagger,
\qquad A=1-P\ge0,
$$

where masses and $A$ denote compressions. The imaginary change is $ivA$ because $\Gamma^2=1$ and $P$ commutes with $\Gamma$. At invertible $B$, for real eigenvalues $\lambda_j$ of $A^{1/2}B^{-1}A^{1/2}$,

$$
\frac{|\det(B+ivA)|^2}{|\det B|^2}
=\prod_{j\ \mathrm{eigenvalues}}(1+v^2\lambda_j^2)\ge1.
$$

Continuity gives the undivided inequality at singular $B$. Taking square roots, dropping $z$ by positivity and using $D_t\ge1+t^2$ gives

$$
\begin{aligned}
|\ell_s(t)|^2
&=1-\frac{1+(1-x^2)t^2}{D_t}\ge\frac{x^2 t^2}{1+t^2},\\
J&\ge p(|\ell_s(t)|P+z(1-P))
 \ge p(|\ell_s(t)|P)\ge(1+t^{-2})^{-R/2}p_*.
\end{aligned}
$$

This proves (2). In the balanced projection example with even $R$, $D=0$ on the tested pairs and $D=1$ off them. Thus $p_*=x^R$ and $J=|\ell_s(t)|^R$. Differentiating the displayed modulus,

$$
\begin{aligned}
\left.\partial_s|\ell_s(t)|^2\right|_{s=0}
 &=\frac{2xt[1+(1-x^2)t^2]}{(1+t^2)^2},\\
\left.\frac{\partial_s J}{p_*}\right|_{s=0,\ t=\sqrt R}
 &=(1+1/R)^{-R/2}\frac{\sqrt R}{x}\left(1-\frac{x^2R}{1+R}\right)
 \ge\frac{3e^{-1/2}\sqrt R}{4x}\qquad (x\le1/2).
\end{aligned}
$$

This gives algebraic sharpness. Gauge realizability of this example is unnecessary.

## Uniform calibration in (4) and the finite test in (5)

Let $n=12V$ be the complex dimension. For complementary mass $0<m\le x$ use the matrices of fixed complement §2,

$$
W=xP+m(1-P),\quad Z=D+(1-D)W,\quad
K=Z^{-1}(1-D),\quad L=W^{1/2}KW^{1/2}.
$$

The positive mass polynomial dominates its strictly positive homogeneous value at $m$, so $Z$ is invertible. The overlap circle gives

$$
Z(K+K^\dagger)Z^\dagger=2(1-D)W(1-D)^\dagger,\qquad
\operatorname{Re}L=LL^\dagger.
$$

The derivative $m\,\partial_m\log\sqrt{\det Z}$ gives the fixed-field mean of complementary degree $B$ as $\tfrac12\operatorname{Tr}[(1-P)\operatorname{Re}L]$. On $\ker P$ the compression of $L$ is that of $mK$. Changing the terminal mass from $m$ to $x$ changes $Z$ by rank at most $2R$, its inverse and $K$ by rank at most $2R$, and $\operatorname{Re}(mK)$ by rank at most $4R$. Intersect its difference kernel with $\ker P$. This costs at most $6R$ dimensions. At homogeneous mass,

$$
\operatorname{Re}(mK)=\frac{m^2(1-D^\dagger D)}{D^\dagger D+m^2(1-D^\dagger D)}
\ge m^2D^\dagger D(1-D^\dagger D).
$$

The bulk trace for $D^\dagger D(1-D^\dagger D)$ is at least $n/128$ and its norm is at most $1/4$. Positivity on the remaining directions gives, also after mixing fields,

$$
\mathbb E B\ge\frac{m^2}{2}\left(\frac n{128}-\frac{6R}{4}\right)
\ge \frac{nm^2}{512}\qquad(n\ge384R).
$$

At equality the last step is exact. Since $R\le6V/b^4$, $b\ge9$ suffices. At $m=x$, $x\ge1/b\ge32/N$ gives $\mathbb E B\ge24N^2$. At $m=0$ the mean vanishes. The positive massless integral $Z_0$ keeps the event $B=0$ of positive probability, and the trace forces positive probability of $B>0$ at every positive mass. Thus $m\,\partial_m\mathbb E B=\operatorname{Var}B>0$. The old restriction $\lambda\le1/(4R)$ for terminal count estimates is unused here.

At the unique solution $\mathbb E B=\lambda$ for $0<\lambda\le1/2$ the squared fine weight $s=m/\sqrt{1-m^2}$ satisfies

$$
Vm^2\le(512/12)\lambda,\qquad
s^2\le2m^2\le x^2,\qquad
6Vs^2\le512\lambda,\qquad
u=R(s/x)^2\le512\lambda/b^2.
$$

The first estimate and $x\ge32/N$ ensure the second for all sufficiently large $N$ uniformly in $\lambda$. The probability of $B>0$ is at most $\lambda$. Hence for the normalized pure terminal integral $T=\int p_*\,d\mu_\beta/Z_0$,

$$
1-\lambda\le\frac{T}{\int H\,d\mu_\beta/Z_0}\le1.
$$

At $s_b=(1+b^{-1})/2$, the finite weight $W_*=(R/\lambda)^{1/4}/\sqrt{s_b}$ gives $t=\sqrt{R/\lambda}$. Its factor in (2) is $(1+\lambda/R)^{-R/2}\ge e^{-\lambda/2}$. Equation (1) now gives

$$
\begin{aligned}
e^{-\lambda/2}T
&\le \int J(s,W_*)\,\frac{d\mu_\beta}{Z_0}
\le \int\sup_{W_t}J(s,W_t)\,\frac{d\mu_\beta}{Z_0}
\le\frac{e^{512\lambda/b^2}}{1-\lambda}T,\\
\int\sup_{W_t}|J(s,W_t)-J(0,W_t)|\,\frac{d\mu_\beta}{Z_0}
&\le\left[\frac{e^u\lambda}{1-\lambda}+e^u-1+4\sqrt u\,e^u\right]T.
\end{aligned}
$$

This implies (5) since $u\le256$. Decreasing $s$ decreases the envelope $H$ and $u$, and (2) stays valid. At finite cutoff continuity permits the same pointwise suprema over a countable dense set of weights. No supremum is moved outside a gauge integral.

## Original polynomial increment in (6)

The auxiliary contribution to $\|G\|_1/\|G_t\|_1$ is $(1+s^2)^{3V}$. Each of $2R$ tested complex coordinates replaces one fine fourth-power factor by $D_t/(1+t^2)$. Thus

$$
\begin{aligned}
\left(\frac{\|G\|_1}{\|G_t\|_1}\right)^4
 &=(1+s^2)^{12V}(1+s^2)^{12V-2R}
 \prod_{j\ \mathrm{tested\ pairs}}\left(\frac{D_{t_j}}{1+t_j^2}\right)^2,\\
1&\le\frac{D_t}{1+t^2}\le1+s^2+sx,\\
0&\le\log\frac{\|G\|_1}{\|G_t\|_1}\le6Vs^2+Rsx/2.
\end{aligned}
$$

For $Rsx\le1$ the excess of this norm ratio above one is bounded by $C(\lambda+Rsx)$ with a rank-independent constant $C$. Use $D(s)$ and $I(s)$ of mixed normalization §1 for the integrated suprema of the change of norms and the norm of the change, respectively, in pure terminal contact units. Adding the excess times $J(s,W_t)$ to the displacement in (5) gives

$$
D(s)\le CT(\lambda+\sqrt\lambda/b+Rsx).
$$

The zero fine degree component of $F(s,W_t)$ equals $F(0,W_t)$. Orthogonality gives

$$
\|F(s,W_t)-F(0,W_t)\|_1^2
=(\|F(s,W_t)\|_1-\|F(0,W_t)\|_1)
 (\|F(s,W_t)\|_1+\|F(0,W_t)\|_1).
$$

Take pointwise suprema after division by $\|G_t\|_1^2$. Since $J(0,W_t)\le p_*$, integral Cauchy–Schwarz gives

$$
I(s)\le\sqrt{D(s)[2T+D(s)]}
\le CT(\lambda+\sqrt\lambda/b+Rsx)^{1/2}.
$$

Finally $x\le2/b$, $R\le6V/b^4$ and $s^2\le(1024/12)\lambda/V$ give

$$
Rsx\le64\sqrt3\,\sqrt\lambda\,N^2/b^5.
$$

Thus for $b\ge N^{2/5}$ and sufficiently small $\lambda$, (6) costs at most $CT\lambda^{1/4}$. The constant is uniform in rank. The estimate remains relative to $T$.

## Reproduction

Run from the project repository with Python 3.13.2 and SymPy 1.14.0. Strict KaTeX 0.16.21 parsed 11 displayed and 126 inline formulas in the manuscript. The submitted checker exercises rational scalar words, two-line projection models, the derivative, cutoff arithmetic and positive polynomial laws.

```sh
rev=7cc49ceac25ca640de589239ec80cf017df7075e
sub=n1/research/overlap_adjoint_20261205
base=7a038c7d8093a3654e7c7b6b8106b8771df52725
git show -s --format='%H %T %P' "$rev" "$rev^" "$base"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_joint_displacement_dec14.md check_overlap_joint_displacement_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_joint_displacement_dec14.py" | python3 -I -B -
```

```text
7cc49ceac25ca640de589239ec80cf017df7075e 2a9ad7c25178f018d422f87c2e74aeeab7409380 373db60f1a53bc1e80090ac834f814576dc222d0
373db60f1a53bc1e80090ac834f814576dc222d0 7119a6a41953b2bf1e14380e5183bbe888f3c854 7a038c7d8093a3654e7c7b6b8106b8771df52725
7a038c7d8093a3654e7c7b6b8106b8771df52725 1da4d2dc81607fae2875fcb7d0318c365e132283 a7e00ea4427c90e33eaa3c53b194677e96f262bc 79160fa727b6967afc22a7e270e0c56a7b3e6f55
A n1/research/overlap_adjoint_20261205/check_overlap_joint_displacement_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_joint_displacement_dec14.md
8d0205c3f1a386712c93fa959864014de742af88
2c13107c3ee77654c1dfcb45fff10bf2bc12ac6be2ee3450691228d0f1f4ad9d  -
861ea384d92d99ae2fa285546110bfebc427c9b6
42401e108802aa68a5da8bd066894267dba6adc88821c66f0b11889aebc4cf10  -
{'mass': 138, 'phase': 138, 'dominance': 138, 'quadrant': 138, 'shift': 138, 'error': 138, 'contact': 138, 'whole word': 1920, 'telescoping': 1920, 'squares': 1920, 'mixed lower': 576, 'upper': 576, 'sharp scale': 297, 'rank': 297, 'finite test': 297, 'bulk': 320, 'variance': 495, 'no marks': 495, 'ratio': 336}
total 10415
```

## Independent exact diagnostic

Run the following block with `python3 -I -B -`. It computes the occupation law from full complex minors of rational quaternionic frames on eight lines. In the code `P` is the positive chirality projection and `T` the tested projection. The rank-two models include a singular $D$ with a tested projection that mixes the removed and retained spaces. One model has no pure terminal support. A nonorthogonal frame of the retained space tests the determinant with both Gram factors. The phase error, mixed terms and residual modulus use the rational bound $(1+(s/x)^2)^R\le e^u$.

To test $n=384R$, pad each supported model with homogeneous quartets at $D^\dagger D=1/2$, each contributing $(1+m^2)/2$ to the polynomial, then take one, three and eight copies. With $x=1/2$ the corresponding width is $b=3$. These are finite algebraic diagnostics. They do not establish a gauge realization or an absolute interacting normalization.

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod
from sympy.polys.domains import QQ_I as C
from sympy.polys.matrices import DomainMatrix as DM

counts = Counter()
def test(key,ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1

def real(z):
    if z.y:
        raise AssertionError(z)
    return Q(str(z.x))

def bar(z):
    return C(z.x,-z.y)

def sq(z):
    return real(z*bar(z))

def mat(a):
    return DM(a,(len(a),len(a[0])),C)

def adj(A):
    return mat([[bar(z) for z in c] for c in zip(*A.to_list())])

def trace(A):
    return real(sum(row[i] for i,row in enumerate(A.to_list())))

def re(A):
    return (A+adj(A))*C(Q(1,2))

I = range(16)
lines = range(8)
positive = set(range(4))
terminal = {0,1,2,4,5,6}
R = len(terminal)
def projector(S):
    return mat([[C(int(i==j and i//2 in S)) for j in I] for i in I])

E,P,T = map(projector,(lines,positive,terminal))
gamma = P*C(2)-E
def frame(r,drop):
    rows = []
    for i in lines:
        top,bot = [],[]
        for j in range(r):
            if i<r or i==drop:
                a,b = C(int(i==j and i!=drop)),C(0)
            else:
                a = C(1+(i+2*j)%5,(i*j+2)%5-2)
                b = C(i-3*j+1,(2*i+j)%7-4)
            top.extend((a,b))
            bot.extend((-bar(b),bar(a)))
        rows.extend((top,bot))
    B = mat(rows)
    G = adj(B)*B
    pi = B*G.inv()*adj(B)
    D = P*pi+(E-P)*(E-pi)
    test('circle',D+adj(D)==adj(D)*D*C(2) and gamma*D*gamma==adj(D))
    weights = {}
    for S in combinations(lines,r):
        val = real(B.extract([2*i+j for i in S for j in (0,1)],range(2*r)).det())
        test('minors',val>=0)
        if val:
            weights[frozenset(S)^positive] = val
    z = sum(weights.values())
    test('minors',z*z==real(G.det()))
    return D,{b:w/z for b,w in weights.items()}

def poly(w,values):
    return sum((C(p)*prod((values[i] for i in b),start=C(1)) for b,p in w.items()),C(0))

def mass(w,A,x,m):
    return sum(p*x**len(b&A)*m**len(b-A) for b,p in w.items())

def det_test(D,w,r):
    # Use a nonorthogonal column frame of ran(1-D), retaining its Gram matrix.
    piv = (E-D).rref()[1]
    V = (E-D).extract(I,piv)
    G = adj(V)*V
    proj = V*G.inv()*adj(V)
    if r==2:
        test('removed',T*proj!=proj*T and D.det()==C(0))
    test('removed',gamma*proj==proj*gamma and proj*(E-D)==E-D)
    L = adj(V)*(E-D)*V
    K = adj(V)*gamma*V*L.inv()*adj(V)*D*V
    A = adj(V)*(E-T)*V
    test('compression',K==adj(K) and A==adj(A))
    for y,z,v in [(Q(1,2),Q(0),Q(2,3)), (Q(2,5),Q(1,9),Q(-3,7))]:
        B = K+adj(V)*gamma*(T*C(y)+(E-T)*C(z))*V
        det = (B+A*C(0,v)).det()
        test('lower determinant',sq(det)>=sq(B.det()))
        a = poly(w,[C(y) if i in terminal else C(z,v if i<4 else -v) for i in lines])
        test('Gram factors',sq(a)**2*sq(G.det())**2==sq(L.det())*sq(det))

def ell(x,s,t):
    return C(s+x*t,s*(1-x)*t)/C(1-s*(1-x)*t,s+t)

def phase_tests(w,r,drop):
    pure = {b:p for b,p in w.items() if b<=terminal}
    test('support',bool(pure)==(drop is None))
    if pure:
        test('different degrees',len({len(b) for b in pure})>=2)
    for b in pure:
        test('common rank',len(b&positive)-len(b-positive)==4-r)
    for x,j in product((Q(1),Q(1,2),Q(1,5)),(0,13,73,271)):
        s,m = (Q(2*j,j*j-1),Q(2*j,j*j+1)) if j else (Q(0),Q(0))
        q = s/x
        test('scale',m*m*(1+s*s)==s*s and 0<=s<=x)
        H = mass(w,terminal,x,m)
        top = mass(w,terminal,x,0)
        cap = (1+q*q)**R
        c = C(x,s*(1-x))/C(x,x*s*(1-x))
        phase = c**(4-r)/C(sq(c)**((4-r)//2))
        test('phase',sq(phase)==1 and 1<=sq(c)<=(1+q*q)**2)
        for k in range(8):
            t = [Q((i*i+5*k+3*i)%13,k+1) if i in terminal else Q(0) for i in lines]
            def vals(v,scale):
                z = [scale*ell(x,v,a) for a in t]
                return [a if i<4 else bar(a) for i,a in enumerate(z)]
            full = poly(w,vals(s,C(1)))
            a = poly(pure,vals(s,C(1)))
            b = poly(pure,vals(Q(0),c))
            d = poly(w,vals(Q(0),C(1)))
            test('mixed',sq(full-a)<=cap**2*(H-top)**2)
            test('terminal',sq(a-b)<=16*R*q*q*cap**2*top**2)
            test('modulus',sq(b-phase*d)<=(cap-1)**2*top**2)
            test('upper',sq(full)<=cap**2*H**2)
        for t in (Q(1,9),Q(7,3),Q(244)):
            u,v = ell(x,s,t),ell(x,s,Q(0))
            z = [u if i in terminal else v for i in lines]
            full = poly(w,[a if i<4 else bar(a) for i,a in enumerate(z)])
            # Even total degree makes all powers of |u|^2 integral.
            h = Q(str((v*bar(u)).x))
            y = sum(p*sq(u)**((len(b&terminal)-len(b-terminal))//2)*
                    h**len(b-terminal) for b,p in w.items())
            test('finite removal',h>=0 and sq(full)>=y*y)
            test('finite test',y*y>=top*top*(t*t/(1+t*t))**R)

def ranks(D,w):
    x,m = Q(1,2),Q(1,17)
    K0 = (D+(E-D)*C(m)).inv()*(E-D)
    for A in ({0},{0,4},terminal):
        U = projector(A)
        W = U*C(x)+(E-U)*C(m)
        K = (D+(E-D)*W).inv()*(E-D)
        test('positive derivative',re(K)==K*W*adj(K))
        test('rank change',(K-K0).rank()<=2*len(A))
        test('real rank',re(K-K0).rank()<=4*len(A))
        mean = sum(p*x**len(b&A)*m**len(b-A)*len(b-A) for b,p in w.items())
        test('trace',mean==mass(w,A,x,m)*m*trace((E-U)*re(K))/2)

def calibration(w):
    # Pad the 16-dimensional core with homogeneous quartets having
    # D^dagger D = 1/2. Repeat the padded core to change rank.
    x = Q(1,2)
    extra = (384*R-16)//4
    for j,copies in product((1024,4096),(1,3,8)):
        m,s = Q(2*j,j*j+1),Q(2*j,j*j-1)
        den = mass(w,terminal,x,m)
        vals = [(len(b-terminal),p*x**len(b&terminal)*m**len(b-terminal)/den)
                for b,p in w.items()]
        mean = sum(d*p for d,p in vals)
        var = sum((d-mean)**2*p for d,p in vals)
        lam = copies*(mean+extra*2*m*m/(1+m*m))
        var = copies*(var+extra*4*m*m/(1+m*m)**2)
        total = copies*R
        n = copies*(16+4*extra)
        volume = n//12
        test('padding',n==384*total and copies*extra>=Q(n,128))
        test('calibration',0<lam<=Q(1,2) and var>0)
        test('bulk',m*m*(Q(n,128)-Q(6*total,4))/2==n*m*m/512<=lam)
        test('uniform',total*(s/x)**2<=512*lam/9 and 6*volume*s*s<=512*lam)
        ratio = (den/mass(w,terminal,x,0)*(1+m*m)**extra)**copies
        test('no complementary marks',1<=ratio<=1/(1-lam))

for r,drop in ((2,None),(4,None),(2,3)):
    D,w = frame(r,drop)
    det_test(D,w,r)
    phase_tests(w,r,drop)
    ranks(D,w)
    if drop is None:
        calibration(w)

for x,j in product((Q(1,2),Q(1,5),Q(1,14)),range(1,15)):
    t = 2*j
    k = t*t
    # Differentiate the quotient for |ell|^2 by the quotient rule.
    base = x*x*t*t/(1+t*t)
    deriv = (2*x*t*(1+t*t)-2*x*t*x*x*t*t)/(1+t*t)**2
    slope = k*deriv/(2*base)
    test('sharp',slope==t/x*(1-x*x*k/(1+k)) and 4*x*slope>=3*t)

# Contact coefficients for one tested physical pair and one auxiliary pair.
for x,s,t in product((Q(1),Q(1,2),Q(1,5)),(Q(0),Q(1,8),Q(1,2)),(0,Q(2,3),1,7)):
    new = s*s+2*s*x*t+(s*t*(1-x))**2
    old = 1+t*t
    norm = (old+new)*(1+s*s)
    test('fine orthogonality',norm-old==new*(1+s*s)+s*s*old)
    test('contact factor',old<=old+new<=old*(1+s*s+s*x))
print(dict(counts))
print(sum(counts.values()),"independent exact checks passed")
```

```text
{'circle': 3, 'minors': 129, 'removed': 5, 'compression': 3, 'lower determinant': 6, 'Gram factors': 6, 'support': 3, 'different degrees': 2, 'common rank': 26, 'scale': 36, 'phase': 36, 'mixed': 288, 'terminal': 288, 'modulus': 288, 'upper': 288, 'finite removal': 108, 'finite test': 108, 'positive derivative': 9, 'rank change': 9, 'real rank': 9, 'trace': 9, 'padding': 12, 'calibration': 12, 'bulk': 12, 'uniform': 12, 'no complementary marks': 12, 'sharp': 42, 'fine orthogonality': 36, 'contact factor': 36}
1833 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
