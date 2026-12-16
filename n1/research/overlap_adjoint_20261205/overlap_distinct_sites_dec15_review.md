# Technical review of distinct sites in the original ordered overlap coefficient

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted at the stated scope.** I found no blocking defect in (1)–(3) or the integrated inequality. The bounds use the pinned position law, one-site estimate and vacuum normalization. At fixed insertion order they control exact coincidences. They leave concentration at vanishing positive physical separation open.

I authored neither addition. I previously reviewed the collision paper and simultaneous point evaluation. This is internal AI review without Lean elaboration. The submitted checker passed 24,025 exact checks. My independent diagnostic passed 1,973.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/overlap_adjoint_20261205/overlap_distinct_sites_dec15.md` |
| Reviewed commit | `93da907258df042776b5be09364ccbf1cde8d337` |
| Reviewed tree | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` |
| Sole parent | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` |
| Parent tree | `1068fd8806f505faaac3ed2177c9cadceb1c3493` |
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` |
| Input-main tree | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` |
| Reviewed diff | Two additions against the sole parent, proof and checker |

## Pinned inputs

All files are in the subject directory. The parent adds the occupation proof and its checker to input main. I matched all three named inputs byte for byte at the reviewed commit.

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `overlap_distinct_sites_dec15.md` | `93da907258df042776b5be09364ccbf1cde8d337` | `b32234ecea10049d93de219db08070f7c940e07b` | `b666763567ae1520d2789d0489d743fa324bfc8a98bb1e1e1b11a2e8af84c9b1` |
| `check_overlap_distinct_sites_dec15.py` | `93da907258df042776b5be09364ccbf1cde8d337` | `5b3fb963cc9e6c3df11b396e0afd509c20c47e6c` | `8fd586fc21c887a1c0b6e8272cf4395ba7fc32d4b3002af6aa518ae71efe8d0f` |
| `overlap_site_occupation_dec15.md` | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` |
| `overlap_chiral_positions_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `overlap_chiral_collision_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `2707f9c1a667840613584bb2a4e78e625a6f18bc` | `2f627667ded73231db7df50fba14f92afbdb25ae4c233fac7d85d78e8669ccb8` |

I ran the following from the repository root.

```sh
git log -1 --format='%H %T %P' 93da907258df042776b5be09364ccbf1cde8d337
git log -1 --format='%H %T %P' 4c34c70862bfc82025c6ef68ffc940619ce7daf4
git log -1 --format='%H %T' 8609bef29759ff6a5b72832e53b27aed12bca160
git diff --name-status 4c34c70862bfc82025c6ef68ffc940619ce7daf4 93da907258df042776b5be09364ccbf1cde8d337
git diff --name-status 8609bef29759ff6a5b72832e53b27aed12bca160 93da907258df042776b5be09364ccbf1cde8d337
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "93da907258df042776b5be09364ccbf1cde8d337"
parent = "4c34c70862bfc82025c6ef68ffc940619ce7daf4"
base = "8609bef29759ff6a5b72832e53b27aed12bca160"
folder = "n1/research/overlap_adjoint_20261205/"
for pin,name in ((subject,"overlap_distinct_sites_dec15.md"),
                 (subject,"check_overlap_distinct_sites_dec15.py"),
                 (parent,"overlap_site_occupation_dec15.md"),
                 (base,"overlap_chiral_positions_dec15.md"),
                 (base,"overlap_chiral_collision_dec15.md")):
    blob = git("rev-parse",pin+":"+folder+name).decode().strip()
    assert blob == git("rev-parse",subject+":"+folder+name).decode().strip()
    print(pin,name,blob,sha256(git("cat-file","blob",blob)).hexdigest())
PY
```

## Technical recheck

### 1. Count polynomial and initial capacity, lines 10–84

Keep the thermal half overlap, smooth gauge support, positive Majorana exponent and original centered factors on the lattice of side $N=32\cdot3^j$ and volume $V=N^4$. At order $d=2k\ge2$ the positions paper, lines 55–78 and 134–155, restricts contributions to gauge fields $U$ with exactly $4k$ complex zero modes, all of the chosen chirality. In a paired orthonormal kernel frame $E$, a set $I$ of $d$ quaternionic lines has probability $|\det_{\mathbb C}E_I|$ from its paired rows. Uniformly ordering those lines gives the positions $X_1,\ldots,X_d$. The count $n_A$ in a cell $A$ is unaffected by that ordering.

Use $H_{\mathbf1_A}=E^*\mathbf1_A E$ for the compressed cell projection, $\tau=\operatorname{Tr}_{\mathbb C}/2$ and $z_A$ for its scalar argument. For the count generating polynomial $G$ in §2, polynomial continuation from positive arguments gives

$$
G(z)^2=\det_{\mathbb C}\left(\sum_{A\ \mathrm{cells}}z_AH_{\mathbf1_A}\right),
\qquad
\sum_{A\ \mathrm{cells}}(\operatorname{Im}z_A)H_{\mathbf1_A}
\ge \left(\min_{A\ \mathrm{cells}}\operatorname{Im}z_A\right)1 .
$$

The rightmost bound is positive definite in the open upper half-planes. A null vector of the matrix inside the determinant would contradict that bound. Thus $G$ is real stable. Its nonnegative coefficients sum to one. At all arguments one, differentiation gives the original means

$$
s_A=\mathbb E[n_A\mid U]=\partial_{z_A}G(1)=\tau H_{\mathbf1_A},
\qquad
\sum_{A\ \mathrm{cells}}s_A=\tau 1=d .
$$

For positive arguments the weighted arithmetic-geometric mean gives

$$
G(z)\ge\exp\left(\sum_{A\ \mathrm{cells}}s_A\log z_A\right)
=\prod_{A\ \mathrm{cells}}z_A^{s_A}.
$$

Consequently the infimum of this quotient, $\operatorname{cap}_s(G)$, is one. At a single site the degree is at most three by the three available lines. Occupation (2), lines 116–126, bounds each compressed eigenvalue by $203629/2000000$. Its quaternionic rank is at most three, giving $s_A\le610887/2000000<1/3$ and $d<V/3$.

### 2. Stability after each deletion, lines 86–124

For the current real stable polynomial $P$ with nonnegative coefficients and positive capacity at the original means, write $p(T)$ in $T=z_A$ with constant and linear coefficients $a_0,a_1$. At positive other arguments a lowest power greater than $s_A$ forces zero capacity by $T\downarrow0$. Thus $a_0>0$ if $s_A<1$. Nonnegativity makes vanishing of $a_0$ at even one positive tuple equivalent to its identical vanishing.

The real specialization argument survives degree loss. On a complex line through a proposed interior zero of the specialization, every approximating polynomial $q$ has a common zero-free disk of radius $r>0$ about the parameter origin. The disk depends on the line. For parameter $w$ and common degree bound $D$, factoring over roots $\rho_j$ with multiplicities yields

$$
|q(w)|=|q(0)|\prod_{j\ \mathrm{roots}}|1-w/\rho_j|
\le |q(0)|(1+|w|/r)^D .
$$

Coefficient convergence sends the right side to zero for each $w$. Varying the line gives identical vanishing.

If $a_0$ is a nonzero polynomial, specialize $T=0$ first. Then $a_0$ never vanishes at upper half-plane values of the remaining arguments. For those values the roots $\rho_j$ of $p$ have nonpositive imaginary part and are nonzero. Hence

$$
\operatorname{Im}\frac{a_1}{a_0}
=\sum_{j\ \mathrm{roots}}\frac{\operatorname{Im}\rho_j}{|\rho_j|^2}\le0,
\qquad
\operatorname{Im}(-1/T)=\frac{\operatorname{Im}T}{|T|^2}>0 .
$$

This excludes zeros of the truncation $a_0+a_1T$, including a constant slice. If $a_0$ vanishes identically, positive capacity forces $s_A=1$ and $a_1>0$ at positive other arguments. Dividing $P$ by $T$ preserves stability. Its specialization at zero is $a_1$, so $a_1T$ is stable too.

### 3. Capacity endpoints and direction of comparison, lines 126–187

Hold the other arguments positive and use $s=s_A$ for this calculation. The specialized polynomial is nonzero, real and stable. Conjugation excludes lower half-plane roots and positivity excludes positive roots. For $s=0$ both infima are $a_0$ at the limit $T\downarrow0$. For $a_0=0$ one has $s=1$ and both infima are $a_1$ in that same limit. Otherwise $0<s\le1$ and $a_0>0$. Constancy would force zero capacity at infinity. The strictly negative roots then give $a_1>0$.

For an integer degree bound $h\ge2$, the factorization with nonnegative factors $b_j$ padded by zeros gives

$$
p(T)=a_0\prod_{j=1}^h(1+b_jT)
\le a_0\left(1+\frac{a_1T}{h a_0}\right)^h,
\qquad
\sum_{\substack{1\le j\le h\\\mathrm{factors}}} b_j=a_1/a_0 .
$$

After dividing by $T^s$, the logarithmic derivatives with respect to $\log T$ of the upper bound and the truncation are respectively

$$
\frac{a_1T}{a_0+a_1T/h}-s,\qquad
\frac{a_1T}{a_0+a_1T}-s .
$$

Both increase. At $s=1$ the second tends to zero from below, with infimum $a_1$ for the quotient at infinity. Substituting the zeros in the other cases gives

$$
\begin{aligned}
\inf_{T>0}\frac{p(T)}{T^s}
&\le a_0^{1-s}(a_1/s)^s(1-s/h)^{s-h},\\
\inf_{T>0}\frac{a_0+a_1T}{T^s}
&= a_0^{1-s}(a_1/s)^s(1-s)^{s-1}.
\end{aligned}
$$

The second line uses its continuous value at $s=1$. Dividing by the upper bound in the first line gives exactly the lower multiplier in (3). Its logarithm

$$
(h-s)\log(1-s/h)-(1-s)\log(1-s)
$$

has value and derivative zero at zero, derivative $\log(1-s)-\log(1-s/h)$ and second derivative $1/(h-s)-1/(1-s)<0$ on $0<s<1$. Thus the multiplier is at most one, including both unchanged cases. The first term is at least $-s$ by $(1-u)\log(1-u)\ge-u$ with $u=s/h$. The subtracted term is nonpositive.

The multiplier is independent of all remaining arguments. Divide by their original powers and take the remaining infimum. Positivity of capacity persists, with no simultaneous minimizer needed. Repeat for every cell, keeping the original $s_A$ fixed. Evaluating the surviving polynomial at one sums exactly the coefficients with every count at most one. This value dominates its capacity, giving (2) by $\prod_{A\ \mathrm{cells}}\exp(-s_A)=\exp(-d)$. A partition may depend on $U$ and must be fixed before sampling.

For sites the degree bound $h=3$ survives every deletion. The chord from zero to $1/3$ bounds the concave logarithm from below. Its contribution at $s_A$ is at least $3s_A$ times its value at $1/3$. Summing and exponentiating gives (1) with

$$
\frac{(8/9)^8}{(2/3)^2}
=\frac{4194304}{4782969}
=\frac78+\frac{73649}{38263752}.
$$

### 4. Ordered mass, lines 189–210

For insertion strengths $t_j$, homogeneity gives $[t_1\cdots t_d](\sum_{j\ \mathrm{insertion\ labels}}t_j)^d=d!$. Each admissible line set contributes all permutations even when site labels coincide. Write $p_{\rm red}$ for the product of square roots of positive singular values, $d\mu_\beta$ for the gauge weight, $Z_0>0$ for the massless vacuum integral and $\Delta$ for the union of pair diagonals. Collision (1), lines 22–43, gives for the ordered measure $Z_N$

$$
\begin{aligned}
Z_N(\mathbf1_{\Delta^c})
&=\frac{d!}{Z_0}\int_{\substack{4k\ \mathrm{complex\ zero\ modes}\\
                         \mathrm{all\ of\ chosen\ chirality}}}
p_{\rm red}\Pr((X_1,\ldots,X_d)\notin\Delta\mid U)\,d\mu_\beta\\
&\ge\left(\frac{4194304}{4782969}\right)^d Z_N(1).
\end{aligned}
$$

The pointwise inequality persists under the same bounded nonnegative measurable link weight on both sides. Zero sector mass gives zero on both sides. The lower fraction decreases to zero with growing $d$. At any fixed $d$, distinct sites can still approach each other at distance $1/N$.

## Submitted checker rerun

The checker clears rational powers by a common denominator and tests the linear and majorant minima. Its doubled real frame has twelve complete bases in quaternionic dimension four. With the integer row scaling used in the code, each squared minor has denominator $48^4$. Repeated row types give zero. The permutation factor is already accounted for in the probability law. Three full bases in each coarse cell give compression $1/4$ times identity and probability $4!/4^4$ for distinct cells.

```sh
git show 93da907258df042776b5be09364ccbf1cde8d337:n1/research/overlap_adjoint_20261205/check_overlap_distinct_sites_dec15.py | python3 -I -B -
```

```text
{'constant': 1, 'endpoints': 3780, 'majorant minimum': 3612, 'ratio': 3612, 'linear minimum': 3444, 'log chord': 329, 'padding': 864, 'orthogonal': 32, 'site spectrum': 1, 'law': 1, 'site degree': 8289, 'site mean': 24, 'unit mean': 4, 'truncation': 28, 'direct': 2, 'coarse': 1, 'distinct': 1}
24025 exact checks passed
```

## Independent exact diagnostic

For 499 products of Bernoulli generating factors with means summing to $s\le1$, the original capacity is one by the weighted arithmetic-geometric mean at $T=1$. I evaluated the truncated infimum to an integer power and checked equality for equal factors, including the endpoints.

The second test stacks 32 quaternionic bases of two paired rows each. The common scale of the integer matrices is $1/\sqrt{800}$. Groups of at most three lines per site give compression bounded by $3/32$ times identity. Two empty sites test zero means. The site compressions include a noncommuting pair. I enumerated all $\binom{64}{2}$ line pairs, caching the 64 ordered row-type minors. The determinant test uses seven upper half-plane tuples. Real-line restrictions through real points in positive directions test quadratic discriminants at every truncation stage. Coarsening into halves gives two unit means. After deleting the first square, the second variable has identically zero constant coefficient. The final weight tests use two copies of this finite law with synthetic positive masses and include the zero-weight case. These finite frame checks test the algebra without asserting realization by a gauge field.

```python
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from sympy import Matrix, eye, zeros, I

counts = Counter()
def check(name, ok):
    assert ok, name
    counts[name] += 1

# The original univariate capacity is one at T = 1.
for h in (2,3,4,6):
    for q in (4,7,10):
        for a in combinations_with_replacement(range(q+1),h):
            n = sum(a)
            if n>q:
                continue
            c = [F(1)]
            for m in a:
                r = F(m,q)
                c = [x*(1-r)+y*r for x,y in zip(c+[0],[0]+c)]
            s = F(n,q)
            check("mean", sum(c)==1 and sum(i*v for i,v in enumerate(c))==s)
            if n==0:
                low = c[0]**q
            elif n==q:
                low = c[1]**q
            else:
                t = s*c[0]/((1-s)*c[1])
                low = (c[0]+t*c[1])**q/t**n
            bound = (1-s/h)**(h*q-n)/(1-s)**(q-n)
            check("capacity", 0<bound<=low<=1)
            check("sharpness", (low==bound)==(len(set(a))==1))

# Each row block is a complex pair. The squared frame scale is 1/800.
J = Matrix([[0,1],[-1,0]])
rows = []
for u in (eye(2),Matrix.diag(I,-I),J,Matrix([[0,I],[I,0]])):
    R = (3*eye(2)).row_join(4*u)
    S = (-4*u.H).row_join(3*eye(2))
    check("basis", R.H*R+S.H*S==25*eye(4))
    rows.extend([R,S])
@lru_cache(None)
def minor(i,j):
    z = rows[i].col_join(rows[j]).det(method="berkowitz").expand()
    check("minor", z.is_Integer and z>=0)
    return int(z)

sites = [12*(i//32)+(i%32)//3 for i in range(64)]
H = [zeros(4) for _ in range(24)]
for i,x in enumerate(sites):
    r = rows[i%8]
    H[x] += r.H*r
check("isometry", sum(H,zeros(4))==800*eye(4))
check("noncommuting", any(H[0]*B != B*H[0] for B in H))
check("site bound", F(3,32)<F(203629,2000000))
law = Counter()
for i,j in combinations(range(64),2):
    law[sites[i],sites[j]] += minor(i%8,j%8)
den = 800**2
check("mass", sum(law.values())==den)
for i in range(24):
    check("trace", 2*sum(v*p.count(i) for p,v in law.items()) ==
          800*H[i].trace())
for k in range(7):
    z = [(i*k+5)%11-4+I*((i+k)%4+1) for i in range(24)]
    M = sum((u*B for u,B in zip(z,H)),zeros(4))
    G = sum(w*z[i]*z[j] for (i,j),w in law.items()).expand()
    check("square", G!=0 and (G**2-M.det(method="berkowitz")).expand()==0)

base = F(4194304,4782969)
for coarse in (False,True):
    P = Counter()
    for (i,j),v in law.items():
        P[(i//12,j//12) if coarse else (i,j)] += v
    size = 2 if coarse else 24
    if coarse:
        check("coarse", P=={(0,0):den//4,(0,1):den//2,(1,1):den//4})
    ordered = sum(2*v for (i,j),v in P.items() if i!=j)
    for step in range(size+1):
        if step:
            if coarse and step==2:
                check("forced", all(step-1 in p for p in P))
            P.pop((step-1,step-1),None)
        for k in range(13):
            x = [(i*i+k*i+3*k)%17-8 for i in range(size)]
            y = [(5*i+2*k)%7+1 for i in range(size)]
            A = sum(v*y[i]*y[j] for (i,j),v in P.items())
            B = sum(v*(x[i]*y[j]+x[j]*y[i]) for (i,j),v in P.items())
            C = sum(v*x[i]*x[j] for (i,j),v in P.items())
            check("real roots", A>0 and B*B>=4*A*C)
    p = F(sum(P.values()),den)
    check("ordering", 2*sum(P.values())==ordered)
    check("event", p==F(1,2) if coarse else base**2<=p<1)
    if not coarse:
        for weights in ((0,0),(1,0),(2,7)):
            full = sum(F(2*w*r,13) for w,r in zip(weights,(5,11)))
            kept = sum(F(ordered*w*r,den*13) for w,r in zip(weights,(5,11)))
            check("vacuum", kept==p*full and kept>=base**2*full)
    print("cells" if coarse else "sites",p)

print(dict(counts))
print(sum(counts.values()),"exact checks passed")
```

```text
sites 491/512
cells 1/2
{'mean': 499, 'capacity': 499, 'sharpness': 499, 'basis': 4, 'isometry': 1, 'noncommuting': 1, 'site bound': 1, 'minor': 64, 'mass': 1, 'trace': 24, 'square': 7, 'real roots': 364, 'ordering': 2, 'event': 2, 'vacuum': 3, 'coarse': 1, 'forced': 1}
1973 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
