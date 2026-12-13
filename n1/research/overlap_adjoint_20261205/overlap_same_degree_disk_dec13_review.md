# Technical review of the complex disk at unchanged source degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and repository diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), the real and zero-mass improvements, simultaneous widths, Cauchy and Taylor bounds, and common gauge events. No blocking, major or minor error found.** The scaled comparison in (3) can attain rank four per source pair in the finite matrix algebra. The committed checker tests both rank comparisons.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `9f54d94d48165dce1e401854e8ceed08beee650b` | `60c30c7f0dddc789e87081ede3ea2ce5d945e952` |
| Direct parent | `f7ca2cc1778ed4213008900ed7483b149d557428` | `0c29633b7dc6688718fb0f6abe9189e31f749b82` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/106a8d8b1c685587d7d7125dd0108a98bf5f5628) | `106a8d8b1c685587d7d7125dd0108a98bf5f5628` | `7f2c5683fda3587769e6b9e96a9cb8efbf8bc519` |

The five pinned local references in the proof and the 23 pinned local Markdown references in those suppliers match the reviewed tree. The physical inputs include the original charge convention, exact blocking, spectral multiplicities and untwisted index theorem.

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_same_degree_disk_dec13.md` | `f2af630b58e2d99c86614216eb8dd23cd2be66ab` |
| `check_overlap_same_degree_disk_dec13.py` | `24ccdb9e6781603ae5c92c3e1ad2d245216cc7a4` |
| `overlap_same_degree_dec13.md` | `f0aaebc8d0ad3cba6c7c24bcd5c4bf248d6a7f8c` |
| `check_overlap_same_degree_dec13.py` | `f35df81cd7295909ee61bed28f846e80b180e43f` |
| `overlap_all_width_pair_bounds_dec13.md` | `ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd` |
| `check_overlap_all_width_pair_bounds_dec13.py` | `e058d5ba7a6859dc5ed5ff317a374e3e650bb69b` |
| `overlap_zero_centered_disk_dec13.md` | `b46233a76f1928e085a4d9e824a73237405caea2` |
| `check_overlap_zero_centered_disk_dec13.py` | `5cea7afab37f92bc9f7ec503fc2a90363af14961` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` |
| `overlap_normalized_nodes_dec13.md` | `53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657` |
| `check_overlap_normalized_nodes_dec13.py` | `2e2437786816a8bcd63292083d4a6f51b5a6d16e` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` |
| `check_overlap_calibrated_sea_dec13.py` | `f281ba3ac26f53a3416d8f29ad68d43cf175e1ee` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |

## Charge polarization and the modulus identity

Use the thermal adjoint half overlap $D$ at side $N=32b$, $b=3^j\ge3$, with periodic space and links, antiperiodic time spin and the original smooth gauge weight $d\mu_\beta$. The positive Majorana exponent gives $p_z=\operatorname{Pf}(CD_z)$ at $D_z=D+z(1-D)$ and $Z_z=\int p_z\,d\mu_\beta$, $Z_0>0$. The charge $C$ is real, skew and unitary. The full matrix satisfies $D^TC=CD$ and $2D-1$ is unitary. At fixed links $U$, $L_h(z;U)$ is the supremum of the undivided ordered word modulus $|F_z|$ over $2h$ unit rows in the observed direct sum. All mixed contacts are included. The empty list gives $|p_z|$.

On a width space set $Ja=\overline a C$ for a row $a$. Then $J^2=-1$ and $(Ja)^\dagger=C^{-1}\overline{a^\dagger}$. For two unit rows $a,b'$ and $u=a+\omega Jb'$ with $\omega$ uniform on the fourth roots of unity,

$$
 -\omega u\wedge Ju
 =a\wedge b'-\omega a\wedge Ja-\omega^2 Jb'\wedge Ja
                  +\omega Jb'\wedge b',\qquad
 \mathbb E\|u\|^2=2 .
$$

Only $a\wedge b'$ survives averaging. Independence over pairs gives the original alternating word. Each lifted list spans a $J$-invariant space and a dependent list contributes zero. Otherwise the square root of the Gram determinant is at most the product of the squared norms of its first rows in each pair. Its expectation is at most $2^h$, proving (2) with orthonormal rows $E$ spanning invariant spaces.

At one width $d$ take the transported real coisometry $Q_d$, $s_d=(1+d^{-1})/2$ and $x_d=2/(d+1)$. Such $E$ satisfies $C^{-1}E^T=E^\dagger E C^{-1}E^T$ and $E C^{-1}E^T$ is unitary. The fine projection $P=Q_d^TE^\dagger E Q_d$ has rank $2h$. Write $Y_z=z1+(1-z)x_d P$, $A_z=D+(1-D)Y_z$. For invertible $D_z$ put $K_z=(1-D)D_z^{-1}$. The ordered covariance is $-s_d[1+(1-z)x_d Q_d K_z Q_d^T]C^{-1}$. Compressing the charge, squaring the Pfaffian and exchanging rectangular factors yields

$$
 \begin{aligned}
 s_d^{-2h}|F_z(U;E)|^2
 &=|\det D_z|\,|\det[1+(1-z)x_d E Q_d K_z Q_d^T E^\dagger]|\\
 &=|\det[D_z+(1-z)x_d(1-D)P]|=|\det A_z|.
 \end{aligned}
$$

Here $D_z K_z=1-D$. No reality of $P$ is needed. The identity in modulus extends to every singular $D_z$ by continuity of the undivided polynomials, since $\det D_1=1$.

## Similarity and rank in (3)

For $0<m\le1$, $m1\le Y_m\le1$. With $V=2D-1$,

$$
 2A_m=[1+V(1-Y_m)(1+Y_m)^{-1}](1+Y_m),\qquad
 \|(1-Y_m)(1+Y_m)^{-1}\|\le(1-m)/(1+m)<1 .
$$

Thus $A_m$ is invertible even at singular $D$. So is $D_m$ by the same argument with $P=0$. Put $T=Y_m^{1/2}A_m^{-1}A_zY_m^{-1/2}$ and $T_0=D_m^{-1}D_z$. For invertible $D$, $B=Y_m^{1/2}(D^{-1}-1)Y_m^{1/2}$ is skew-Hermitian. On $P$ and its complement the eigenvalues of $U_z=Y_m^{-1/2}Y_zY_m^{-1/2}$ are respectively

$$
 \frac{x_d+(1-x_d)z}{x_d+(1-x_d)m},\qquad z/m .
$$

Both have modulus at most one for $|z|\le m$. Factoring $D$ on the left gives $T=(1+B)^{-1}(1+BU_z)$. Since $1+BB^\dagger=(1+B)(1+B)^\dagger$, the block row $(1+B)^{-1}[1\ \ B]$ is a coisometry. The block column with entries $1,U_z$ has norm at most $\sqrt2$. For singular $D$ replace $V$ by $e^{i\phi}V$ along real angles $\phi$ tending to zero and avoiding the finitely many singular phases. The phase limit is legitimate by invertibility of $A_m$ and continuity. It is used before invoking the original spectral pairing.

I also checked the norm directly at singular $D$. The circle gives $D(1-D)^\dagger+(1-D)D^\dagger=0$, and $Y_zY_m^{-1}Y_z^\dagger\le Y_m$. The Gram bound for a sum yields

$$
 \begin{aligned}
 A_zY_m^{-1}A_z^\dagger
 &\le 2D Y_m^{-1}D^\dagger
      +2(1-D)Y_m(1-D)^\dagger\\
 &=2A_mY_m^{-1}A_m^\dagger .
 \end{aligned}
$$

Congruence by $Y_m^{1/2}A_m^{-1}$ gives $TT^\dagger\le2$.

Before scaling, $(1-z)D_m-(1-m)D_z=(m-z)1$ gives

$$
 A_m^{-1}A_z-T_0=(m-z)x_d A_m^{-1}(1-D)P D_m^{-1},
 \qquad \operatorname{rank}(A_m^{-1}A_z-T_0)\le 2h .
$$

For the scaled matrix take $v\in\ker P\cap\ker(PT_0)$. Then $A_zv=D_zv=A_mT_0v$, $Y_m^{-1/2}v=m^{-1/2}v$ and $Y_m^{1/2}T_0v=m^{1/2}T_0v$. Thus $Tv=T_0v$. The intersection has codimension at most $4h$, which proves the rank bound on the matrix used in the norm estimate.

## Singular slots, real improvements and observed widths

In fine dimension $n=12N^4$ set $k=\min(4h,n)$. For singular values $s_i$ in decreasing order, intersect the min–max subspace for $s_i(T_0)$ with $\ker(T-T_0)$. The dimension is at least $n-i+1-k$, so $s_{i+k}(T)\le s_i(T_0)$ for $1\le i\le n-k$. Consequently

$$
 |\det T|\le2^{k/2}\prod_{i=1}^{n-k}s_i(T_0).
$$

On the original normal $D$ let $\alpha,\overline\alpha$ be paired eigenvalues and $v=|\alpha|^2=\operatorname{Re}\alpha$. The real endpoints $0,1$ have even multiplicities. A singular slot of $T_0$ in this pair is at most $(\sqrt v+m\sqrt{1-v})/\sqrt{v+m^2(1-v)}\le\sqrt2$. The pair product is

$$
 \frac{|[\alpha+z(1-\alpha)][\overline\alpha+z(1-\overline\alpha)]|}
      {v+m^2(1-v)}
 =\frac{|v+z^2(1-v)|}{v+m^2(1-v)}\le1 .
$$

Deleting $k$ slots leaves at most $k$ singletons, even if a deleted slot vanishes. No division by a deleted value is needed. Thus the retained product is at most $2^{k/2}$, also when $k=n$ by the empty product. Since the denominator word on $E$ is nonzero,

$$
 \frac{|F_z(U;E)|^2}{|F_m(U;E)|^2}
 =|\det T|\le 2^k\le2^{4h}.
$$

Taking the square root and then polarizing gives $4^h2^h=8^h$. At $h=0$ the full paired product already gives $|p_z|\le p_m$. Above the width dimension the words vanish.

For real $0\le z\le m$, $Y_z^{1/2}Y_m^{-1/2}$ is a contraction. For invertible $D$ it sends $B$ by congruence to $Y_z^{1/2}(D^{-1}-1)Y_z^{1/2}$. Each singular value decreases weakly. For skew-Hermitian $B$ the modulus $|\det(1+B)|$ is the product over its singular values $l_i$ of $\sqrt{1+l_i^2}$. This proves monotonicity on the fixed charge-invariant space after canceling $|\det D|$. The phase limit with fixed rows covers singular $D$. The real loss is therefore $2^h$. At zero, the antiunitary preserves each eigenspace of $Q_d(D^{-1}-1)Q_d^T$ for invertible $D$. The paired eigenbasis sorted by covariance amplitudes attains the word norm there. Compactness of full bases and continuity of undivided words give the same attainment at singular $D$ as in the direct supplier. This removes the polarization loss at zero.

For successive observed widths $d_i<d_{i+1}$ subtract the conditional mean with matrix $\sqrt{d_i/d_{i+1}}Q_{d_{i+1}}Q_{d_i}^T$. The resulting triangular matrix $S$ satisfies

$$
 \|S\|\|S^{-1}\|\le\frac{1+1/\sqrt3}{1-1/\sqrt3}=2+\sqrt3 .
$$

The first block retains its covariance. The remaining blocks use disjoint intervals of noise steps with amplitudes $(1-d_i/d_{i+1})/2$. At invertible $D_z$ the leading skew amplitudes give a maximum over allocations of $h$ pairs, with the first-block word norm containing $|p_z|$ exactly once, including the empty first block. This finite maximum extends by continuity to singular $D_z$. For a first-block allocation of $j\le h$ pairs the complex loss is $8^j\le8^h$. Restoring both row maps costs $(2+\sqrt3)^{2h}$. The same argument applies to the real and zero improvements, also when the full degree exceeds the first-block dimension.

## Homogeneous calibration and (5)

For $\beta/\log N$ in a compact positive interval at large $N$, let $m_0$ be the positive mass at mean total degree one. The homogeneous count $S$ in the calibrated-sea law obeys $d\mathbb E S/d\log m=\operatorname{Var}S>0$ for $m>0$. The vacuum term gives mean zero at $m=0$ and the bulk input gives $\mathbb E S\ge3N^4m^2/128$ for $m\le1$. The solution is unique and $m_0\le\sqrt{128/3}/N^2<1$. The physical quartet law and the untwisted index divisible by four give nonnegative even vacuum coefficients. Indeed both chiral nullities are even and their difference is divisible by four, hence so is their sum. Every positive degree is at least two, so $1-Z_0/Z_{m_0}\le1/2$. For $0<m\le m_0$, $0<\theta<1$ and $|z|\le\theta m$,

$$
 |Z_z-Z_0|\le\theta^2(Z_m-Z_0)\le\theta^2 Z_0,\qquad
 \frac{Z_m}{|Z_z|}\le\frac{2}{1-\theta^2}.
$$

For $f_z=F_z/Z_z$, $M_h(m)=\int L_h(m;U)\,d\mu_\beta/Z_m$ and $C_*=8$ at one width or $8(2+\sqrt3)^2$ in general, the fieldwise majorant is $C_*^hL_h(m;U)/[(1-\theta^2)Z_0]$. Integration proves (5) with both suprema inside. For a center $|a|<\theta m$, Cauchy's formula with rows fixed on the circle of radius $\theta m-|a|$ and the Taylor series at zero give, for integers $j\ge0$,

$$
 \begin{aligned}
 \int\sup_{2h\ {\rm rows}}|\partial_a^j f_a|\,d\mu_\beta
 &\le\frac{2j!C_*^h M_h(m)}{(1-\theta^2)(\theta m-|a|)^j},\\
 \int\sup_{2h\ {\rm rows}}|f_a-f_0|\,d\mu_\beta
 &\le\frac{2C_*^h M_h(m)}{1-\theta^2}
                   \frac{|a|}{\theta m-|a|}.
 \end{aligned}
$$

The same positive majorant restricts to each common gauge event with the original denominators. The unnormalized comparison holds on the full closed disk for every $0<m\le1$. The calibrated normalization uses the smaller radius $\theta m$. Neither a uniform bound on $M_h(m_0)$ nor a nonzero limiting physical mass follows.

## Replays and independent rank test

The target checker passed 4,517 exact assertions, comprising 288 polarization, 2,669 spectral and 1,560 budget assertions. Its scalar blocks use rank-one projections. It checks rank at most one before scaling and at most two after conjugation by $1+P$, whose inverse is $1-P/2$ there. It verifies $(1+P)^2=Y_m/m$ and exercises equality in the scaled rank bound. Its unscaled matrix is tested in the weighted norm, equivalent to the required scaled norm.

I tested the distinction independently with a four-dimensional charge space. In this finite algebra test $I_2$ is the two-dimensional identity,

$$
 D=\operatorname{diag}(\alpha,\overline\alpha)\otimes I_2,\qquad
 C=I_2\otimes\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 a=(1,0,i,0)/\sqrt2 .
$$

Use the empty projection, the span of $a,Ja$, and the full space for $h=0,1,2$. For $h=1$ the first and third coordinates carry the projection $\tfrac12\left(\begin{smallmatrix}1&i\\-i&1\end{smallmatrix}\right)$ and the other two carry its conjugate. At $d=1$, $m=1/4$, $z=i/4$, $\alpha=(1+4i)/17$, on the first block,

$$
 T_0=\begin{pmatrix}1+i&0\\0&0\end{pmatrix},\quad
 A_m^{-1}A_z=\frac1{10}\begin{pmatrix}7+5i&5+3i\\-3-5i&5+3i\end{pmatrix},
 \quad T=\frac15\begin{pmatrix}4+3i&3+i\\-1-3i&2+i\end{pmatrix}.
$$

The unscaled difference has rank one. The scaled difference has determinant $i/5$. The other block is related by a diagonal sign change, giving full ranks two and four respectively. Here $D_z$ is singular. The two-row word survives because the simple vanishing factor of $p_z$ is canceled by the corresponding insertion.

For $d\in\{1,3\}$ I used the respective $x_d,s_d$ in this algebra test. I chose $m$ so $\sqrt{[x_d+(1-x_d)m]/m}$ runs over $1,2,3$, with $\alpha\in\{0,1,im/(1+im),3i/(4+3i)\}$ and $z\in\{0,m,-m,im,-im,(3+4i)m/5\}$. All 432 rational and symbolic cases passed the rank bounds, the scaled norm and direct Gram bounds, determinant budget and polynomial word identity. There were 40 cases attaining both rank bounds at $h=1$, 54 singular $D_z$ cases and 30 nonzero words among those singular cases. These tests use the finite matrix identities without simulating the thermal gauge ensemble.

Both `git diff --check` comparisons passed. The direct parent differs only by the proof and its checker. The six supplier checkers passed 8,643, 20,342, 22,867, 41,034, 16,531 and 58,992 assertions in the order below.

```sh
set -eo pipefail
base=9f54d94d48165dce1e401854e8ceed08beee650b
rev=106a8d8b1c685587d7d7125dd0108a98bf5f5628
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{same_degree_disk,same_degree,all_width_pair_bounds,zero_centered_disk,exterior_marks,normalized_nodes,calibrated_sea}_dec13.py; do
  git show "$rev:$f" | python3 -I -B - || exit 1
done
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
