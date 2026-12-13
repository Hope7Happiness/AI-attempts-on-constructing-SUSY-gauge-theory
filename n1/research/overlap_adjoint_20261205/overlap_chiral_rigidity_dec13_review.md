# Technical review of chiral rigidity on the common spectral interval

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proofs and checkers by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted rigidity (1)–(5) and the spectral interval supplier (1)–(5). No blocking, major or minor error found.** The implication assumes sufficiently large terminal normalization at fixed terminal rank. The common event carries the stated probabilities in the tilted gauge laws and pure terminal degree law.

| Revision | Commit | Tree |
|---|---|---|
| Input main | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| Direct parent and interval proof | `e07280b530d780df146fa2cbbcc2041e9310115d` | `cba3fc859bfc04481629985a41499c8483af61b4` |
| [Reviewed rigidity proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/525666197dfa1fbedf543b39ba0702ec574d8e46) | `525666197dfa1fbedf543b39ba0702ec574d8e46` | `242888f6327317538eb199a7012f2cb3db610141` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_chiral_rigidity_dec13.md` | `714071c0ce7a4c04f52614e82ee29628075c925f` |
| `check_overlap_chiral_rigidity_dec13.py` | `fa3a0f100829f8ce7b1f03d13e97509c03efd2f6` |
| `overlap_spectral_interval_dec13.md` | `b1d5ba1e4c1e8facc0182f3bf16a91d7c6303d33` |
| `check_overlap_spectral_interval_dec13.py` | `163d472c0b1cb51ce551673935f68b565de6afd4` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` |
| `overlap_positive_parity_dec13.md` | `f5797f932f97a270f5c3004fd7a3e1e85243bf88` |
| `overlap_all_width_pair_bounds_dec13.md` | `ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |

All three direct and four interval proof pins agree with the parent and reviewed trees. The direct diff adds only the rigidity proof and checker.

## One event and its domains

Retain the full thermal adjoint half overlap $D$, positive Majorana exponent, original smooth gauge collar $d\mu_\beta$, periodic links and space, antiperiodic time spin, $N=32b$, $b=3^j\ge3$ and $\beta/\log N$ in a compact positive interval. At masses $x_b s,x_b t$ with $x_b=2/(b+1)$ on the transported projection $Q_b^TQ_b$ of rank $r=2R=12\cdot32^4$ and its complement, the powers $A,B$ in $H_U(s,t)$ have even total and $A\le R$. The gauge integral is $H_b$, the vacuum $Z_0=H_b(0,0)>0$.

For the homogeneous mean-one calibration $u$, the derivative of the total mean in $\log u$ is its variance, positive by the vacuum and positive-degree terms. The bulk lower bound at $x_b$ exceeds one eventually. Hence $0<u<1$ exists uniquely. Evenness yields $\Pr_{u,u}(A+B>0)\le1/2$, so $H_b(u,u)\le2Z_0$.

Put $L_0=\log(H_b(1,0)/Z_0)$, $d=L_0/[16R(R/2+1)]$ and $\epsilon=e^{-d}$. For the pure coefficients $h_{i,U}=[s^i]H_U(s,0)$ let $h_i$ be their gauge integrals. The maximum of $\log(h_i/Z_0)+i\log s$ over positive coefficients has at most $R/2+1$ pieces on a log interval of length $L_0/(4R)$ between $-L_0/(2R)$ and $-L_0/(4R)$. A piece of length at least $4d$ supplies a central interval $[s_-,s_+]$ of log length $2d$. Its winning degree $k$ has slope gap at least two to each competitor. Thus throughout the interval

$$
 h_i s^i\le\epsilon^2 h_k s^k\quad(i\ne k),\qquad
 (1+R\epsilon^2/2)h_k s^k\ge H_b(s,0)\ge e^{L_0/2} Z_0 .
$$

This excludes $k=0$ for large $L_0$. For $B>0$, parity at $B=1$ and $R\le2(R-1)$ otherwise give $A+B\le RB$. Hence for $t\le u^R$, $s^A t^B\le u^{A+B}$. All such terms together cost at most $H_b(u,u)-Z_0\le Z_0$. The relative integrated remainder is therefore at most $C_r\epsilon^2$.

For $\nu_k$ of density $h_{k,U}/h_k$ against $d\mu_\beta$, the field remainder $E_U=H_U(s,t)/(h_{k,U}s^k)-1$ has mean at most that same bound. Dropping fields with $h_{k,U}=0$ here only lowers the integral. Markov's inequality at the two points $(s_\pm,u^R)$ gives one event of probability at least $1-C_r\epsilon$ with $h_{k,U}>0$ and both remainders at most $\epsilon$. Each tilted gauge law contains $\nu_k$ with weight $h_k s^k/H_b(s,t)\ge1-C_r\epsilon^2$. This transfers the probability bound, including at $t=0$. Convexity in $\log s$ and monotonicity in $t$ give the field estimate on the entire rectangle without a union over masses.

## Homogeneous amplitudes on that event

For $0<m\le x_b u^R$, $w=m/x_b$ satisfies $w\le u^R\le2e^{-L_0}\le s_-/2$ since $H_b(u,u)\ge u^R H_b(1,0)$. At $t=w$, coefficient positivity bounds the complex remainder on $s_-\le|y|\le s_+$ by $\epsilon h_{k,U}|y|^k$. Rouché gives exactly $k$ inner roots and none in the annulus. For $D_m=D+m(1-D)$ use positive parity (3)–(4). Each nonzero eigenvalue $\xi_i$ of $B_m=Q_b(1-D)D_m^{-1}Q_b^T$, once per algebraic pair, gives root $w-1/(x_b\xi_i)$. Thus $2k$ eigenvalues of $x_b B_m$ have modulus at least $1/(s_-+w)$ and the rest at most $1/(s_+-w)$, including zeros.

Accretivity passes to invariant restrictions and their inverses. In triangular form every strict upper entry has modulus at most twice the largest eigenvalue modulus by the two-dimensional Hermitian minors. Thus the inverse on the large generalized eigenspace has norm at most $2r(s_-+w)$ and the direct restriction on the small one at most $2r/(s_+-w)$. Apply singular min–max separately. The ordered covariance is $-s_b[1+(1-m)x_b B_m]C^{-1}$ with unitary charge $C$ and $s_b=(1+b^{-1})/2$. Accretivity prevents loss from the identity on the large subspace. The paired singular amplitudes obey

$$
 \ell_k\ge\frac{s_b(1-m)}{2r(s_-+w)}\ge\frac1{12r s_-},
 \qquad
 \ell_{k+1}\le1+\frac{2r}{s_+-w}\le\frac{1+4r}{s_+}.
$$

Use $\ell_{R+1}=0$ at saturation. Skew unitary congruence attains the leading pair product, and the exterior determinant bounds every ordered compression by the same product after taking the square root. These conclusions hold on the event simultaneously for the indicated homogeneous masses. Its probability under the homogeneous gauge law is not estimated.

## Quaternionic rotations and one projection for all masses

Use the occupation antiunitary $v\mapsto\mathrm{spinJ}\,\bar v$, of square $-1$, which commutes with the Hermitian Wilson kernel. Since $C=-\mathrm{spinJ}\,\mathrm{chir}$, pairing by $C\bar v$ gives the same line within each fixed chirality, up to a sign on the partner. The argument needs no full-space commutation of $C$ followed by conjugation with the Wilson projection. Quaternionic Hermitian trace is half the complex trace, and the Moore determinant is the nonnegative square root of the complex determinant.

At $s_-\le s\le s_+$, $0<t\le u^R$, the tilted occupation projection $\Pi'$ comes from scaling the original occupied plane by the square root of the local mass on negative chirality and its reciprocal on positive chirality. Scaling is invertible and preserves rank at each field. Rotations within each of $T_+,T_-$ and the two exterior chirality spaces commute with the group weights. Thus the law of $(A,B)$ is unchanged. In any fixed allowed frame all sets with $(A,B)=(k,0)$ receive the identical weight multiplier $(x_b s)^k$. Their conditional law is independent of both masses. At every event field,

$$
 \Pr_U((A,B)=(k,0))=\frac{h_{k,U}s^k}{H_U(s,t)}
 \ge\frac1{1+\epsilon},\qquad \operatorname{Var}_U A\le R^2\epsilon .
$$

For $b_U=\mathbb E_U B$, mass-mark (5) and Cauchy–Schwarz give $(1-\epsilon)b_U^2\le2\epsilon b_U$, hence $b_U\le4\epsilon$ for $\epsilon\le1/2$, including $b_U=0$. This avoids dependence on the number of exterior lines.

Let $X_\pm$ be the terminal chirality compressions of $\Pi'$ and $Z$ its block from $T_-$ to $T_+$. In the trace defects $\operatorname{Tr}_{\mathbb H}(X_\pm-X_\pm^2)$ the projection identity counts each terminal–exterior weight once and each opposite terminal chirality weight twice in total. The variance of the terminal mismatch gives the latter weight four times by mass-mark (6). Thus

$$
 \operatorname{Tr}_{\mathbb H}(X_+-X_+^2)+
 \operatorname{Tr}_{\mathbb H}(X_--X_-^2)+
 2\operatorname{Tr}_{\mathbb H}Z^\dagger Z=\operatorname{Var}_U A .
$$

Form $Y$ by rounding both $X_\pm$ at $1/2$ at the single corner $(s_-,u^R)$ and using the positive chirality reference on the exterior. In its terminal eigenframe, $\min(p,1-p)\le2p(1-p)$ bounds the total expected disagreement at the corner by $2R^2\epsilon$. On any line in either terminal chirality the occupation probability differs by at most $\epsilon$ from its common conditional value. Comparing two masses in that same frame gives operator norm change at most $2\epsilon$ by testing all lines. The rounded compression error is consequently at most $(2R^2+2)\epsilon$ in norm. Across $R$ terminal lines the expected disagreement increases by at most $2R\epsilon$. In the frame of $Y$ the full expected disagreement equals

$$
 \operatorname{Tr}_{\mathbb H}(\Pi'+Y-\Pi'Y-Y\Pi')
 =\tfrac12\|\Pi'-Y\|_{\rm HS}^2
 \le(2R^2+2R+4)\epsilon
$$

with the complex Hilbert–Schmidt norm. For $(2R^2+2R+5)\epsilon<1$, simultaneous exact agreement with $Y$ and count $(k,0)$ has positive probability. Occupied sets have fixed size, so $Y$ has the rank of $\Pi'$ and $\dim_{\mathbb H}T_+-\operatorname{rank}_{\mathbb H}Y|_{T_+}+\operatorname{rank}_{\mathbb H}Y|_{T_-}=k$. The rank conclusion compares the projections at the same field.

## Arbitrary subsets and variation mass

For any terminal subset, its inclusion probability is the Moore determinant of the compression by the occupation generating identity. With diagonal blocks $F,K$ and off-diagonal $Z'$, first assume $F,K$ invertible. The complex Schur complement and positive square root give the ratio of the full determinant to $\det_{\rm M}F\det_{\rm M}K$ as $\prod_i(1-\nu_i^2)$ for the quaternionic singular values of $F^{-1/2}Z'K^{-1/2}$. They lie in $[0,1]$ by positivity. In eigenframes with eigenvalues $f_i,k_j$ the nonnegative determinant loss is at most

$$
 \det_{\rm M}F\det_{\rm M}K
 \sum_{i\ {\rm singular\ values}}\nu_i^2
 =\sum_{i,j\ {\rm line\ pairs}}|Z'_{ij}|_{\mathbb H}^2
     \prod_{l\ne i} f_l\prod_{l\ne j} k_l
 \le\operatorname{Tr}_{\mathbb H}Z'^\dagger Z'
 \le R^2\epsilon/2 .
$$

The products omit the indicated eigenvalue of each block. Convex approximation by the identity covers singular blocks and an empty block gives zero loss. Replacing the diagonal blocks by the compressions of $Y$ costs at most $R(2R^2+2)\epsilon$ by min–max and telescoping. Inclusion-exclusion over the $R$ terminal lines counts each line as required, excluded in the expansion or unused. Replacing the exterior by its deterministic reference costs at most $2\Pr_U(B>0)$. The full sum of absolute probability differences is therefore at most

$$
 \big[3^R\big(R^2/2+R(2R^2+2)\big)+2\big]\epsilon .
$$

This holds uniformly in the four allowed frame rotations and controls every bounded joint reading of modulus at most one. No rotation mixing the groups was used.

## Pinned replays and limits

```sh
set -eo pipefail
rev=525666197dfa1fbedf543b39ba0702ec574d8e46
base=a6bd444ca3bf59537b5a3920684ddb84b9fa277e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_overlap_chiral_rigidity_dec13.py" | python3 -I -B -
git show "$rev:$sub/check_overlap_spectral_interval_dec13.py" | python3 -I -B -
```

```text
Overlap chiral rigidity: 1868 exact assertions
Overlap spectral interval: 6753 exact assertions
```

The first checker uses 48 paired real fixtures, 36 comparisons across masses and eight inclusion-exclusion counts. It tests prescribed target projections and real rotations. General quaternionic rounding, frame uniformity and rank equality use the proof. The second covers 1,445 envelope, 196 annulus and 5,112 matrix assertions. Neither replay integrates physical gauge fields. Rigidity concerns the reweighted projection at positive masses. Excluding the event and bounding the physical terminal normalization remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
