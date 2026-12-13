# Independent technical review of the sparse Wilson site potential

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and both rows of the truncated inverse table.** No blocking, major or minor issue found. The shifted fieldwise estimates hold for fixed $D\ge1$. A later use of signed products must choose $D$ sufficiently large for the stated overlap and factor bounds.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2e304602a1040db9a389b5f5fcf8d2ed04d8318c` | `21b97b40bb5724703dc405642d5b6e9baef0725e` |
| Sole direct parent | `8e29c2bd87f3c3a31d23a1c29c2da31a59c7307f` | `a755648b48110332de35853408df5c9476d32f7d` |
| Sparse potential | `3f7cd60593fa40f0e317b44ba70d459b2a4d3f9a` | `df506ae6e9ebf9c277323da36f87b7861fb007d9` |

Only the first two files were added. All four direct citations match their stated blobs. The supplier pairs agree with the sole direct parent. The cell products and box sign pairs entered after input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| Target and direct inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_sparse_potential_dec13.md` | `5ec1aa45740b587e1ddde83dc6e5ea7623a6612b` | `33466cca0c109f62d854b9e3dbd73c7b909389ed4561f42976e13914bb63a0f3` |
| `check_wilson_sparse_potential_dec13.py` | `09e50dee10f0c43e17298a07f69c7694455c8054` | `af61f70ffdf1eb6a0eb66dc829c400b0f598da73c96d4a4db5e5655ea6f165c8` |
| `wilson_cell_products_dec13.md` | `8dfaf79ef9b0e65b99dea3205520067e48aa2237` | `32962078be4d234045ac5fc6671fde889f0df201237fc1aecb77b81da8fa8c5f` |
| `check_wilson_cell_products_dec13.py` | `15668f63334ab68e6c068eefd45d8611af13a60b` | `3f0d1e97864c8448ca2841ab27f8eb4e10a203d8157fa299fdd134c74f8b191c` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `check_wilson_onsite_gap_dec13.py` | `6770d9af8139942348674bf6497580fe575661d7` | `2b65972ff0b0045a2c3a578a9f4c4e682b79da1a0832b61766089b82d28e6fb5` |
| `wilson_box_sign_dec13.md` | `2a9039c1a74803ad85dbca484d41594b2b2089b9` | `37702f15d40b46b28ca8ed3d96d4dcf14291e9d25ed43390bc51f44a94745dd9` |
| `check_wilson_box_sign_dec13.py` | `3da832731d9395934c67630479e95916b78bfe45` | `dfe68d08673a1e96ba4ba189ed38b208d6f113c429f5283c4c832bd2d1af1c7e` |
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` | `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` |
| `check_wilson_local_decay_dec13.py` | `a9af126c63546747688c85b194a0ad245192c085` | `69bc25cf9a59499df3e2307ca475b37a1a4839ca430b1ba80edc24575e4c9699` |

| Further inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `wilson_local_spectral_filter_dec13.md` | `25e55c61e8d90a18dfc293a1231bfcf28c83585e` | `133828aeb4da4c3888b6ca0fc5fe4b6503076096747959bc152dea54c8239a49` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `wilson_cell_vacuum_dec13.md` | `a744c5c9b4eb719cdc67633f97f9ef28df33071e` | `4058f9ee484178d20440825e482881a67bdac51f31b72dfd1f1acc174b15635e` |
| `wilson_unequal_slabs_dec13.md` | `bd79176535aa56c7b89941b46c721e318c590a28` | `ac6037e90d55ad4e23e7ed530a58e22e23b96b645f5d57d373af2e27ab9fa3ea` |

For the site shift and local inverse algebra I rechecked the fetched [November WilsonFrame source](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) at commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`. The 12,286 bytes in 236 lines give Git blob `db71bd3e8cf38dc64154e75552717e434acbc64d` and SHA-256 `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2`. I used the algebraic identities and did not run a Lean build.

## 1. Tests, degree and overlap

For $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, let $\ell=\lceil(\log\beta)^{1/4}\rceil$. The remainder after dividing $N$ by $\ell$ is smaller than the number of intervals eventually. Adding one site to that many intervals works on either parity. In the maximum cyclic distance a box $T$ starting at $a_T$ extends by at most $\ell$ in each axis. Its set $F_T$ of faces within four fits the cube of radius $\ell+4$ at that corner. For large $\ell$,

$$
 |F_T|\le6(\ell+9)^4\le96\ell^4,\qquad \log\beta\le\ell^4.
$$

In a window of length $2\ell+8$ at most four corner coordinates occur per axis. Including all radius-four cubes and twelve copies per site the overlap is at most $12(4^4+9^4)$. This counts the large support only at the initial corner. No sparsity of the set of heavy boxes is presumed.

For a tested set $F$ the deficit is $E_f=|1-U_f|^2/2$, $x_F=\sum_{f\in F\ {\rm faces}}E_f/(2|F|)$ and $b_F=D(\log\beta+|F|)/(2\beta |F|)$. Thus $x_F>b_F$ is precisely cell products (2). Uniformly $D/(2\beta)\le b_F\le D(1+\log\beta)/(2\beta)$. The floor $d_F=\lfloor1/(16b_F)\rfloor$ lies between $1/(32b_F)$ and $1/(16b_F)$ eventually. For $p_F=1-(1-x_F)^{d_F}$,

$$
 x_F\le b_F\ \Longrightarrow\ p_F\le d_F b_F\le1/16,\qquad
 x_F>256b_F\ \Longrightarrow\ 1-p_F\le e^{-d_F x_F}<e^{-8}<1/16 .
$$

For odd $k_0>200A\log\beta$ the minority tail is at most $2^{k_0}16^{-k_0/2}=2^{-k_0}$. The number of tests at one site is at most $6\cdot8^2\cdot9^2+1$. The product complement in (1) lies between each individual success probability and their sum. Thus $q_x\le\beta^{-40A}$ when all tests are good, and $q_x\ge1/2$ when one is heavy. Each deficit has a real polynomial representation of degree four by the half trace. Since $d_F\le\beta/(8D)$, the total degree is at most $C_A\beta\log\beta$ for $D\ge1$.

## 2. Endpoint estimates

Take a column $z$, $h(x)=|z(x)|$ and $K=\operatorname{Re}D_W(0)$. For two distinct signed shifts $S_i,S_j$ from output $x$, the two paths have common input $y=x\pm e_i\pm e_j$ in site coordinates. The positive face base subtracts the backward steps from $x$. The input $x'$ of the extra shift $U$ is $x$ or a nearest neighbor. Each endpoint map and the base map are translations. Both endpoints are within two of every vertex. The common real seam factors cancel between paths.

For a spin unitary $G$, the absolute value of the summand of $\langle Uz,G[S_i,S_j]z\rangle$ is at most $2\min(1,|1-U_f|)h(x')h(y)$ by unitarity and the adjoint chord bound. For a heavy singleton, $q_{x'},q_y\ge1/2$. Thus $2h(x')h(y)\le2 q_{x'}h(x')^2+2 q_y h(y)^2$. The two permutations give charge $4\langle z,qz\rangle$. On the other faces use the factor $|1-U_f|$ times the sum of endpoint squares.

For either endpoint in a box with $F_T$ not heavy, the associated faces are distinct within this commutator. The squared-chord sum satisfies

$$
 \sum_{f\in F_T\ {\rm faces}} |1-U_f|^2
 \le 512 D(\log\beta+|F_T|)/\beta
 \le 256^2 D\ell^4/\beta.
$$

Cauchy–Schwarz therefore costs $256\sqrt D\,\ell^2\|h\|_{4,T}^2/\sqrt\beta$ for one endpoint. In the four line estimates of box sign, each reciprocal length is at most $\ell^{-1}$. The same Hölder argument yields

$$
 \|h\|_{4,T}^2\le
 2\ell^{-2}\|h\|_{2,T}^2+18\sum_{e\ {\rm internal\ edges\ of}\ T}|\partial_e h|^2 .
$$

The internal edges are disjoint over boxes. The reverse triangle inequality and unitarity bound the total squared differences by $2\langle z,Kz\rangle$. Including both endpoints gives the coefficients $2\cdot256\cdot2=1024$ and $2\cdot256\cdot36=18432$.

For a heavy box the remaining singletons have chord at most $\rho=\sqrt{512D(\log\beta+1)/\beta}$. From $a_T$ to a site in $T$ an internal path of length at most $4\ell$ gives

$$
 h(x)^2\le 2h(a_T)^2+8\ell
             \sum_{e\ {\rm internal\ edges\ of}\ T}|\partial_e h|^2 .
$$

Use $|T|\le16\ell^4$ and $2h(a_T)^2\le4q_{a_T} h(a_T)^2$. Both endpoints give $2\cdot16\cdot4=128$ on $\ell^4\rho\,q$ and $2\cdot16\cdot8\cdot2=512$ on $\ell^5\rho\,K$. This proves (2) with

$$
 e_0=1024\sqrt D/\sqrt\beta,\qquad
 \omega=18432\sqrt D\,\ell^2/\sqrt\beta+512\ell^5\rho .
$$

For $0<\sigma<1/20$, $C_*\ge1024000\sqrt D/\sigma$ ensures $e_0\le\sigma u/1000$ when $u=|m|\ge C_*/\sqrt\beta$. Both $\omega$ and $\ell^4\rho$ tend to zero. For the later signed product threshold $d=\lfloor c_0\beta^{1/4}\rfloor$, also taking $C_*\ge4/c_0^2$ ensures $d^{-2}\le u$ eventually.

## 3. Both masses and the tilted form

Use $H_m=\mathrm{chir}\,D_W(m)$, unitary skew $J=C\,\mathrm{chir}$, $W=H_m+\mathrm i(q+t1)$ and $B^\eta(t)=JW$ for all real spin seams and $t\ge0$. Charge symmetry gives $H_m^T J=JH_m$ and the real site scalar $q$ commutes with $J$ and chirality. Hence $B^\eta(t)$ is skew. For a unit column and $v=\|B^\eta(t)z\|$, the imaginary part of the expectation of $W$ and the real part for $\mathrm{chir}\,W$ give

$$
 \langle z,qz\rangle+t\le v,\qquad |m+\langle z,Kz\rangle|\le v.
$$

For the covariant forward shift $T_i$ write $L_i=1-(T_i+T_i^\dagger)/2$, $D_i=(T_i-T_i^\dagger)/2$ and $X_i=L_i+\gamma_iD_i$ with the original Clifford matrices. Then $X_i^\dagger X_i=2L_i$, $K=\sum_{i\ {\rm axes}}L_i$. With $A=1-T_i$ in the next identity,

$$
 \begin{aligned}
 X_i^\dagger X_j+X_j^\dagger X_i
 &=A^\dagger L_j A+
    \tfrac12(A^\dagger[A,L_j]+[A,L_j]^\dagger A)\\
 &\quad+\gamma_j[L_i,D_j]+\gamma_i[L_j,D_i]
                      -\gamma_i\gamma_j[D_i,D_j].
 \end{aligned}
$$

The first term is positive. In the second, expanding $Az$ costs two commutator bounds. Each remaining term has total absolute shift coefficient one. Six pairs cost thirty copies of (2). Since $\omega\le1/1000$ and $128\ell^4\rho\le1$ eventually,

$$
 \|H_{-1}z\|^2\ge1-30e_0-30\omega(u+v)-150v
                   \ge1-u/4-151v.
$$

For $m=-u$ and $v\le1$, $0\le q+t1\le2$ and $\|(q+t1)z\|^2\le2v$. Chirality commutes with this shift. Hence

$$
 \begin{aligned}
 \|H_{-1}z\|^2
 &\le (1-u)^2+2v+2\sqrt3\,v+v^2\le1-u+7v,\\
 v&\ge3u/(4\cdot158).
 \end{aligned}
$$

For $m=u$ one has $v\ge u$ by the real part. For $t\le1$, division by $1+t$ loses at most two and $3/(8\cdot158)>1/512$, also covering $v>1$. For $t\ge1$ use $v\ge t$. The upper bound follows from $\|H_m\|\le 8+u$, $\|q\|\le1$. This proves (3).

In the good cube of radius $3R$ at $x_0$, use columns zero extended from the radius-$R$ cube. Every contributing endpoint needs only the tests of its own site and box. Their vertices lie inside radius $R+\ell+8<3R$ eventually. The heavy charges disappear. The cost per mixed pair is at most $5(e_0 1+\omega K)$ as a quadratic form there. The full expansion gives

$$
 H_m^2\ge u^2 1+2(1+m)K-30(e_0 1+\omega K).
$$

The interpolation $H_{-u}^2=uH_{-1}^2+(1-u)H_0^2-u(1-u)1$ gives the other lower bound $u^2 1-30u(e_0 1+\omega K)$. It holds at $+u$ by the real part. Weight the full expansion by $u$ and the latter bound by $1-u$. Since $2(1-u)-60\omega\ge1$ this gives (4).

Let $\Pi$ project onto the radius-$R$ cube. After forming the full square, conjugate its compression by $e^{\theta x_i}$ on the short chart, with $|\theta|=(1-\sigma)E_*$ and $E_*=|\log(1+m)|$. Because the diagonal-axis square is $2L_i$, every moving term in that axis shifts exactly one site. The moving sum is

$$
 -2(1+m)(1-L_i)+
 \sum_{j\ne i\ {\rm axes}}(X_i^\dagger X_j+X_j^\dagger X_i-2L_j)
 \ge -2(1+m)1-2K-15(e_0 1+\omega K).
$$

Its contribution to the change of the Hermitian real part is multiplied by $\cosh\theta-1$. For either mass sign,

$$
 \cosh\theta-1\le(1-\sigma)^2(\cosh E_*-1)
 =\frac{(1-\sigma)^2u^2}{2(1+m)}\le u^2 .
$$

Reserve $\sigma H_m^2/2$ and apply (4) to the remainder. At $u\le1/2592$ the remaining coefficients satisfy

$$
 \begin{aligned}
 (1-\sigma/2)u-(2+15\omega)u^2
 &\ge (1-1/40-2.015/2592)u>0,\\
 (3\sigma/2-\sigma^2)u^2-60ue_0-15e_0u^2
 &\ge \sigma u^2(3/2-1/20-60/1000-15u/1000)
 \ge \sigma u^2/2 .
 \end{aligned}
$$

The $t^2$ term stays unchanged. This yields (5), with $\|H_m z\|^2$ on the full torus.

## 4. Dilation, localization and truncation

For $b=u/512$, $M=16$, $A\ge\max(10^8,1000/\sigma)$ use the stated $n=\lceil16AM b^{-1}\log\beta\rceil$, $R=2n+8$, $S=\lceil A\log\beta/E_*\rceil$ and $w=\lceil1/u\rceil$. The Hermitian dilation $H$ and squared contraction $Y$ are

$$
 H=(1+t)^{-1}\begin{pmatrix}0&W\\W^\dagger&0\end{pmatrix},
 \qquad Y=y(H),\quad y(x)=\frac{M^2+b^2-2x^2}{M^2-b^2}.
$$

The spectrum obeys $b\le|x|\le M$. With $T_n$ the first-kind Chebyshev polynomial, $\operatorname{arcosh} y(0)=2\operatorname{artanh}(b/M)\ge2b/M$. Hence $T_n(y(0))\ge\beta^{32A}/2$. The odd polynomial $p(x)=[1-T_n(y(x))/T_n(y(0))]/x$ has degree $2n-1$. On the gap the derivative bound gives $|p(x)|\le n|x|/(Mb)$ and outside the gap $|p(x)|\le 2/b$ on $[-M,M]$. For $0\le t\le\beta^2$,

$$
 Q=p(H)_{21}J^{-1}/(1+t),\qquad
 1-QB^\eta(t)=\frac{T_n(Y)_{22}}{T_n(y(0))},\qquad
 \|Q-(B^\eta(t))^{-1}\|\le\frac{1024\beta^{-32A}}{u(1+t)}.
$$

In particular the residual uses $W^\dagger W$ in the lower diagonal block. Interchanging the blocks would change the result for nonconstant $q$.

Now let $X,Y$ denote the two site sets. For $f$ supported in $X$, $\|f\|\le1$, put $v=(W^\dagger)^{-1}f$ in this paragraph. The all-field tilt by $e^{\theta d(\cdot,X)}$, $\theta=u/10000$, changes the eight hops by at most $9\theta$. Since $9\cdot512/10000<1/2$,

$$
 \|e^{\theta d(\cdot,X)}v\|\le1024/[u(1+t)].
$$

Here $d$ is maximum cyclic distance minimized over sites of the sets. In the good case, for $x_0\in X$ and both sets in radius-$w$ cubes with $d(X,Y)\le2S$, both fit $\Pi$ since $u/2\le E_*\le2u$ and $w/R\to0$. The localized equation is

$$
 \Pi(H_m^2+t^2 1)\Pi v=\Pi(H_m+\mathrm i t)f
   +\mathrm i\Pi(H_m+\mathrm i t)qv-\Pi H_m^2(1-\Pi)v .
$$

The last two errors after inversion by (4) cost at most

$$
 C u^{-3}\left[\beta^{-40A}+
       e^{-u(R-2w)/10000}\right]\le\beta^{-18A}
$$

eventually, since $uR/10000\ge(32\cdot16\cdot512/10000)A\log\beta$, $uw\le2$ and $u^{-1}\le\sqrt\beta/C_*$. For the first term use the coordinate tilt in (5). Its source pairs against $z$ with cost at most $\|f_\theta\|(\|H_m z\|+(t+C u)\|z\|)$ since the opposite tilt changes only two hops. Cauchy–Schwarz in (5) gives norm at most $C_\sigma\|f_\theta\|/(u+t)$. The extremal axis of a pair in $X,Y$ retains separation at least $d(X,Y)-4w$ throughout the two sets. Undoing the tilt loses a fixed factor since $E_*w\le4$.

For $d(X,Y)\le S$ the entries removed in forming $Q_S$ have distances between $S$ and $S+4w\le2S$. The row and column estimate costs at most $Cw^4$ times their largest site block. This is absorbed by $e^{-E_*S/40000}$ on all fields and $e^{-\sigma E_*S}$ on a good cube. Here $w^4\le\beta^2$ eventually and $E_*S\ge A\log\beta$. This gives the table slopes $E_*/40000$ and $(1-2\sigma)E_*$. For the residual, distances below $S$ use the uncut bound. Distances $S,S+1$ use at most nine products of steps of length at least $S-1$ and last blocks of norm at most $16(1+t)$. The logarithmic margins are

$$
 A(1/40000-1/50000)\ge500,\qquad \sigma A\ge1000.
$$

These absorb $u^{-1}(1+t)\le C\beta^{5/2}$ and allow the residual row sum over at most $C(S+1)^4\le\beta^3$ sites. Longer distances give zero. For $t>\beta^2$ the onsite inverse $(\mathrm i t)^{-1}J^{-1}$ has residual $-(H_m+\mathrm i q)/(\mathrm i t)$, of range one and norm at most $16/t$.

The dilation and its square have hopping ranges one and two. The coefficient radius $\ell+8$ covers the endpoint potentials. It enters the walk support once. Degrees $2n-1$ or $n$ therefore fit the radius-$3R$ cube, also for starts within $2w$ of $x_0$ and the final residual hop. The number of specified face sets is at most $C R^4$ and the block expansion has at most $Cw^8$ terms of polynomially bounded size. The bounded overlap proved in §1 applies to site potentials. A later selected list of radius-$3R$ blocks still requires its own overlap bound.

## 5. Replay from the repository root in Bash

```sh
rev=3f7cd60593fa40f0e317b44ba70d459b2a4d3f9a
base=2e304602a1040db9a389b5f5fcf8d2ed04d8318c
sub=n1/research/november_majorana_transfer_20261201
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git show -s --format=%P "$rev")" = 8e29c2bd87f3c3a31d23a1c29c2da31a59c7307f
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{sparse_potential,cell_products,onsite_gap,box_sign,local_decay}_dec13.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_sparse_potential_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_sparse_potential_dec13.md
Wilson sparse potential: 98219 exact checks
Wilson cell products: 156050 exact checks
208976 exact assertions
Wilson box sign: 14661 exact checks
12974 exact assertions
```

The submitted script checks $12503+1632+21844+10+62230=98219$ inequalities and identities on tests, covers, paths, coefficients and masses. The five pinned scripts total 490,880.

## 6. Independent finite calculations

The first calculation evaluates the composed binomial polynomial at exact rational thresholds. It checks translated uneven intervals across a seam, both endpoint displacements, and the local gradient estimates on all sixteen box shapes at each tested minimum length.

```sh
python3 -I -B - <<'PY'
from itertools import product,combinations
from math import comb
from fractions import Fraction as F
count = 0
def check(v):
    global count
    assert v
    count += 1
def majority(p,k):
    return sum(comb(k,j)*p**j*(1-p)**(k-j) for j in range(1+k//2,k+1))
for d in (17,18,31,49,64):
    b = F(1,16*d+7)
    check(1//(16*b)==d)
    for k in (3,5,9,15):
        lo = majority(1-(1-b)**d,k)
        hi = majority(1-(1-257*b)**d,k)
        check(0 <= lo <= F(1,2**k))
        check(F(1,2**k) >= 1-hi >= 0)
        check(hi <= 1-(1-hi)*(1-lo)**3 <= 1)
        check(0 <= 1-(1-lo)**4 <= 4*lo)
for ell in (9,10,17,31):
    for rem in (0,1,ell//2,ell-1):
        N = ell*(ell+1)+rem
        sizes = [ell+((i+1)*rem//(ell+1)-i*rem//(ell+1)) for i in range(ell+1)]
        corners = [(N-3+sum(sizes[:i]))%N for i in range(ell+1)]
        dist = lambda a,b:min((a-b)%N,(b-a)%N)
        cover = [sum(dist(c,x)<=ell+4 for c in corners) for x in range(N)]
        check(max(cover)<=4 and sum(cover)==len(corners)*(2*ell+9))
        for c,width in zip(corners,sizes):
            check(all(dist(c,(c+t)%N)<=ell+4 for t in range(-4,width+4)))
        for shift in range(-2,3):
            check(len({(x+shift)%N for x in range(N)})==N)
axes = range(4)
moves = [(0,)*4]+[tuple(s*int(i==a) for a in axes) for i,s in product(axes,(-1,1))]
for i,j in combinations(axes,2):
    for si,sj in product((-1,1),repeat=2):
        y = tuple(si*(a==i)+sj*(a==j) for a in axes)
        corners = [tuple(y[a]*(r if a==i else t) for a in axes)
                   for r,t in product((0,1),repeat=2)]
        for x1 in moves:
            for p in (x1,y):
                check(max(abs(p[a]-v[a]) for v in corners for a in axes)<=2)
for ell in (2,3,9):
    for widths in product((ell,ell+1),repeat=4):
        sites = list(product(*(range(w) for w in widths)))
        edges = [(x,x[:j]+(x[j]+1,)+x[j+1:]) for x in sites
                 for j in axes if x[j]+1<widths[j]]
        for choice in range(5):
            h = {x:[0,1,int(sum(x)==0),int(max(x)==ell),
                    sum((a+1)*(v+1)**2 for a,v in enumerate(x))%13][choice] for x in sites}
            E = sum((h[x]-h[y])**2 for x,y in edges)
            s = sum(v**2 for v in h.values())
            check(sum(v**4 for v in h.values())*ell**4 <= (2*s+18*ell**2*E)**2)
            check(s <= 16*ell**4*(2*h[(0,)*4]**2+8*ell*E))
print(count,'majority, periodic support, endpoint and uneven box checks')
PY
```

```text
1377 majority, periodic support, endpoint and uneven box checks
```

The second calculation uses SymPy 1.14.0 and a five-site longitudinal cycle with twelve coordinates per site. Three transverse directions act by noncommuting real color rotations on the sites. This finite algebraic model checks all six mixed pairs, a nonconstant site potential and both signs of the mass. The tilt uses a rational exponential inside the bound on $\cosh\theta-1$. Strict diagonal dominance checks the positive form after reserving the right side of (5) at $t=0$.

```sh
python3 -I -B - <<'PY'
from itertools import combinations
import sympy as s
count = 0
def check(v):
    global count
    assert v
    count += 1
S,K = s.SparseMatrix,s.kronecker_product
I,Z,J = s.I,s.zeros(2),s.Matrix([[0,1],[-1,0]])
G = []
for A in [s.eye(2),s.Matrix([[0,I],[I,0]]),J,s.diag(I,-I)]:
    g = Z.row_join(A).col_join(A.H.row_join(Z))
    G.append(S(K(s.eye(5),g,s.eye(3))))
chi = S(K(s.eye(5),s.diag(1,1,-1,-1),s.eye(3)))
charge = S(K(s.eye(5),-s.diag(J,J),s.eye(3)))
def rot(i,j,x):
    a = s.Rational(x+1,10**16)
    B = s.eye(3)
    B[i,i] = B[j,j] = (1-a*a)/(1+a*a)
    B[i,j],B[j,i] = 2*a/(1+a*a),-2*a/(1+a*a)
    return B
U = [S(s.diag(*(K(s.eye(4),rot(i,j,x)) for x in range(5))))
     for i,j in [(0,1),(1,2),(2,0)]]
E,O = S(s.eye(60)),S(s.zeros(60))
q = S(K(s.diag(0,1,0,0,s.Rational(1,2)),s.eye(12)))
u,sigma = s.Rational(1,2592),s.Rational(1,100)
keep = list(range(12,48))
for signs in [(1,1,1,1),(-1,1,1,1),(1,-1,1,-1),(-1,-1,-1,-1)]:
    shift = s.zeros(5)
    for i in range(5):
        shift[i,(i+1)%5] = 1 if i<4 else signs[0]
    T = [S(K(shift,s.eye(12)))]+[b*W for b,W in zip(signs[1:],U)]
    L = [E-(W+W.H)/2 for W in T]
    D = [(W-W.H)/2 for W in T]
    X = [a+g*b for a,g,b in zip(L,G,D)]
    pairs = {}
    def comm(a,b):
        return a*b-b*a
    for i,j in combinations(range(4),2):
        check(comm(T[i],T[j])!=O)
        A = E-T[i]
        Y = A.H*comm(A,L[j])
        mix = A.H*L[j]*A+(Y+Y.H)/2
        mix += G[j]*comm(L[i],D[j])+G[i]*comm(L[j],D[i])
        mix -= G[i]*G[j]*comm(D[i],D[j])
        pairs[i,j] = mix
        check((mix-X[i].H*X[j]-X[j].H*X[i]).expand()==O)
    def H(m):
        return chi*(sum(X,O)+m*E)
    check((H(-u)**2-u*H(-1)**2-(1-u)*H(0)**2+u*(1-u)*E).expand()==O)
    for m in (u,-u):
        W = H(m)+I*(q+E/3)
        check(comm(q,H(m))!=O)
        check((charge*W).T==-charge*W)
        sq = (H(m)**2).expand()
        check(sq == (m*m*E+2*(1+m)*sum(L,O)+sum(pairs.values(),O)).expand())
        move = -2*(1+m)*(E-L[0])+sum((pairs[0,j]-2*L[j] for j in (1,2,3)),O)
        cut = sq.extract(keep,keep)
        check(cut != H(m).extract(keep,keep)**2)
        p = 1+s.Rational(98,100)*u
        check((p+1/p-2)*(1+m) <= (1-sigma)**2*u*u)
        P = S(s.diag(*(p**(i//12) for i in keep)))
        tilted = P*cut*P.inv()
        real = ((tilted+tilted.H)/2).expand()
        check((real-cut-((p+1/p)/2-1)*move.extract(keep,keep)).expand()==s.zeros(36))
        A = (real-sigma*(cut+u*u*s.eye(36))/2).expand()
        for i in range(36):
            check(A[i,i] > sum(abs(z) for j in range(36) if j!=i
                               for z in A[i,j].as_real_imag()))
print(count,'mixed pairs, skewness, compression and tilted lower-bound checks')
PY
```

```text
388 mixed pairs, skewness, compression and tilted lower-bound checks
```

The last calculation uses a nonnormal shifted matrix and computes the full Hermitian dilation. It distinguishes the two diagonal residual blocks, verifies the onsite large-$t$ identity and checks the truncation margins.

```sh
python3 -I -B - <<'PY'
import sympy as s
from fractions import Fraction as F
count = 0
def check(v):
    global count
    assert v
    count += 1
def poly(p,H):
    E = s.eye(H.rows)
    U = s.zeros(H.rows)
    for c in p.all_coeffs():
        U = (U*H+c*E).expand()
    return U
I,kron = s.I,s.kronecker_product
Z,E,J = s.zeros(4),s.eye(4),s.diag(*[s.Matrix([[0,1],[-1,0]])]*2)
q = kron(s.diag(0,1),s.eye(2))
u = s.Rational(1,2592)
b,M = u/512,16
x = s.symbols('x')
for m in (u,-u):
    H = kron(s.Matrix([[m,1],[1,-m]]),s.eye(2))
    for t in (0,s.Rational(1,3),3):
        W = H+I*(q+t*E)
        B = J*W
        check(B.T==-B)
        check((W.H*W-W*W.H).expand()!=Z)
        h = Z.row_join(W).col_join(W.H.row_join(Z))/(1+t)
        Y = ((M*M+b*b)*s.eye(8)-2*h**2)/(M*M-b*b)
        check(h.H==h)
        for n in (1,2,3,4):
            T = s.Poly(s.chebyshevt(n,x),x)
            y = (M*M+b*b-2*x*x)/(M*M-b*b)
            den = T.eval(y.subs(x,0))
            c = (M+b)/(M-b)
            check(den == (c**n+c**(-n))/2)
            p = s.Poly(s.cancel((1-T.as_expr().subs(x,y)/den)/x),x)
            check(p.degree()==2*n-1 and all(i%2 for i, in p.monoms()))
            Q = poly(p,h)[4:,:4]*J.inv()/(1+t)
            residual = poly(T,Y)/den
            check((E-Q*B-residual[4:,4:]).expand()==Z)
            check((E-Q*B-residual[:4,:4]).expand()!=Z)
        if t:
            check((E-J.inv()*B/(I*t)+(H+I*q)/(I*t)).expand()==Z)
for sigma in (F(49,1000),F(1,100),F(1,10**8)):
    A = max(10**8,1000/sigma)
    check(A*(F(1,40000)-F(1,50000)) > 6)
    check(sigma*A > 6)
    check(F(32*16*512,10000)*A-4 > 18*A)
    check(30*sigma/1000+F(30,1000) < F(1,4))
check(F(3,4*158*2)>F(1,512))
print(count,'noncommuting dilation, left residual and margin checks')
PY
```

```text
131 noncommuting dilation, left residual and margin checks
```

The 1,896 independent checks give 492,776 with the five pinned scripts. The result concerns an auxiliary shifted inverse. Restoration of the original signed action, comparison with the physical denominator and completion of C14 and C18 remain outside this result.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
