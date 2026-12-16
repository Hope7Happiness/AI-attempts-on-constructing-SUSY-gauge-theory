# Technical review of chiral sector growth and the physical spread of the overlap kernel

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted at the stated scope.** I found no blocking defect in (1)–(7). The scale is field dependent. The uniform finite-order hypothesis gives the polynomial bound (2). The stronger decay in (7) uses weighted weak convergence with no limiting diagonal mass. The interacting Fourier limits and control of the full sector's covariant variation remain open.

I authored neither addition. I previously reviewed the distinct-sites and collision papers and simultaneous point evaluation. This is internal AI review without Lean elaboration. The submitted checker passed 14,428 exact checks. My independent diagnostic passed 1,170.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/overlap_adjoint_20261205/overlap_kernel_growth_dec15.md` |
| Reviewed commit | `0635345fb8ec9d40df364cd8c1fd797b563082e7` |
| Reviewed tree | `908bcb4b49a6e5f50566a504aa678156a4282de3` |
| Sole parent, contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` |
| Parent tree | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` |
| Distinct-sites tree | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` |
| Site-occupation tree | `1068fd8806f505faaac3ed2177c9cadceb1c3493` |
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` |
| Input-main tree | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` |
| Reviewed diff | Two additions against the sole parent, proof and checker |

## Pinned inputs

All nine files are in the subject directory. The seven named input blobs agree with their versions at the reviewed commit. The diff from input main adds four proof and checker pairs.

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `overlap_kernel_growth_dec15.md` | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `68bddb9489827195e8f46fbf63d85431f64b3c26` | `54d4a140e4a52fa214df523fa4dd31221042b14863e2710258b8c24e67119294` |
| `check_overlap_kernel_growth_dec15.py` | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `951a93dba03d6dddee5481f2f895c2eecfb3ffac` | `331541d9884cd0f775bd05963f4fad1638771f02e15c2c81f9b819c7c4266344` |
| `overlap_contact_order_dec15.md` | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` |
| `overlap_distinct_sites_dec15.md` | `93da907258df042776b5be09364ccbf1cde8d337` | `b32234ecea10049d93de219db08070f7c940e07b` | `b666763567ae1520d2789d0489d743fa324bfc8a98bb1e1e1b11a2e8af84c9b1` |
| `overlap_site_occupation_dec15.md` | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` |
| `overlap_chiral_positions_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `overlap_chiral_collision_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `2707f9c1a667840613584bb2a4e78e625a6f18bc` | `2f627667ded73231db7df50fba14f92afbdb25ae4c233fac7d85d78e8669ccb8` |
| `plaquette_low_mode_count.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `overlap_chiral_points_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `5c2c9c5bc4d9799a94ebcc4a0486613244929993` | `c7266286fe3fa66f729c326333b5c0380bac468239ef49f9b65a525653cac99d` |

I ran the following from the repository root.

```sh
git log -5 --format='%H %T %P' 0635345fb8ec9d40df364cd8c1fd797b563082e7
git diff --name-status 8559b8b6f4a404d19de8111c8db56e0be763ace9 0635345fb8ec9d40df364cd8c1fd797b563082e7
git diff --name-status 8609bef29759ff6a5b72832e53b27aed12bca160 0635345fb8ec9d40df364cd8c1fd797b563082e7
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "0635345fb8ec9d40df364cd8c1fd797b563082e7"
parent = "8559b8b6f4a404d19de8111c8db56e0be763ace9"
distinct = "93da907258df042776b5be09364ccbf1cde8d337"
occupation = "4c34c70862bfc82025c6ef68ffc940619ce7daf4"
base = "8609bef29759ff6a5b72832e53b27aed12bca160"
folder = "n1/research/overlap_adjoint_20261205/"
for pin,name in ((subject,"overlap_kernel_growth_dec15.md"),
                 (subject,"check_overlap_kernel_growth_dec15.py"),
                 (parent,"overlap_contact_order_dec15.md"),
                 (distinct,"overlap_distinct_sites_dec15.md"),
                 (occupation,"overlap_site_occupation_dec15.md"),
                 (base,"overlap_chiral_positions_dec15.md"),
                 (base,"overlap_chiral_collision_dec15.md"),
                 (base,"plaquette_low_mode_count.md"),
                 (base,"overlap_chiral_points_dec15.md")):
    blob = git("rev-parse",pin+":"+folder+name).decode().strip()
    assert blob == git("rev-parse",subject+":"+folder+name).decode().strip()
    print(pin,name,blob,sha256(git("cat-file","blob",blob)).hexdigest())
PY
```

## Technical recheck

### 1. Vacuum units and the mesh bound, lines 10–76

Keep the original thermal half overlap, gauge collar, positive Majorana exponent and centered sources at side $N=32\cdot3^j$. At order $d=2k\ge2$ in one chirality, the positions paper, lines 55–78 and 134–155, restricts contributions to the sector of exactly $4k$ complex zero modes, all of this chirality. At fixed links $U$ the sampled set of $d$ quaternionic lines is uniformly ordered to produce physical positions $X_1,\ldots,X_d$. Its total probability is one. For insertion strengths $t_j$,

$$
[t_1\cdots t_d]\left(\sum_{j\ \mathrm{insertion\ labels}}t_j\right)^d=d!.
$$

Thus the conditional expectation of a position test $F$ carries exactly the gauge weight $d!\,p_{\rm red}\,d\mu_\beta/Z_0$ on the sector. Here $p_{\rm red}$ is the product of square roots of positive singular values, $d\mu_\beta$ the original gauge measure and $Z_0$ the massless vacuum integral. This yields the ordered measure $Z_N$ of collision (1), including repeated sites.

For the shortest signed coordinate displacement $h$ of a pair $i<j$, the squared chord is $q_{ij}=\sum_{\ell\ \mathrm{axes}}4\sin^2(\pi h_\ell)$. Write $\delta=\min_{i<j}q_{ij}$, $\Delta=\{\delta=0\}$, $W_d=\prod_{i<j}q_{ij}$ and $M=\binom d2$. At every distinct pair at least one axis has $1/N\le |h_\ell|\le1/2$. Concavity on the half period gives

$$
\sqrt{q_{ij}}\ge 2\sin(\pi/N)\ge4/N.
$$

For nonnegative integer $m$ and positive integer $r$, off $\Delta$ this gives $\delta^{m/2}\ge (4/N)^m$ and $W_d^r\ge(4/N)^{2rM}$. Distinct sites (1) gives probability at least $(7/8)^d$ there at each contributing field. Integrating proves (1) including $m=0$, when only the indicator occurs.

For $\mu_N$ equal to $Z_N$ or a positive scalar multiple, contact order (1), lines 59–96, applies to the assumed smooth separated test bound with constant $C$ in the maximum coordinate derivative norm through order $m$. Its nonnegative shell tests have uniformly bounded norm and increase to at least $(\delta/16)^{m/2}$ off $\Delta$. Therefore

$$
\sup_n\mu_n(\mathbf1_{\Delta^c}\delta^{m/2})\le C_{d,m}C,\qquad
\mu_N(1)\le(8/7)^d(N/4)^m\sup_n\mu_n(\mathbf1_{\Delta^c}\delta^{m/2}).
$$

Any subtraction supported on $\Delta$ vanishes on these tests. This proves (2) for the original positive measures, with the distinct-sites inequality used before subtraction.

### 2. Scale and heat estimate, lines 78–142

With the unitary shifts $T_i$ including the seam, $L=\sum_{i\ \mathrm{axes}}(1-(T_i+T_i^*)/2)$ is positive semidefinite. Let $E$ be the paired isometry onto the sector kernel, $H_f=E^*f E$ for site multiplication by $f$, and $\tau=\operatorname{Tr}_{\mathbb C}/2$ on that kernel. Write $D$ for the half overlap and $W$ for thirty times the largest adjoint face chord within the stated four-step neighborhood. The low-mode form (3) gives

$$
0\le E^*LE\le14(DE)^*(DE)+H_W=H_W,\qquad \tau1=d .
$$

The trace is frame independent. It is measurable on the sector since the kernel projection is the spectral projection at zero. Replacing the trace in (3) by $\tau H_W$ can only increase the number $L_{\rm cell}$ of cells per axis up to the cap $N$.

For $B=L+N^{-2}1$ and heat time $v>0$, bound each path in operator norm by its scalar weight. The unitary path has norm one even with winding. The scalar periodic heat sum separates into four axes. For one axis the inequality $1-\cos(2\pi i/N)\ge8i^2/N^2$ for momentum labels $|i|\le N/2$ gives

$$
\frac1N\sum_{i\ \mathrm{momenta}}\exp[-v(1-\cos(2\pi i/N))]
\le\frac1N+\frac2N\int_0^\infty \exp(-8vt^2/N^2)\,dt
=\frac1N+\sqrt{\frac{\pi}{8v}}.
$$

Consequently at every site $x$, with $z=\sqrt v/N$,

$$
\|e^{-vB}(x,x)\|
\le v^{-2}(1+z)^4e^{-z^2}\le16v^{-2}.
$$

For $z\le1$ the power is at most sixteen. For $z\ge1$ use $(1+z)^4\le16z^4$ and $\sup_{z\ge1}z^4e^{-z^2}=4/e^2<1$. This uses the path proof in low-mode lines 39–43 directly and removes the factor twelve from the trace estimate. Positivity bounds every off-diagonal block by the geometric mean of the diagonal norms.

For a cube $A$ containing $|A|$ sites, block row and column sums bound the compressed heat norm by $16|A|v^{-2}$, while contraction bounds it by one. At the crossing time $4\sqrt{|A|}$,

$$
\|\mathbf1_A B^{-1}\mathbf1_A\|
\le4\sqrt{|A|}+\int_{4\sqrt{|A|}}^\infty16|A|v^{-2}\,dv
=8\sqrt{|A|}.
$$

Apply $\mathbf1_A B^{-1/2}$ to $B^{1/2}E$ and take half the squared Hilbert–Schmidt norm. The squared operator norm of the first factor is the norm just bounded. If $L_{\rm cell}<N$, any translated half-open cube satisfies $|A|\le\lceil N/L_{\rm cell}\rceil^4\le(2N/L_{\rm cell})^4$, even across the seam. Hence

$$
\tau H_{\mathbf1_A}
\le 8\sqrt{|A|}\big(\tau(E^*LE)+d/N^2\big)
\le \frac{32(N^2\tau(E^*LE)+d)}{L_{\rm cell}^2}\le1 .
$$

The last inequality uses the upward rounding in (3). If the cap is active, the denominator need not dominate that numerator. Each half-open cube then contains precisely one site, so occupation (2) gives $\tau H_{\mathbf1_A}\le610887/2000000$. This covers also rounding to exactly $N$ and proves (4).

### 3. Randomized origin and positive separation, lines 144–191

Condition on $U$ and fix $L_{\rm cell}$. At every origin the distinct-cells bound (2) gives probability at least $e^{-d}$ for all labels to occupy different cells. The uniformly translated origin is independent of the tuple. Conditional on the tuple, the lexicographically first shortest pair is fixed even in a tie. In each coordinate its split probability is $\min(1,L_{\rm cell}|h_\ell|)$ by the length of the short arc modulo the cell spacing. Common translation couples the pairs, so only this selected pair is needed. The union bound over axes gives

$$
\Pr(\text{all cells distinct}\mid U,X_1,\ldots,X_d)
\le L_{\rm cell}\sum_{\ell\ \mathrm{axes}}|h_\ell|
\le2L_{\rm cell}|h|\le \tfrac12 L_{\rm cell}\sqrt\delta .
$$

Here $|h|$ is the Euclidean norm, and $2|\sin(\pi h_\ell)|\ge4|h_\ell|$. A coincidence gives zero. On $\sqrt\delta\le e^{-d}/L_{\rm cell}$ the split bound is at most $e^{-d}/2$, including equality at the threshold. Averaging in either order gives

$$
e^{-d}
\le e^{-d}/2+\Pr(\sqrt\delta>e^{-d}/L_{\rm cell}\mid U).
$$

This proves (5). The far event is off $\Delta$ and contributes at least $(e^{-d}/L_{\rm cell})^m$ per tuple. Multiplying by its probability and then restoring the ordered gauge measure gives

$$
Z_N(\mathbf1_{\Delta^c}\delta^{m/2})
\ge \frac{e^{-d(m+1)}}2\frac{d!}{Z_0}
\int_{\rm sector} L_{\rm cell}^{-m}p_{\rm red}\,d\mu_\beta .
$$

The field-dependent power remains inside the integral. The formula includes zero sector mass. On $N^2\tau(E^*LE)\le K$ for fixed $K\ge0$, the lower radius is at least $e^{-d}/\lceil\sqrt{32(d+K)}\rceil$. A fixed product of smooth nonnegative cutoffs in the individual $q_{ij}$, equal to one above the square of this radius and zero near zero, tests this whole event. Its uniform bound controls the restricted vacuum mass by (5) and positivity.

### 4. Relative weights and both limits, lines 193–255

For the stated disjoint profiles $f,g$, point pressure (1) applies in the compact positive $\beta/\log N$ regime. Choose one grid point from each positive open set for large $N$. Positivity gives the eventual order-two factor $A_N=Z_N(f\otimes g)/[(\int f)(\int g)]>0$. With $\mu_N=Z_N/A_N^k$ at order $d=2k$, every sector integral has prefactor $d!/(Z_0 A_N^k)$. The definition of $A_N$ itself contains the ordered pair factor $2!$ and the vacuum denominator.

At $m=2rM>0$, $W_d^r\ge\delta^{m/2}$. The zero-frequency bound implies (2) by (1). All the fixed-frequency limits in collision (6) identify the weak limit of $W_d^r\,d\mu_N$ as $W_d^r\,dX$ for product unit Haar volume $dX$. Indeed the zero mode bounds the masses of these positive measures and trigonometric polynomials are uniformly dense on the compact torus.

For $L_{\rm cell}>R\ge1$, on the far event of (5) we have $L_{\rm cell}^{-m}\le e^{dm}\delta^{m/2}$ and $L_{\rm cell}^{-m}\le R^{-m}$. Thus

$$
\begin{aligned}
L_{\rm cell}^{-m}
&\le e^{dm}\min(\delta^{m/2},R^{-m})\\
&=e^{dm}\delta^{m/2}\min(1,(R\sqrt\delta)^{-m})\\
&\le e^{dm}W_d^r\min(1,(R\sqrt\delta)^{-m}).
\end{aligned}
$$

Conditional expectation costs at most $2e^d$ by (5). Nonnegativity allows removal of the sector restriction $L_{\rm cell}>R$ on the right, yielding

$$
\frac{d!}{Z_0 A_N^k}\int_{\substack{\rm sector\\ L_{\rm cell}>R}}
L_{\rm cell}^{-m}p_{\rm red}\,d\mu_\beta
\le 2e^{d(m+1)}\mu_N\!\left(W_d^r\min(1,(R\sqrt\delta)^{-m})\right).
$$

At fixed $R$ the multiplier of $W_d^r$ extends continuously by one on $\Delta$. First take the weak limit in $N$. The multiplier then decreases to $\mathbf1_\Delta$ as $R$ tends to infinity, bounded by one. The limiting weighted measure assigns zero mass to $\Delta$. This proves the first line of (7).

For $L_{\rm cell}>R$, $N^{-m}\le L_{\rm cell}^{-m}$. For $L_{\rm cell}\le R$, (6) gives

$$
\frac{d!}{Z_0 A_N^k N^m}\int_{\substack{\rm sector\\ L_{\rm cell}\le R}}
p_{\rm red}\,d\mu_\beta
\le 2e^{d(m+1)}(R/N)^m\mu_N(W_d^r).
$$

The latter tends to zero at fixed $R$. Apply the first line to the other part and then send $R$ to infinity. This proves the second line of (7). The same proof in vacuum units only needs finite weighted weak convergence with zero diagonal mass. Uniform boundedness of the weighted masses alone does not justify discarding the limiting diagonal term.

## Submitted checker rerun

I reran the committed checker from the repository root. The rational constants $3^{-d}$ and $4^{-d}$ in its tail checks test the two algebraic branches. The proof above uses the claimed $e^{-d}$.

```sh
git show 0635345fb8ec9d40df364cd8c1fd797b563082e7:n1/research/overlap_adjoint_20261205/check_overlap_kernel_growth_dec15.py | python3 -I -B -
```

```text
{'round': 144, 'cube': 144, 'trace': 67, 'heat': 144, 'half open': 576, 'saturated': 77, 'arc': 3010, 'axes': 3321, 'norm': 3321, 'probability': 24, 'power': 1800, 'tail': 1800}
14428 exact checks passed
```

## Independent exact diagnostic

The first test inverts the periodic free and signed scalar operators on a $3^4$ torus. The signed operator has a thermal seam and an extra sign on selected first-axis edges. The integer matrix in the code is $18B$. I compared all resolvent rows and 81 wrapped boxes. This small signed example checks the operator estimate without a claim of gauge realization. The threshold tests probe both sides of perfect squares and the transition to singleton cells.

The four-point test integrates the common origin exactly. In cell coordinates the phase in each axis runs through an interval of length $N$. Its only jumps are the residues of the negative cell count times each grid coordinate modulo $N$. Cartesian products of the intervals give all joint weights, including ties and coincidences. On the near and tied tuples a shortest pair moves one step in all four axes, giving chord $4\sin(\pi/N)<88/(7N)$. The code uses $3^{-4}<e^{-4}$ for a sufficient near bound.

The final tests use synthetic reduced masses with uniformly ordered tuples. The near and far chord lower bounds are $4/N$ and $2$. For the pair test just one of the two far orderings contributes, with profile integrals $1/5$ and $1/7$. For a lower bound $h$ on the shortest chord, $\min(h^m,R^{-m})$ bounds the weighted tail test from below. Replacing $e$ by $2$ in this finite example raises the required lower bound in (6) and lowers the upper factor in the tail check. The limiting arguments are analytic.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod
from sympy import eye, zeros

checks = Counter()
def check(label, ok):
    assert ok, label
    checks[label] += 1

# Signed scalar paths on a 3^4 torus, with a flat time seam and extra signs.
V = list(product(range(3),repeat=4))
idx = {x:i for i,x in enumerate(V)}
def inverse(twisted):
    H = zeros(81)
    for i,x in enumerate(V):
        for j in range(4):
            y = list(x)
            y[j] = (x[j]+1)%3
            k = idx[tuple(y)]
            a = (j==3 and x[j]==2) + (j==0 and x[1]==1)
            H[i,k] = H[k,i] = (-1)**a if twisted else 1
    B = 74*eye(81)-9*H
    C = B.inv(method="DM")
    check("inverse", B*C==eye(81))
    return 18*C
free, twisted = inverse(False),inverse(True)
for i in range(81):
    check("path domination", sum(free.row(i))==9 and all(
        abs(twisted[i,j])<=free[i,j] for j in range(81)))
for side in product((1,2,3),repeat=4):
    A = [i for i,x in enumerate(V) if all((t+1)%3<b for t,b in zip(x,side))]
    row = max(sum(abs(twisted[i,j]) for j in A) for i in A)
    check("compressed", row**2 <= 64*len(A))

# Square thresholds on each side of saturation, including exact equality.
for N,d in product((32,96,288),(2,4,8)):
    for u,eps in product((9,12,16,N-2,N-1,N,N+1),(-1,0,1)):
        b = u*u+F(eps,37)
        if b<32*d:
            continue
        trace = (b/32-d)/N**2
        L = min(N,u+int(eps>0))
        check("saturation", (L==N)==(b>(N-1)**2))
        side = max(sum(1 for x in range(N) if (L*x+s)//N==1)
                   for s in range(N))
        check("translated maximum", (side-1)*L<N<=side*L)
        if L==N:
            check("singleton", side==1)
        else:
            check("variation", 8*side**2*(trace+F(d,N**2))<=1)

# Integrate a common phase by cutting each coordinate at its jump points.
def slices(x,L,N):
    p = sorted({0,N}|{(-L*t)%N for t in x})
    for a,b in zip(p,p[1:]):
        yield b-a,tuple(((L*t+a)//N)%L for t in x)

def phase_average(X,L,N):
    pairs = list(combinations(range(len(X)),2))
    same = Counter()
    mass = distinct = 0
    for cell in product(*(slices(x,L,N) for x in zip(*X))):
        w = prod(v[0] for v in cell)
        codes = list(zip(*(v[1] for v in cell)))
        mass += w
        distinct += w*(len(set(codes))==len(X))
        for i,j in pairs:
            same[i,j] += w*(codes[i]==codes[j])
    check("phase mass", mass==N**4)
    for i,j in pairs:
        h = [min(abs(a-b),N-abs(a-b)) for a,b in zip(X[i],X[j])]
        check("joint split", same[i,j]==prod(max(0,N-L*v) for v in h))
        check("one pair", distinct<=mass-same[i,j]<=L*sum(h)*N**3)
    return F(distinct,mass)

N = 32*3**6
zero = (0,0,0,0)
far = [zero,(N//2,0,0,0),(0,N//2,0,0),(0,0,N//2,0)]
near = [zero,(N-1,)*4]+far[2:]
tie = [zero,(N-1,)*4,far[2],tuple(a+1 for a in far[2])]
hit = [zero,zero]+far[2:]
for L in (12,13,17,N-1,N):
    split = [phase_average(X,L,N) for X in (far,near,tie,hit)]
    check("far and hit", split[0]==1 and split[3]==0)
    if L<=17:
        check("near", F(88,7*N)*L < F(1,3**4) and
              max(split[1:3]) < F(1,2*3**4))
    else:
        check("fine", min(split[1:3])>F(1,2))

# Synthetic reduced weights and uniformly ordered tuples.
# For the tail use 4/N, a rational lower bound on the near chord.
vac = F(17,11)
def fields(d):
    return [(L,F(i+1,7),F(i+2,11)) for i,L in
            enumerate((8 if d==2 else 12,17,N//2,N))]
def mass(d):
    return factorial(d)*sum(red*w for L,red,w in fields(d))/vac

# Pair test marks one of the two far orderings. Integrals are 1/5 and 1/7.
A = mass(2)*F(1,4)*F(1,2)*35
for d in (2,4):
    M = d*(d-1)//2
    q = [(F(1,16),F(0)),(F(11,16),F(4,N)),(F(1,4),F(2))]
    check("ordered", sum(p for p,h in q)==1 and
          sum(p for p,h in q if h)>F(7,8)**d)
    weights = [(L,factorial(d)*red*w/vac/A**(d//2))
               for L,red,w in fields(d)]
    total = sum(w for L,w in weights)
    check("relative mass", total==mass(d)/A**(d//2))
    if d==2:
        check("pair", total*F(35,8)==1)
    for m in (0,1,2,3,2*M,4*M):
        moment = sum(p*h**m for p,h in q if h)*total
        check("mesh", moment>=F(7,8)**d*F(4,N)**m*total)
        check("weighted radius", moment>=sum(
            w*F(1,L**m) for L,w in weights)*F(1,2**(d*(m+1)+1)))
    for r in (1,2):
        m = 2*r*M
        for R in (1,8,12,16,17,N//8,N//4,N//2,N-1,N):
            tail = sum(w*F(1,L**m) for L,w in weights if L>R)
            low = sum(w for L,w in weights if L<=R)
            bounded = sum(p*min(h**m,F(1,R**m)) for p,h in q)
            check("weighted tail", tail<=2**(1+d*(m+1))*total*bounded)
            check("cut", total/N**m<=tail+low/N**m)
            for L,w in weights:
                if L>R:
                    for p,h in q:
                        if h*L>=F(1,2**d):
                            check("both branches", F(1,L**m)<=
                                  2**(d*m)*min(h**m,F(1,R**m)))
print(dict(checks))
print(sum(checks.values()),"exact checks passed")
```

```text
{'inverse': 2, 'path domination': 81, 'compressed': 81, 'saturation': 159, 'translated maximum': 159, 'variation': 96, 'singleton': 63, 'phase mass': 20, 'joint split': 120, 'one pair': 120, 'far and hit': 5, 'near': 3, 'fine': 2, 'ordered': 2, 'relative mass': 2, 'pair': 1, 'mesh': 12, 'weighted radius': 12, 'weighted tail': 40, 'cut': 40, 'both branches': 150}
1170 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
