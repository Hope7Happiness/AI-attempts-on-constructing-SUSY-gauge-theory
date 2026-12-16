# Technical review of the tree-moment bound for the physical terminal Pfaffian

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted at the stated scope.** I found no blocking defect in (1)–(7). The affinity comparison has constant one. The weighted inverse bound holds for repeated cells and exact contacts. Condition (6) is sufficient at fixed terminal resolution. Its interacting estimate remains open. The borderline example proves divergence of the inverse test with the logarithm removed.

I authored neither addition. I previously reviewed distinct sites, the collision paper, simultaneous point evaluation, kernel growth and terminal contacts. This is internal AI review without Lean elaboration. The submitted checker passed 2,577 exact checks. My independent diagnostic passed 3,513.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_tree_moments_dec15.md`. The diff from the sole parent adds the proof and checker. The diff from input main adds eight proof and checker pairs.

| label | commit | tree |
|---|---|---|
| Reviewed commit | `8ab249bb7a3c543fd97794f6a8c81f131ba24485` | `13daf37003130473f86a4308c31528c4d14fbdfe` |
| Sole parent, corrected mixed minor | `792f0251698116775eeefdae589d4a0af403343e` | `2cb132e606e8afedcda9d5be84fd469b0f69b30f` |
| Original mixed minor | `d679671136c65476fb702a7b2124d01640b5ccc4` | `c79c3e3258a64ec6f4cd6905ee1d7cb85873108c` |
| Terminal contacts | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` | `f086acabd705564626abb5a54848e2aa96478eb7` |
| Terminal distances | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `b6bca7023c8a13d8672513cc9eec6253b8d05683` |
| Kernel growth | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `908bcb4b49a6e5f50566a504aa678156a4282de3` |
| Contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` |
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` |

## Pinned inputs

I matched the four named inputs and the upstream physical averaging convention in the subject directory. The parent adds the selection hypothesis to §3 of the original mixed minor. The transport argument uses the corrected file, including (1), (2) and §4.

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `overlap_tree_moments_dec15.md` | `8ab249bb7a3c543fd97794f6a8c81f131ba24485` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `check_overlap_tree_moments_dec15.py` | `8ab249bb7a3c543fd97794f6a8c81f131ba24485` | `982ae03ad2f831269455e4b11f8e20d239071b65` | `ab7f17e1793ddcdc93596b15039d41a4e35fc05d03b939c34b437aa358a4e5e7` |
| `overlap_centered_minors_dec15.md` | `792f0251698116775eeefdae589d4a0af403343e` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `reflected_chiral_powers.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `terminal_quadratic_response.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` | `345dfe91c4a64d22ae3b56e1e26b9bdd3510d333abc4fbb6771bf09f50c4e1bf` |
| `terminal_normalization_equivalence.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `separation_moment_physical_source.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30` | `bb201ede997ccdd682f030606180195df12a3d9ee483213109ece93dd3ff4ed8` |

I ran the following from the repository root.

```sh
git log -10 --format='%H %T %P' 8ab249bb7a3c543fd97794f6a8c81f131ba24485
git diff --name-status 792f0251698116775eeefdae589d4a0af403343e 8ab249bb7a3c543fd97794f6a8c81f131ba24485
git diff --name-status 8609bef29759ff6a5b72832e53b27aed12bca160 8ab249bb7a3c543fd97794f6a8c81f131ba24485
git diff d679671136c65476fb702a7b2124d01640b5ccc4 792f0251698116775eeefdae589d4a0af403343e -- n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "8ab249bb7a3c543fd97794f6a8c81f131ba24485"
parent = "792f0251698116775eeefdae589d4a0af403343e"
base = "8609bef29759ff6a5b72832e53b27aed12bca160"
folder = "n1/research/overlap_adjoint_20261205/"
for pin,name in ((subject,"overlap_tree_moments_dec15.md"),
                 (subject,"check_overlap_tree_moments_dec15.py"),
                 (parent,"overlap_centered_minors_dec15.md"),
                 (base,"reflected_chiral_powers.md"),
                 (base,"terminal_quadratic_response.md"),
                 (base,"terminal_normalization_equivalence.md"),
                 (base,"separation_moment_physical_source.md")):
    blob = git("rev-parse",pin+":"+folder+name).decode().strip()
    assert blob == git("rev-parse",subject+":"+folder+name).decode().strip()
    print(pin,name,blob,sha256(git("cat-file","blob",blob)).hexdigest())
PY
```

## Technical recheck

### 1. Contacts and ordered lists, lines 10–54

Use the massless thermal adjoint half overlap $D$, original seam, smooth collar and positive Majorana exponent at $N=32b$, $b=3^j\ge3$, $V=N^4$. The gauge measure is $d\mu_\beta$, its massless vacuum integral $Z_0>0$, and the physical strength $x_b=2/(b+1)$. With charge $C$ and Grassmann column $\lambda$, the quadratic $S_i=\lambda^T C P_i\lambda/2$ of a single paired line projection $P_i$ has $S_i^2=0$. Hence for a common strength $u$ on the three lines of one site and chirality,

$$
\prod_{i\ \mathrm{colors}}[1+u(S_i-1)]
=(1-u)^3\exp\!\left[\frac{u}{1-u}
\sum_{i\ \mathrm{colors}}S_i\right].
$$

The sum uses the projection onto the whole local chirality. This gives color-frame independence, including singular fields by polynomial continuation. Assigning separate labels to the $k_+$ plus and $k_-$ minus insertions and extracting their joint coefficient selects each line at most once. An identical line repeated in a list has zero coefficient because its factor is affine. In fact $(S_i-1)^2=1-2S_i$. The prescribed contact rule is the coefficient of a product of line factors. Distinct lines at one site remain available, with plus and minus choices independent. For two labels of one chirality at the same site every unordered pair of different lines occurs twice. For one plus and one minus all nine color pairs are allowed.

For a tuple $X$ of $k=k_++k_-\ge1$ physical sites, the resulting ordered sum of the undivided readings $B(I,J)$ over fine plus and minus lists is the integrand of (1). The factor outside is exactly $x_b^k/Z_0$. The mixed minor includes the entire kernel with $h_\pm$ paired lines and vanishes unless $k_+-h_+=k_--h_-\ge0$. When allowed, it is the product $p_{\rm red}$ of square roots of all positive singular values times the modulus of the complex determinant in the cited (2). This proves positivity with the full complementary inverse retained. Finiteness at fixed cutoff follows directly from the original Berezin polynomial.

### 2. Affinity and color constant, lines 56–85

The selected terminal lines are pulled back as the paired inclusions $R_\pm$ under $Q_b^*$. In the square quaternionic matrix $T$ of the mixed minor, a plus label enters one row and a minus label one column. With the other rows independent, a right quaternionic unitary puts them in the first coordinates. Expansion in the last paired coordinate shows that $|\det_{\mathbb C}T|^{1/2}$ is a fixed nonnegative factor times the quaternion norm of that coordinate of the remaining row. Dependent rows give zero. Adjunction gives the column version. Thus all rows and columns can be expanded successively using absolute coefficient norms. This step needs no orthogonality of the intermediate lists. Repeated rows or columns give zero at the end.

Each terminal line has three quaternionic components at its assigned fine site. Their squared norms sum to $b^{-4}$ inside its cell and zero outside, by the $b^{-2}$ coefficient and the isometric transport of the physical averaging convention, line 52. For each tuple, sum over all color choices, including zero-reading lists. The squared norm of the product coefficients factors over labels and is

$$
\prod_{i=1}^k b^{-4}\mathbf1_{\{X_i\ \mathrm{in\ assigned\ cell}\}}
=\lambda_N(\{X\}).
$$

Here $\lambda_N$ uses independent uniform draws even when cells coincide. Restricting to valid lists can only decrease that squared norm. Cauchy–Schwarz at fixed tuple and field gives

$$
\sqrt{B(R_+,R_-)}
\le\sum_{X\ \mathrm{tuples}}\sqrt{\lambda_N(\{X\})}
\left(\sum_{I,J\ \mathrm{line\ lists\ at}\ X}B(I,J)\right)^{1/2}.
$$

Taking the $L^2$ norm with measure $x_b^k\,d\mu_\beta/Z_0$ and applying the triangle inequality gives (2) exactly. The factor $p_{\rm red}$ occurs on both sides inside the readings at each field. Neither summing the three color choices nor taking the gauge norm introduces a dimension factor.

### 3. One edge and the mesh, lines 87–140

For a squared pair chord $q_{ij}$ let $t_{ij}=\max(N^{-1},\min(1,\sqrt{q_{ij}}))$. The edge weight $w(t)=t^4(1+\log(1/t))^2$ satisfies

$$
w'(t)=2t^3(1+\log(1/t))(1+2\log(1/t))>0,\qquad 0<t\le1 .
$$

Thus every edge has strictly positive weight. The minimum product $w_N$ over spanning trees on the labels is positive even at a repeated tuple. A cluster of $l$ coincident points allows $l-1$ internal edges of weight $N^{-4}(1+\log N)^2$, and disjoint cluster trees extend to a spanning tree. In (4) ordinary Cauchy–Schwarz applies to the two factors $\sqrt{\lambda_N(\{X\})/w_N(X)}$ and $\sqrt{w_N(X)\mu_N(\{X\})}$ on any subset.

Condition on the parent label's position. For $N^{-1}\le u<1$, a child with $t_{ij}\le u$ has every shortest coordinate displacement at most $u/4$, since $2|\sin(\pi h)|\ge4|h|$ for $|h|\le1/2$. This works across the torus seam. The conditional probability is bounded by

$$
b^{-4}(1+Nu/2)^4
\le b^{-4}(3Nu/2)^4=48^4u^4 .
$$

It is zero below the mesh and bounded by the same expression at one. The bound includes an exactly coincident child in the same cell. On $2^{-j-1}<t_{ij}\le2^{-j}$, $j\ge0$, the conditional contribution of the reciprocal weight is at most

$$
\frac{2^{4(j+1)}48^4\,2^{-4j}}{(1+j\log2)^2}
\le\frac{64\cdot48^4}{(j+2)^2}
\le64\cdot48^4\left(\frac1{j+1}-\frac1{j+2}\right).
$$

For $0<\rho<1/2$ use the first possible shell index $J=\lfloor\log(1/\rho)/\log2\rfloor$. Summing from $J$ gives at most $64\cdot48^4/(J+1)$, with $1+\log(1/\rho)\le(1+\log2)(J+1)$. Summing from zero gives the unrestricted one-edge bound.

### 4. Tree exchange, leaf removal and the borderline, lines 142–153 and 206–219

The maximum inverse product is bounded by the sum of inverse products. For $k\ge2$ there are $k^{k-2}$ labeled trees. Removing one leaf integrates a single edge against the fixed parent because the positions are independent under $\lambda_N$. Iteration gives

$$
\lambda_N(1/w_N)\le k^{k-2}(64\cdot48^4)^{k-1}.
$$

On $\min_{i<j}t_{ij}\le\rho$ choose an edge attaining the minimum. Adding it to a minimizing tree missing that edge creates a cycle. Removing another edge of this cycle cannot increase the product by monotonicity. Hence one may sum over trees with one marked edge restricted to $t_{ij}\le\rho$, without conditioning the other labels on the event of being shortest. Root the tree at one endpoint of the marked edge and leave that edge until last. At most $k-1$ marks per tree are used, giving

$$
\lambda_N\!\left(\mathbf1_{\{\min_{i<j}t_{ij}\le\rho\}}/w_N\right)
\le\frac{(k-1)k^{k-2}(64\cdot48^4)^{k-1}(1+\log2)}
         {1+\log(1/\rho)} .
$$

This proves (5), including ties. The constants are independent of the cell assignments.

For $k=2$ and equal cells, a first site in the central half of each axis has probability bounded below uniformly for large $b$. For dyadic $l$ with $1\le l\le b/16$, positive coordinate displacements in $[l,2l)$ stay in the cell and the $l^4$ choices give $t_{12}\le8\pi l/N$. Their conditional contribution to the inverse test with weight $t^4$ is at least

$$
l^4 b^{-4}\left(\frac{N}{8\pi l}\right)^4=\frac{256}{\pi^4}.
$$

The shells are disjoint and their number diverges. This concerns the auxiliary product measure. It leaves open whether a logarithm is needed for the actual local readings.

### 5. Terminal normalization and scope, lines 155–205

The terminal complex rank is $r=12\cdot32^4$. Multiply the centered factors over all $r/2$ terminal lines and integrate the fine fermions. At common strength $u$ the result is

$$
(1-u)^{r/2}\operatorname{Pf}\!\left(C[D+u Q_b^*Q_b/(1-u)]\right).
$$

Each subset $S$ contributes once. The labels in (1) are ordered. At $u=x_b$, for $c_b=(1-b^{-1})/2$,

$$
\frac{x_b}{1-x_b}=\frac{2}{b-1}=\frac1{bc_b},\qquad
\frac{c_b}{1-x_b}=\frac{b+1}{2b}.
$$

Restoring $c_b^{r/2}$ on the raw Pfaffian gives the top density $T_b$ with outer factor $[(1+b^{-1})/2]^{r/2}$ on the centered expansion. The empty subset integrates to $Z_0$. This gives (7) without dividing by any fieldwise vacuum. For each nonempty subset, squaring (2) and applying (4) gives

$$
\frac{x_b^{|S|}}{Z_0}\int B(R_+(S),R_-(S))\,d\mu_\beta
\le\lambda_N(1/w_N)\,\mu_N(w_N).
$$

For $k=1$ the weight equals one. For all higher counts use (5). The finite sum at fixed rank is uniformly bounded under (6). The terminal normalization bound for a coordinate subset $J$ of size $k$ gives $|I_J|\le2^k c_b^{(k-r)/2} T_b\le2^r3^{r/2}T_b$ for its unnormalized word $I_J$. Uniformly bounded gauge spectators cost at most their supremum norm. The conclusion applies at fixed physical resolution.

For $N\ge1/\rho$ the event of shortest chord at most $\rho$ is exactly the restricted event in (5). Its contribution to the right side of (2) is at most $\sqrt{C_k\sup_N\mu_N(w_N)/(1+\log(1/\rho))}$. This estimate bounds the positive comparison. It supplies no spatial decomposition of the coherent terminal reading.

## Submitted checker rerun

The submitted checker tests the ordered and subset multiplicities, physical strengths, transport norm, tree exchange and inverse tails. Its borderline integer 256 verifies the algebraic factor after removing the common $\pi^{-4}$.

```sh
git show 8ab249bb7a3c543fd97794f6a8c81f131ba24485:n1/research/overlap_adjoint_20261205/check_overlap_tree_moments_dec15.py | python3 -I -B -
```

```text
{'ordering': 20, 'mass': 15, 'scalar': 15, 'selection': 60, 'orthogonal': 9, 'cell': 10, 'color': 10, 'trees': 4, 'mesh': 8, 'exchange': 720, 'inverse': 720, 'contacts': 720, 'tail': 64, 'borderline': 202}
2577 exact checks passed
```

## Independent exact diagnostic

I used one $b=3$ cell of 81 sites with three types of 27 sites and three distinct orthogonal color transports. In the real subalgebra of paired matrices the charge-oriented Pfaffian is the ordinary determinant on the real line labels. Indeed, multiplying by the chirality signs makes that real matrix symmetric, and adjoining the paired skew unit gives one Pfaffian factor per real eigenvalue. The charge orientation cancels the product of the chirality signs.

For each of two invertible examples, the fine plus-from-minus block is constant within each pair of types, with entries from the code matrix `K`. On normalized type sums it is $27$ times that matrix. The lifted terminal columns on those sums are `R` divided by $\sqrt3$. Thus the physical block is `9*R.T*K*R`. All inactive modes have unit Dirac operator. The third example has one constant kernel line of each chirality, zero vacuum, and vanishing complementary centered inverse. It contributes to (1) and (7). These are algebraic fixtures without a claim of gauge realization.

For $m=1,2$ plus and minus labels each, I compared the ordered fine sums with $(m!)^2$ times the minor sums. The repeated-row test includes identical lines and distinct sites of the same type with identical rows. The positive contact tests include tuples at a single site. I bounded each square root in the gauge mixture from below by an integer-certified rational and checked the stronger inequality with those lower bounds. In the rank-one example alone, the local sum at every pair equals the vacuum, and the transported reading equals $81^2$ times the vacuum. This attains equality in (2).

The four-dimensional counts use coordinate intervals. Separately I tested the tree inequalities on four independent finite one-axis samples at three short-edge thresholds. For displacement $h$ in lattice units, the first integer $j\ge0$ with $2^j\max(1,4h)\ge96$ gives $t\ge2^{-j}$. The rational inverse bound in the code follows by $\log2\ge1/2$. The weighted matrix-tree determinant sums products over all trees. Multiplying each short-edge weight by $1+t$ for a scalar polynomial variable $t$ and differentiating at zero counts every possible mark. The polynomial degree is at most three. I compared those determinants to greedy maximum inverse products and to the leaf bounds using conditional edge averages.

```python
from collections import Counter
from itertools import combinations,product
from math import factorial,isqrt
from sympy import Matrix,Rational as F,diag,eye,zeros

checks = Counter()
def check(key,ok):
    assert ok,key
    checks[key] += 1

# One b=3 cell, grouped into three types of 27 sites apiece.
O = []
for a in ([1,2,3],[3,-1,2],[2,3,-1]):
    v = Matrix(a)
    U = 2*v*v.T/v.dot(v)-eye(3)
    check("color rotation", U.T*U==eye(3) and U.det()==1)
    O.append(U)
R = Matrix.vstack(*O)
P = R*R.T/3
check("physical projection", P*P==P and P.trace()==3)
b,c,x = 3,F(1,3),F(1,2)
rank1 = R[:,0]*R[:,0].T
mix = Matrix(9,9,lambda i,j: ((i+3)*(j*j+2)+i*i+5*j)%17-8)
e = Matrix([int(i%3==0) for i in range(9)])
Pi = e*e.T/3
fields = []
for K in (rank1,mix,None):
    if K is None:
        D = eye(18)-diag(Pi,Pi)
        vacuum = 0
        H = R.T*e/3
        def reading(L,J):
            return (H[L[0]]*H[J[0]])**2 if len(L)==1 else 0
    else:
        Y = zeros(18)
        Y[:9,9:] = 27*K
        Y[9:,:9] = -27*K.T
        D = (eye(18)+Y).inv(method="DM")
        vacuum = D.det(method="domain-ge")
        check("vacuum", vacuum==1/(eye(9)+27**2*K.T*K).det(method="domain-ge"))
        H = 9*R.T*K*R
        def reading(L,J):
            return vacuum*H.extract(L,J).det()**2
    check("half overlap", D.T*D==(D+D.T)/2)
    coeff = {}
    for m in range(1,4):
        for L,J in product(combinations(range(3),m),repeat=2):
            coeff[L,J] = reading(L,J)
    direct = c**6*(D+diag(P,P)/(b*c)).det(method="domain-ge")
    expansion = vacuum+sum(x**(2*len(L))*v for (L,J),v in coeff.items())
    check("centered top", direct==((1+F(1,b))/2)**6*expansion)
    fields.append((K,vacuum,coeff))

weights = (F(3,7),F(5,3),F(1,11))
Z0 = sum(w*q[1] for w,q in zip(weights,fields))
for m in (1,2):
    labels = tuple(range(m))
    lhs = x**(2*m)*sum(w*q[2][labels,labels]
                       for w,q in zip(weights,fields))/Z0
    affinity = 0
    ordered = 0
    for X in product(range(3),repeat=2*m):
        local = 0
        for w,(K,vacuum,coeff) in zip(weights,fields):
            if K is None:
                mass = F(1,81**2) if m==1 else 0
            else:
                mass = 0
                for colors in product(range(3),repeat=2*m):
                    ids = [3*t+i for t,i in zip(X,colors)]
                    i,j = ids[0],ids[m]
                    z = K[i,j]
                    if m==2:
                        l,h = ids[1],ids[3]
                        z = z*K[l,h]-K[i,h]*K[l,j]
                        if i==l or j==h:
                            check("repeated line",z==0)
                    mass += vacuum*z*z
                if len(set(X))==1 and K is mix:
                    check("live contact",mass>0)
                if K is rank1 and m==1:
                    check("sharp local",mass==vacuum)
            local += w*mass
        ordered += 27**(2*m)*local
        # Rational lower certificate for each affinity summand.
        square = x**(2*m)*local/(Z0*81**(2*m))
        q = F(isqrt(int(square*2**256)),2**128)
        check("lower certificate",q*q<=square)
        affinity += 27**(2*m)*q
    check("gauge affinity",0<lhs<=affinity**2)
    expected = weights[-1]*int(m==1)
    for w,(K,vacuum,coeff) in zip(weights,fields[:-1]):
        G = 27**2*K.T*K
        elem = G.trace() if m==1 else (G.trace()**2-(G*G).trace())/2
        expected += w*vacuum*factorial(m)**2*elem
    check("ordered vs sets",ordered==expected)
check("sharp global",fields[0][2][(0,),(0,)]==81**2*fields[0][1])

# Conditional shell sizes, computed by four coordinate interval counts.
for width in (3,9,27):
    N = 32*width
    for center in (0,width//2,width-1,N-1,2*width):
        for j in range(1,N.bit_length()+2):
            u = F(1,2**j)
            side = sum(1
                       for x in range(width) if 4*min(abs(x-center),N-abs(x-center))<=N*u)
            count = side**4 if N*u>=1 else 0
            check("conditional shell",F(count,width**4)<=(48*u)**4)

# Test the leaf estimates via the weighted matrix-tree determinant.
# Four independent axis samples, three supports equal and one adjacent.
support = [range(3)]*3+[range(3,6)]
pairs = list(combinations(range(4),2))
def inv(h):
    j = next(i for i in range(8) if max(1,4*h)*2**i>=96)
    return F(4*16**j,(j+2)**2)
def total(edges,t,cut):
    L = zeros(4)
    for (i,j),h in edges.items():
        w = inv(h)*(1+t*int(h<=cut))
        L[i,i] += w
        L[j,j] += w
        L[i,j] -= w
        L[j,i] -= w
    return L[:3,:3].det()
def greedy(edges):
    group = list(range(4))
    w = 1
    for i,j in sorted(edges,key=edges.get):
        a,b = group[i],group[j]
        if a!=b:
            group = [b if g==a else g for g in group]
            w *= inv(edges[i,j])
    return w
M = max(sum(inv(abs(i-j)) for j in S)/3 for S in support for i in range(6))
for cut in (0,1,2):
    L = max(sum(inv(abs(i-j)) for j in S if abs(i-j)<=cut)/F(3)
            for S in support for i in range(6))
    average = tail = 0
    for X in product(*support):
        edges = {e:abs(X[e[0]]-X[e[1]]) for e in pairs}
        p = [total(edges,t,cut) for t in (-2,-1,0,1,2)]
        # Exact derivative at zero of a polynomial of degree at most three.
        marked = (8*(p[3]-p[1])-(p[4]-p[0]))/12
        peak = greedy(edges)
        check("tree sum",peak<=p[2])
        check("marked",marked>=peak if min(edges.values())<=cut else marked==0)
        average += p[2]/81
        tail += marked/81
    check("leaf",average<=16*M**3)
    check("marked leaf",tail<=48*M**2*L)
print(dict(checks))
print(sum(checks.values()),"exact checks passed")
```

```text
{'color rotation': 3, 'physical projection': 1, 'vacuum': 2, 'half overlap': 3, 'centered top': 3, 'sharp local': 9, 'live contact': 6, 'lower certificate': 90, 'gauge affinity': 2, 'ordered vs sets': 2, 'repeated line': 2754, 'sharp global': 1, 'conditional shell': 145, 'tree sum': 243, 'marked': 243, 'leaf': 3, 'marked leaf': 3}
3513 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
