# Independent review of weighted mixed minors with arbitrary zero spaces

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(3) and the ordered normalization at `81172d0b2c9c086726552e0c70bc2ec5cf4c4784`.** No blocking defect found. The estimates hold at fixed fields under the two orthogonality hypotheses. They leave the interacting uniform bound in tree moments (6) open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed cubic differences, the mixed centered minor, ordered positions, prescribed points, single-site occupation, contact order and terminal distances, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This internal technical review covers the two additions at the head and assigns no grade.

## Immutable sources

I verified every sole-parent link from input main through the head. Every manuscript pin matches. Each listed project dependency has the same blob at every revision in this chain. Project paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Cubic differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair and sole parent | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Reviewed | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_soft_minors_dec16.md` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `check_overlap_soft_minors_dec16.py` | `ad2e466fe7a6cf0631e367a44dc00c2b6e533dd4` | `ba38d7efad89bfbfa6152ff73ec6398f60a60d9632b3a3b8f4a4742d2e88cf1a` |
| `overlap_tree_moments_dec15.md` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `overlap_centered_minors_dec15.md` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `overlap_chiral_points_dec15.md` | `5c2c9c5bc4d9799a94ebcc4a0486613244929993` | `c7266286fe3fa66f729c326333b5c0380bac468239ef49f9b65a525653cac99d` |
| `chiral_bilinear_separation_law.md` | `8293366e08570ef85a84c8eb35f9a8f85281594c` | `5a289b097a903b395737fb589fbdb269b5972b16143f0a41578d582174fb2a19` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_contact_order_dec15.md` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` | `345dfe91c4a64d22ae3b56e1e26b9bdd3510d333abc4fbb6771bf09f50c4e1bf` |
| `profile_ordered_terminal_source.md` | `9f78f2452f12f2c231836867c4c2dcbc4851b49d` | `09311a9c67bf28382b464efa55421599345ef5eed351dd15d6f07debfff98c5d` |
| `terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `separation_moment_physical_source.md` | `a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30` | `bb201ede997ccdd682f030606180195df12a3d9ee483213109ece93dd3ff4ed8` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. The fixed-field object

Keep the full adjoint half overlap $D$ on $N=32b$, $b=3^i\ge3$, thermal seam, periodic space, charge $C$ and positive exponent $\lambda^T C D\lambda/2$. In the source orientation $\operatorname{Pf}(C)=1$. A quaternionic line is the full complex coordinate pair preserved by the stated antiunitary. Let $E_\pm$ be isometric inclusions of all chiral kernel lines, $h_\pm$ in number, $E=(E_+,E_-)$, and $D^+$ the inverse on the complement extended by zero. For $K_{+-}$ the minus-to-plus block of $D^+-(1-EE^*)$,

$$
 E_+^*K_{+-}=0,\qquad K_{+-}E_-=0.
$$

Both identities follow from normality and the full kernel projection. Neither requires minimal nullity. For unordered plus and minus line sets $I,J$ of sizes $k_+,k_-$, centered minors (1) and (2) give the undivided reading $B(I,J)=0$ unless

$$
 k_+-h_+=k_--h_-=m\ge0,\qquad
 h=h_++h_-,\qquad k=k_++k_-=h+2m .
$$

In this case $B(I,J)=p_{\rm red}|\det_{\mathbb C}T(K_{+-};I,J)|$, with $p_{\rm red}$ the product of square roots of the nonzero singular values counting complex multiplicity. The matrix $T$ uses the selected physical rows and columns and **all** kernel rows and columns. Its quaternionic size is $k_++h_-=k_-+h_+=h+m$. Thus the later sum cannot discard a kernel line on either side.

## 2. Rectangular positive Gram expansion

Take $Y$ with $a$ quaternionic rows and $b$ quaternionic columns, here using $b$ only as a dimension. For $z\ge0$ stack the identity over $\sqrt z\,Y$ and right multiply by $(1+zY^*Y)^{-1/2}$. The result is a paired isometry, including for rank-deficient $Y$. Positions §3 applies to arbitrary paired isometries. The sum of absolute complex determinants over maximal paired row minors equals one. The removed right multiplier contributes

$$
 \left|\det_{\mathbb C}(1+zY^*Y)^{-1/2}\right|
 =\frac1{\det_{\mathbb H}(1+zY^*Y)},
$$

where the denominator is the positive square root of the complex Gram determinant. For $r$ chosen rows from $Y$ there are $b-r$ identity rows. Expanding those full pairs leaves exactly the $r$ omitted identity columns. Every row-set and column-set choice occurs once. Scaling $2r$ complex rows by $\sqrt z$ contributes $z^r$. This proves

$$
 \det_{\mathbb H}(1+zY^*Y)
 =\sum_{\substack{0\le r\le\min(a,b)\\\mathrm{minor\ sizes}}}
 z^r\sum_{\substack{|I'|=|J'|=r\\\mathrm{paired\ row\ and\ column\ sets}}}
 |\det_{\mathbb C}Y_{I',J'}|.
$$

There is no further square on a paired minor. Empty row or column dimensions give the constant one.

For the augmented $Y$ in §2 of the manuscript the $h_-$ bottom rows and $h_+$ right columns are independently scaled by $\sqrt u$ from their values at $u=1$. This is valid at their intersection since that block is zero. Each selected such line contributes one power of $u$. In $[u^h z^{h+m}]$ every one must occur. The upper and left counts are respectively $h+m-h_-=k_+$ and $h+m-h_+=k_-$. Conversely every admissible pair of sets appears once.

Using $E_+^*L=0$ first gives

$$
 Y^*Y=
 \begin{pmatrix}
 L^*L+uE_-E_-^*&0\\
 0&u1_{h_+}
 \end{pmatrix}.
$$

Now $LE_-=0$ implies $(L^*L)E_-E_-^*=E_-E_-^*(L^*L)=0$. With $s_l$ the squared singular values of $L$ counted once per quaternionic spectral line,

$$
 [u^h z^{h+m}](1+zu)^h
      \prod_{l\ {\rm spectral\ lines}}(1+zs_l)
 =[z^m]\prod_{l\ {\rm spectral\ lines}}(1+zs_l)=e_m((s_l)_l).
$$

This gives (1), also for unequal kernel dimensions, $m=0$ and $m$ above the rank. Equal singular values on distinct lines may both enter. A specific spectral line occurs at most once.

The orthogonality requirements matter. In two quaternionic dimensions take $L=\operatorname{diag}(1,0)$, $m=1$, $E_+$ the first coordinate line and $h_-=0$. Both possible selected columns are dependent on the forced kernel column, so the sum vanishes while $e_1=1$. Exchanging row and column roles gives the same failure on dropping $LE_-=0$ alone. Both examples are outside the hypotheses.

## 3. Matching with noncommuting quaternionic entries

Take $K_{+-}=A+L$. In the root of the absolute complex determinant hold all but one quaternionic column fixed. If those columns are dependent every completion is singular. Otherwise a left paired unitary takes their span onto all but the last quaternionic coordinate. With the moving column last, the complex determinant is block triangular. Its absolute square root is a fixed nonnegative factor times the norm of the last quaternionic entry, since a quaternion $q$ in complex form has determinant $|q|^2$. Real subadditivity follows even for noncommuting entries.

Apply this argument one left column at a time. The $L$ option retains the whole bottom portion $-E_-^*R_-$ of that column. Each $A$ option keeps only one upper entry, with bottom portion zero. Two such columns using one row are dependent. For distinct chosen rows and columns, permute pairs to the front. The selected columns form a diagonal quaternionic block over a zero block, leaving the complementary augmented minor. For matching $M$ and unmatched line sets $I_M,J_M$ the root of the absolute determinant therefore equals

$$
 \left(\prod_{(i,j)\in M}|A_{ij}|\right)
 \left|\det_{\mathbb C}T(L;I_M,J_M)\right|^{1/2}.
$$

This uses the complex determinant of a block triangular matrix. No reordering of quaternion products enters. With $p=|M|>m$, the $h_+$ right columns have only $k_+-p<h_+$ upper rows available. The term vanishes. Thus (2) follows with multiplicity one per matching. The argument does not require common singular vectors of $A,L$.

## 4. Weighted estimate and ordered coefficients

For $t_{ij}$ the clipped chord of tree moments (3), the scalar $w(t)=t^4(1+\log(1/t))^2$ is positive and at most one on the mesh interval $[1/N,1]$. The matching is a forest on **line labels**, including when several labels occupy a single site. Extending it to a spanning tree gives $w_N\le\prod_{(i,j)\in M}w(t_{ij})$ for the minimum tree weight. For $k\le1$ use the empty product. There are $\binom{k_+}{p}\binom{k_-}{p}p!$ matchings of size $p$, so Cauchy–Schwarz after (2) costs precisely the stated sum $C_{k_+,k_-,m}$.

Return to $x_b=2/(b+1)$. Define $H$ as in (3) by summing $x_b^2 w(t_{ij})|A_{ij}|^2$ over all **plus-first** opposite line pairs. Fix the unmatched sets. An admissible matching of size $p$ admits $p!$ orders. Dropping exclusions on these ordered lists gives a nonnegative upper bound $H^p/p!$ on their unordered sum including $x_b^{2p}$. This factorial remains even if several endpoints have the same site. The residual sets have sizes $h_++m-p$ and $h_-+m-p$. By (1),

$$
 x_b^{k-2p}
 \sum_{\substack{|I_M|=h_++m-p,\ |J_M|=h_-+m-p\\\mathrm{unmatched\ line\ sets}}}
       |\det_{\mathbb C}T(L;I_M,J_M)|
   =x_b^{h+2(m-p)}e_{m-p}((s_l)_l)
   =x_b^h e_{m-p}((x_b^2s_l)_l).
$$

Combining these estimates and the common $p_{\rm red}$ gives (3). In particular $m=0$ has only the forced-kernel contribution, and the empty selection on an invertible field gives the vacuum.

Tree moments (1) polarizes the affine dependence on each individual line strength. An identical line cannot receive two insertion labels in this polynomial. This is the meaning of its zero contribution. A literal square of a centered Grassmann factor would instead give $(\lambda^T C P_i\lambda/2-1)^2=1-\lambda^T C P_i\lambda$. Distinct lines at a coincident site remain. Since the labels list plus first and minus second, each pair of subsets has $k_+!k_-!$ orders. All give the same minimum tree weight and the same centered reading. Thus at a fixed pair of counts,

$$
 \mu_N(w_N)
 =\frac{k_+!k_-!}{Z_0}\int x_b^k
   \sum_{\substack{|I|=k_+,\ |J|=k_-\\\mathrm{line\ sets}}}
        w_N B(I,J)\,d\mu_\beta .
$$

Here $d\mu_\beta$ is the original smooth collar measure and $Z_0$ the integrated massless vacuum. Apply (3) on each balanced stratum with its own $h,m$ and zero elsewhere. There is no division by a fixed-field Pfaffian and no assumed integrability estimate for an arbitrary choice of the split.

## Submitted checker

I ran this shell block at the repository root with Python 3.13.2. All 9,541 checks passed. The submitted manuscript passed strict KaTeX parsing of eight displays and 74 inline expressions.

```sh
rev=81172d0b2c9c086726552e0c70bc2ec5cf4c4784
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~3"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_soft_minors_dec16.md check_overlap_soft_minors_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_soft_minors_dec16.py" | python3 -I -B -
```

```text
81172d0b2c9c086726552e0c70bc2ec5cf4c4784 f31b662c57503dd39269c29085aadae356de7197 d1819ed1e56eb9059ad748068fba096aa5dbcc7d
d1819ed1e56eb9059ad748068fba096aa5dbcc7d a6d8af1fc9ccd0875d14acf1374a1aa3cf161117 cfb8126f38f9b5de255e59db5be34639f26ec690
9cb19ba623008afe624e87358c7712ce1859dd82 5acee41465353654930f6aa594147471e5031390 663477021a165941173251130af3282fbbb93757 f09dc450fd5b4bbb11179385b6007b544258d1b8
A n1/research/overlap_adjoint_20261205/check_overlap_soft_minors_dec16.py
A n1/research/overlap_adjoint_20261205/overlap_soft_minors_dec16.md
c014c05ed04e5cba4fb18c4f936c62149c9d189c
a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662  -
ad2e466fe7a6cf0631e367a44dc00c2b6e533dd4
ba38d7efad89bfbfa6152ff73ec6398f60a60d9632b3a3b8f4a4742d2e88cf1a  -
{'noncommuting': 1, 'orthogonal': 52, 'quaternion determinant': 1624, 'forest': 6028, 'matching count': 812, 'squared expansion': 812, 'forced rows and columns': 106, 'weighted minors': 106}
9541 exact checks passed
```

## Independent diagnostic

I ran this block with `python3 -I -B -`, Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 4,361 checks passed.

The rectangular tests compare all paired minors to the **square** of the proposed Gram expansion by taking the full complex Gram determinant. They include empty dimensions and rank loss. I used paired reflectors to rotate the full kernel and complement. The spectra include repeated and zero entries. Two experiments have noncommuting Gram matrices of the summands. All 218 instances of the unsquared inequality were tested. When the sum of squared terms is insufficient, the code divides each square by the positive target square, then rounds each positive root down at denominator $2^{64}$ by integer square root. Their lower sum reaches one in all 60 such cases.

Four square algebraic examples have $(h_+,h_-)=(0,0),(1,1),(3,1),(0,2)$. On the complement I invert the identity plus the skew-Hermitian off-diagonal matrix with block $A+L$. On the full kernel $D=0$. The reduced weight is the positively oriented Pfaffian after filling the kernel with identity. Expanding centered factors via complementary Pfaffians tests all 1,024 subsets, including 835 forbidden by the selection rule. These are finite algebraic tests without any assertion of gauge realizability.

The three test sites on a circle have distinct separations of one third in shortest distance, so all distinct-site weights are one. A minimum tree has contact count equal to the number of labels minus the number of occupied sites. The code compares both sides of (3) as polynomials in the contact weight on $[0,1]$. Nonnegative partial sums of coefficients of the difference suffice, by multiplying each partial sum except the last by the corresponding power times one minus the weight, and the last by the final power. Ordered lists are counted independently.

```python
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod
import sympy as sp
from sympy.polys.domains import QQ_I as Q

counts = Counter()
def test(name, ok):
    assert ok, name
    counts[name] += 1

def expand(A):
    return A.applyfunc(sp.expand)

def det(A):
    return sp.expand(A.det(method="domain-ge"))

def quat(u, v):
    return sp.Matrix([[u, v], [-sp.conjugate(v), sp.conjugate(u)]])

def slots(I):
    return [2*i+j for i in I for j in range(2)]

def sums(A):
    a, b = A.rows//2, A.cols//2
    return [sum(det(A.extract(slots(I), slots(J)))
                for I in combinations(range(a), k) for J in combinations(range(b), k))
            for k in range(min(a, b)+1)]

def block(i, j):
    return quat(i-j+sp.I, 1+2*i+sp.I*j)

def dense(a, b):
    return sp.Matrix.vstack(*[sp.Matrix.hstack(*[block(i, j) for j in range(b)])
                              for i in range(a)])

test("noncommuting", block(0, 1)*block(1, 0) != block(1, 0)*block(0, 1))
Y = dense(3, 4)
for A in (Y, Y.H, Y[:, :4], Y[:, :2].row_join(Y[:, :2]), sp.zeros(6, 0), sp.zeros(0, 4)):
    poly = sums(A)
    for z in (0, 1, 2, 5, 23, 37, 61, 89, 101):
        value = sum(c*z**k for k, c in enumerate(poly))
        test("rectangular Gram", value >= 0 and
             value**2 == det(sp.eye(A.cols)+z*expand(A.H*A)))

bad = sp.diag(1, 1, 0, 0)
kernel = sp.eye(4)[:, :2]
for i in (0, 1):
    Lcol = bad[:, 2*i:2*i+2]
    test("range condition", det(Lcol.row_join(kernel)) == 0)
    test("domain condition", det(Lcol.H.col_join(-kernel.H)) == 0)
test("lost singular value", sums(bad)[1] == 1)

def frame(n, delta):
    v = sp.Matrix.vstack(*[block(i+delta, i+1) for i in range(n)])
    norm = expand(v.H*v)[0, 0]
    U = sp.eye(2*n)-2*expand(v*v.H)/norm
    test("paired reflector", expand(U.H*U) == sp.eye(2*n))
    return U

def pfaffians(S):
    matrix = [[Q.convert(x) for x in row] for row in S.tolist()]
    @cache
    def pf(ids):
        if not ids:
            return Q.one
        return sum(((-1)**(r+1)*matrix[ids[0]][j]*pf(ids[1:r]+ids[r+1:])
                    for r, j in enumerate(ids[1:], 1) if matrix[ids[0]][j]), Q.zero)
    return pf

def berezin(K, E, G):
    n = K.rows
    J = sp.kronecker_product(sp.eye(n), quat(0, 1))
    C = -J*sp.diag(sp.eye(n), -sp.eye(n))
    W = sp.zeros(n).row_join(K).col_join((-K.H).row_join(sp.zeros(n)))
    P = sp.diag(expand(E*E.H), expand(G*G.H))
    D = expand((sp.eye(2*n)+W).inv(method="DM")-P)
    test("full kernel", expand(D*P) == sp.zeros(2*n) and
         expand(D*(sp.eye(2*n)+W)) == sp.eye(2*n)-P)
    test("half circle", expand(2*D.H*D) == D+D.H)
    test("orientation", (C*D).T == -C*D and
         pfaffians(C)(tuple(range(2*n))) == Q.one)
    red = pfaffians(C*(D+P))(tuple(range(2*n)))
    test("reduced weight", red.y == 0 and red.x > 0)
    pf = pfaffians(C*D)
    @cache
    def integral(labels):
        if not labels:
            return pf(tuple(range(2*n)))
        value = Q.zero
        for r in range(len(labels)+1):
            for S in combinations(labels, r):
                sign = (-1)**(len(labels)-r+sum(i < n//2 for i in S))
                kept = tuple(i for i in range(2*n) if i//2 not in S)
                value += sign*pf(kept)
        return value
    return integral, red

def setup(a, b, hp, hm):
    U, V = frame(a, 0), frame(b, 1)
    E, G = U[:, :2*hp], V[:, :2*hm]
    L, A = sp.zeros(2*a, 2*b), sp.zeros(2*a, 2*b)
    d = min(a-hp, b-hm)
    spectrum = [4, 4, 9, 0][:d]
    for i in range(hp, a):
        for j in range(hm, b):
            A[2*i:2*i+2, 2*j:2*j+2] = block(i, j)/3
    for i, s in enumerate(spectrum):
        L[2*(hp+i):2*(hp+i+1), 2*(hm+i):2*(hm+i+1)] = sp.sqrt(s)*quat(sp.I, 0)
    L, A = [expand(U*M*V.H) for M in (L, A)]
    test("orthogonality", expand(E.H*L) == sp.zeros(2*hp, 2*b)
         and expand(L*G) == sp.zeros(2*a, 2*hm))
    if d >= 3:
        P, R = expand(A.H*A), expand(L.H*L)
        test("different axes", expand(P*R-R*P) != sp.zeros(2*b))
    return E, G, L, A, spectrum

def symmetric(s, m):
    return sum(prod(t) for t in combinations(s, m))

def test_triangle(value, terms):
    if value and sum(terms) < value:
        scale = 2**64
        lower = 0
        for x in terms:
            num, den = (x/value).as_numer_denom()
            lower += isqrt(int(num)*scale*scale//int(den))
        test("root sum needed", lower >= scale)
    else:
        test("direct triangle", sum(terms) >= value)

def experiment(a, b, hp, hm):
    E, G, L, A, s = setup(a, b, hp, hm)
    ia, ib = range(a), range(b)
    q = {(i, j): det(A.extract(slots((i,)), slots((j,)))) for i in ia for j in ib}
    # All distinct sites separated by at least one third around the circle.
    sx, sy = [i//2 for i in ia], [2-j//2 for j in ib]
    def contacts(I, J):
        return len(I)+len(J)-len({sx[i] for i in I} | {sy[j] for j in J})
    x = sp.Rational(2, 3**2+1)
    h0, h1 = [x**2*sum(q[i, j] for i in ia for j in ib if (sx[i] == sy[j]) == same)
              for same in (False, True)]
    def augmented(M, I, J):
        r, c = slots(I), slots(J)
        T = M.extract(r, c).row_join(E[r, :])
        T = T.col_join((-G[c, :].H).row_join(sp.zeros(2*hm, 2*hp)))
        d = det(T)
        test("paired sign", d.is_Rational and d >= 0)
        return d
    soft, raw = {}, {}
    for m in range(len(s)+1):
        kp, km = hp+m, hm+m
        k = kp+km
        C = sum(comb(kp, p)*comb(km, p)*factorial(p) for p in range(m+1))
        exact = [0]*(k+1)
        relaxed = [0]*(k+1)
        mass = 0
        for I in combinations(ia, kp):
            for J in combinations(ib, km):
                soft[I, J] = augmented(L, I, J)
                raw[I, J] = v = augmented(A+L, I, J)
                mass += soft[I, J]
                r = contacts(I, J)
                exact[r] += x**k*v
                terms = []
                for p in range(m+1):
                    for left in combinations(I, p):
                        for right in permutations(J, p):
                            U = tuple(i for i in I if i not in left)
                            V = tuple(j for j in J if j not in right)
                            M = list(zip(left, right))
                            terms.append(soft[U, V]*prod(q[e] for e in M))
                            test("tree contacts", r >= sum(sx[i] == sy[j] for i, j in M))
                test_triangle(v, terms)
                test("matching bound", len(terms) == C and v <= C*sum(terms))
        test("kernel coefficient", mass == symmetric(s, m))
        for p in range(m+1):
            factor = C*x**(hp+hm+2*(m-p))*symmetric(s, m-p)/sp.factorial(p)
            for r in range(p+1):
                relaxed[r] += factor*comb(p, r)*h0**(p-r)*h1**r
        for r in range(k+1):
            test("weight interval", sum(exact[:r+1]) <= sum(relaxed[:r+1]))
        ordered = [0]*(k+1)
        for I, J in product(permutations(ia, kp), permutations(ib, km)):
            ordered[contacts(I, J)] += x**k*raw[tuple(sorted(I)), tuple(sorted(J))]
        test("ordered coefficient", ordered == [factorial(kp)*factorial(km)*v for v in exact])
    if a == b == 4:
        integral, red = berezin(A+L, E, G)
        for bits in range(1 << (a+b)):
            labels = tuple(i for i in range(a+b) if bits >> i & 1)
            I = tuple(i for i in labels if i < a)
            J = tuple(i-a for i in labels if i >= a)
            if (I, J) in raw:
                test("undivided", integral(labels) == red*Q.convert(raw[I, J]))
            else:
                test("selection", integral(labels) == Q.zero)

for args in ((2, 3, 0, 1), (4, 3, 1, 2), (3, 2, 3, 2),
             (4, 4, 0, 0), (4, 4, 1, 1), (4, 4, 3, 1), (4, 4, 0, 2)):
    experiment(*args)
print(dict(counts))
print(sum(counts.values()), "independent checks passed")
```

```text
{'noncommuting': 1, 'rectangular Gram': 54, 'range condition': 2, 'domain condition': 2, 'lost singular value': 1, 'paired reflector': 14, 'orthogonality': 7, 'paired sign': 436, 'tree contacts': 2222, 'direct triangle': 158, 'matching bound': 218, 'kernel coefficient': 20, 'weight interval': 104, 'ordered coefficient': 20, 'root sum needed': 60, 'different axes': 2, 'full kernel': 4, 'half circle': 4, 'orientation': 4, 'reduced weight': 4, 'undivided': 189, 'selection': 835}
4361 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
