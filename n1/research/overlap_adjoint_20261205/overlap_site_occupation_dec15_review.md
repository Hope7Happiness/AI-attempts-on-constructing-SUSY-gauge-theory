# Independent review of single-site occupation by a chiral overlap kernel

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(2) and the two-label exact coincidence bound at `4c34c70862bfc82025c6ef68ffc940619ce7daf4`.** No blocking defect found. I read the uniform integrated marginal with the positive sector mass qualification of the cited positions §3. At zero sector mass the unnormalized marginal vanishes and there is no normalized probability.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the ordered positions and prescribed points arguments and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. I checked this passage using the original support, full-operator and position-law inputs. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The reviewed commit has input main as its sole parent. It adds exactly the manuscript and checker. The other project blobs agree with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers the raw Git payloads. I verified every manuscript pin and checked the donor [Gap lines 21–48 and 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216), [Overlap lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63) and [Cliff lines 34–74](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main and sole parent | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` | `eea52219328d66c4ceaef9567ccb55c0683ba51a0ee19b8c768a8e0ac261d760` | `0a080e2c0fa8f841f9045565a6a09fe39022439071602d0b2f039e41b331f768` |
| Reviewed | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` | `80adb9645e64f7ea4276ef0867303d2d9a7420d5659c96d9bd8cfb7dfd2cc659` | `569e2b4e1d317ab3a53134bd44d1d1a510742d26be9454c127393b70f61acb1c` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_site_occupation_dec15.md` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` |
| `check_overlap_site_occupation_dec15.py` | `efef38cefa67369d971e35374ad159876ff2a4e3` | `8289d388a08f9f4082fcb11e72169f236b9edab18af84785c388457c0d27df8d` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` | `2ee741968a6989b5b7875a93bce773272598f12fedb4bea1a5f57a7b39e8a213` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `chiral_bilinear_separation_law.md` | `8293366e08570ef85a84c8eb35f9a8f85281594c` | `5a289b097a903b395737fb589fbdb269b5972b16143f0a41578d582174fb2a19` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Half overlap and site energy

Take side $N=32\cdot3^j$, $j\ge0$, and volume $V=N^4$ with the counting norm on all $12V$ complex coordinates. The gauge field is periodic. The covariant forward shifts $T_i$ use real adjoint links, periodic spatial spin and antiperiodic time. The generic Wilson frame applies to these shifts. The full-operator audit §2 supplies the change from the donor lattice frame's four antiperiodic signs. The time seam preserves unitarity and contributes product one around each plaquette.

On the closed support the fundamental chord is at most $1/120$, hence the adjoint chord at most $1/60$ by expanding $UXU^\dagger-X$ on traceless color matrices. In the minus-one Wilson operator $H_0$ the Hermitian part equals $L-1$, with

$$
 L=\sum_{i\ {\rm axes}}\left(1-\frac{T_i+T_i^*}{2}\right)\ge0 .
$$

The mixed-pair error costs at most five adjoint chords for each of the six axis pairs. Thus $H_0^*H_0\ge(1-6\cdot5/60)1=1/2$ in form order. Conjugation by the spin chirality $\mathrm{chir}$ gives the same bound for $H_0H_0^*$. Put $S=(H_0^*H_0)^{1/2}$ and $X=(H_0H_0^*)^{1/2}$ as in low-mode forms (2)–(3). Both are at least $1/\sqrt2$. For $H=\mathrm{chir}\,H_0$, $H^2=S^2$. The unitary polar factor is $V_{\rm pol}=H_0 S^{-1}=\mathrm{chir}\,\mathrm{polarity}(H)$, with $X=V_{\rm pol} S V_{\rm pol}^*$. The original massless overlap satisfies

$$
 \begin{aligned}
 2D&=1+V_{\rm pol},\qquad D^*D=DD^*=(D+D^*)/2,\\
 4DSD^*&=(1+V_{\rm pol})S(1+V_{\rm pol}^*)=S+X+H_0+H_0^*,\\
 L&=2DSD^*+1-(S+X)/2 .
 \end{aligned}
$$

For every unit $z\in\ker D$, normality gives $D^*z=0$. Therefore

$$
 0\le\langle z,Lz\rangle\le 1-1/\sqrt2<293/1000,
 \qquad 707^2=499849<500000.
$$

This step requires no chirality choice or assumption that a given field has a kernel.

## 2. Diagonal inverse, windings and the rational comparison

For $t=1/32$ and a unit spin-color vector $v$ at site $x$, apply Cauchy–Schwarz to the column supported at $x$ with value $v$, acted on by $(L+t1)^{-1/2}$, and to $(L+t1)^{1/2}z$. Then

$$
 |v^*z(x)|^2
 \le v^*[(L+t1)^{-1}](x,x)v\,(\langle z,Lz\rangle+t).
$$

The diagonal factor uses the operator norm on the spin-color block. There is no spin-color trace factor. The symmetric average $P$ of the eight shifts is Hermitian with norm at most one. For the scalar periodic average $P_0$ every closed path has weight $8^{-n}$ at length $n$. The covariant product on that path has norm one, including its time-winding sign. The triangle inequality yields $\|P^n(x,x)\|\le P_0^n(x,x)$. With $L=4(1-P)$ and $\rho=4/(4+t)=128/129$,

$$
 \|[(L+t1)^{-1}](x,x)\|
 \le \frac1{4+t}\sum_{\substack{n\ge0\\\mathrm{walk\ lengths}}}
                     \rho^n P_0^n(x,x).
$$

The even side gives a bipartite graph, so all odd returns vanish. For the periodic point column $\delta_x$, $P_0^{2n}(x,x)=\|P_0^n\delta_x\|^2$ is nonincreasing in $n$ by contraction even after winding becomes possible. For $0\le n\le15$ every return has zero lift displacement since $2n\le30<N$. Choosing $2i$ steps in the first coordinate plane and balancing its two independent sum-and-difference signs gives

$$
 8^{2n}P_0^{2n}(x,x)=
 \sum_{\substack{0\le i\le n\\\mathrm{return\ pairs\ in\ first\ plane}}}
 \binom{2n}{2i}\binom{2i}{i}^{\!2}
              \binom{2n-2i}{n-i}^{\!2}.
$$

Independent propagation on displacement orbits gives $8^{30}P_0^{30}(x,x)=1079054103459778710405120$. At $N=32$ the first winding length gives eight extra periodic returns and two of these reverse sign in the thermal scalar walk. The proof uses the exact moments only through length thirty. Including that moment once in the geometric tail gives

$$
 \begin{aligned}
 &\frac{1}{4+t}\left[
 \sum_{\substack{0\le n<15\\\mathrm{even\ returns}}}
       \rho^{2n}P_0^{2n}(x,x)
 +\frac{\rho^{30}}{1-\rho^2}P_0^{30}(x,x)\right]\\
 &\quad=\frac{144063751695653667107154757748912577473639968984865452652341024}
             {460036417305408154597863469789579440614257202466718126102020537}
 <\frac{157}{500}.
 \end{aligned}
$$

The positive exact difference is in the diagnostic output. Taking the supremum over $v$ gives

$$
 |z(x)|^2\le
 \left(\frac{293}{1000}+\frac1{32}\right)\frac{157}{500}
 =\frac{203629}{2000000}<\frac19,\qquad
 9\cdot203629=1832661<2000000 .
$$

## 3. Occupation, ordered marginals and exact collisions

Keep the **positive** Majorana exponent $\lambda^TCD\lambda/2$ with $C=\mathrm{spinJ}^{-1}\mathrm{chir}$ and $\operatorname{Pf}(C)=1$ in the original orientation. The real seams preserve the antiunitary action $v\mapsto\mathrm{spinJ}\,\overline v$ squaring to $-1$. At fixed chirality the centered factor on a quaternionic line with projector $P_i$ is $1+z_i(\lambda^T C P_i\lambda/2-1)$ for its strength $z_i$. The positions theorem uses all three lines at each fine site with equal site strength. Its pure sector at degree $d=2k\ge2$ has exactly $4k=2d$ complex zero modes all of the chosen chirality. The probability law below is conditional on such a field.

Let $E$ be its paired isometry and $\mathbf1_x$ the site projection. For any kernel coordinates $v$ the homogeneous form of (1) gives

$$
 v^*H_{\mathbf1_x}v
 =\|\mathbf1_x E v\|^2
 \le\frac{203629}{2000000}\|v\|^2,
 \qquad H_{\mathbf1_x}=E^*\mathbf1_x E .
$$

Thus the inequality controls every eigenvalue. The chosen chirality has two complex spin components times three colors at $x$. The compressed matrix has complex rank at most six and quaternionic rank at most three. With $\tau=\operatorname{Tr}_{\mathbb C}/2$ and $\lambda_j$ counted once per quaternionic line,

$$
 \tau H_{\mathbf1_x}
 =\sum_{\substack{1\le j\le d\\\mathrm{quaternionic\ lines}}}\lambda_j
 \le 3\,\frac{203629}{2000000}
 =\frac{610887}{2000000}<\frac13,
 \qquad
 \sum_{x\ {\rm sites}}\tau H_{\mathbf1_x}=\tau(E^*E)=d .
$$

For the number $n_{\{x\}}$ of sampled labels at $x$, the positions count polynomial is

$$
 \mathbb E[z^{n_{\{x\}}}\mid U]
   =\prod_{j=1}^d(1-\lambda_j+z\lambda_j).
$$

Differentiation at one gives $\mathbb E[n_{\{x\}}\mid U]=\tau H_{\mathbf1_x}$. Uniform ordering of the selected lines gives $\Pr(X_i=x\mid U)=\tau H_{\mathbf1_x}/d$ per label. The probability of at least one hit is $1-\prod_{j=1}^d(1-\lambda_j)$. These quantities differ when repeated positions occur.

The original ordered all-ones coefficient is $d!\,p_{\rm red}$ at the field, where $p_{\rm red}$ is the product of square roots of the nonzero singular values. The integrated law uses $p_{\rm red}\,d\mu_\beta$ on the pure sector with $d\mu_\beta$ the original gauge weight. The common factorial and massless vacuum divisor cancel when the law is normalized. Translating a field translates the site projections with unitary seam signs, preserving $p_{\rm red}$ and the sector. Each integrated label therefore has probability $1/V$ per site whenever the sector integral is positive. The corresponding expected count is $d/V$. This does not force conditional uniformity.

At $d=2$, the degree-two term gives $\Pr(X_1=X_2=x\mid U)=\lambda_1\lambda_2$. At each site both eigenvalues obey (1), so

$$
 2\lambda_1\lambda_2
 \le\frac{203629}{2000000}(\lambda_1+\lambda_2),\qquad
 \Pr(X_1=X_2\mid U)
 \le\frac{203629}{2000000}\sum_{x\ {\rm sites}}
                    \frac{\tau H_{\mathbf1_x}}2
 =\frac{203629}{2000000}.
$$

This is a conditional bound before integration. The same constant multiplies the unnormalized reduced mass after integration. It controls exact coincidence only. No estimate on mass in a fixed physical neighborhood follows as the mesh tends to zero.

## Submitted checker

I ran the following shell block from the repository root with Python 3.13.2. All 19,703 exact checks passed. I separately parsed all 8 displays and 49 inline expressions of the pinned manuscript with strict KaTeX.

```sh
rev=4c34c70862bfc82025c6ef68ffc940619ce7daf4
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_site_occupation_dec15.md check_overlap_site_occupation_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_site_occupation_dec15.py" | python3 -I -B -
```

```text
4c34c70862bfc82025c6ef68ffc940619ce7daf4 1068fd8806f505faaac3ed2177c9cadceb1c3493 8609bef29759ff6a5b72832e53b27aed12bca160
8609bef29759ff6a5b72832e53b27aed12bca160 dfd352b9afd8a14e29809b9d0b11f3e2f07fca93 e44ad93339fb660ee185daee73dc0e9892415fd5 aa164e599ba4a5db65a8eb04706d309f05c5d535
A n1/research/overlap_adjoint_20261205/check_overlap_site_occupation_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_site_occupation_dec15.md
43475010d3e27577eb832d650250ca49ed5f954b
69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27  -
efef38cefa67369d971e35374ad159876ff2a4e3
8289d388a08f9f4082fcb11e72169f236b9edab18af84785c388457c0d27df8d  -
{'returns': 16, 'positive': 16, 'decrease': 15, 'ratio': 1, 'resolvent': 1, 'gap': 1, 'site': 1, 'trace': 4913, 'pair': 4913, 'count': 4913, 'mean': 4913}
19703 exact checks passed
```

## Independent diagnostic

I ran the next block with `python3 -I -B -` using Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 524 exact checks passed.

The walk recurrence propagates counts on orbits under signed coordinate permutations through step forty on periods 32 and 96. A separate temporal sum includes the real winding sign. A rational noncommuting polar example checks the factor two in the overlap. For a small four-dimensional torus, two noncommuting adjoint rotations use fundamental unit quaternions with scalar part $(m^2-1)/(m^2+1)$ and vector parts $2m/(m^2+1)$ on orthogonal axes, where $m=128$ is an integer parameter of this test. The fundamental commutator chord is $8m^2/(m^2+1)^2$. Integer matrix propagation checks the return bound by all principal minors. The small torus tests only the path inequality.

The paired-frame example sums every two-line minor on 32 sites with three lines per site. It has nonconstant conditional marginals and exact collision probability $25/882$. The four-column example has ten disjoint copies of each basis line and tests a triple hit at one site. These are tests of the sampling identities without a claim that a given frame occurs as an overlap kernel.

```python
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
from math import comb
from sympy import Matrix, Rational, I, eye, diag, zeros

counts = Counter()
def test(k,x):
    if not x:
        raise AssertionError(k)
    counts[k] += 1

# Orbits of signed coordinate permutations. Each count is a whole orbit.
def walk(N,dim,steps):
    root = (0,)*dim
    cur = Counter({root:1})
    @lru_cache(None)
    def neighbors(shape):
        out = Counter()
        for i,a in enumerate(shape):
            for b in ((a+1)%N,(a-1)%N):
                out[tuple(sorted(shape[:i]+(min(b,N-b),)+shape[i+1:]))] += 1
        return tuple(out.items())
    ret = []
    for step in range(steps+1):
        test('walk mass',sum(cur.values())==(2*dim)**step)
        ret.append(cur[root])
        nxt = Counter()
        for x,amount in cur.items():
            for y,m in neighbors(x):
                nxt[y] += amount*m
        cur = nxt
    neighbors.cache_clear()
    return ret

p = walk(32,4,40)
large = walk(96,4,40)
space = walk(32,3,40)
for n,v in enumerate(p):
    if n<32:
        test('no winding',v==large[n])
    if n==32:
        test('first winding',v==large[n]+8)
    if n%2:
        test('odd',v==large[n]==0)
    elif n:
        test('monotone',v<=64*p[n-2])
    temporal = sum(comb(n,i)*space[n-i]*sum((-1 if (k//32)%2 else 1)*
                 comb(i,(i+k)//2) for k in range(-32,33,32)
                 if abs(k)<=i and (i+k)%2==0) for i in range(n+1))
    test('real seam',abs(temporal)<=v)
    if n==32:
        test('two reversed signs',temporal==v-4)

t = F(1,32)
rho = F(4)/(4+t)
G = (sum(F(p[n],8**n)*rho**n for n in range(0,30,2))+
     F(p[30],8**30)*rho**30/(1-rho**2))/(4+t)
c = (F(293,1000)+t)*F(157,500)
test('ratio',rho==F(128,129))
test('resolvent',G<F(157,500))
test('energy ceiling',F(707,1000)**2<F(1,2))
test('site bound',c==F(203629,2000000) and 3*c<F(1,3))
print('return count at 30',p[30])
print('resolvent bound',G)
print('slack',F(157,500)-G)

# Independent half-normalization identity with noncommuting polar data.
chir = diag(1,1,-1,-1)
sign = diag(-1,Matrix([[3,4],[4,-3]])/5,1)
v = Matrix([1,1,-2,0])
S = 4*eye(4)/5+v*v.T/100
Vpol = chir*sign
H0 = Vpol*S
D = (eye(4)+Vpol)/2
X = Vpol*S*Vpol.T
L = eye(4)+(H0+H0.T)/2
test('polar',Vpol.T*Vpol==eye(4) and Vpol*S!=S*Vpol)
test('two roots',H0.T*H0==S**2 and H0*H0.T==X**2)
test('chirality',chir*H0*chir==H0.T and D.T*D==(D+D.T)/2)
test('half',L==2*D*S*D.T+eye(4)-(S+X)/2)
test('factor four',L!=2*(2*D)*S*(2*D.T)+eye(4)-(S+X)/2)
for z in D.nullspace():
    test('zero column',D.T*z==zeros(4,1) and
         1000*(z.T*L*z)[0]<293*(z.T*z)[0])

# Integer-scaled adjoint rotations of unit quaternions on a small torus.
m = 128
den = (m*m+1)**2
a,b = den-8*m*m,4*m*(m*m-1)
test('admitted commutator',F(8*m*m,den)<F(1,120) and a*a+b*b==den**2)
U = Matrix([[den,0,0],[0,a,-b],[0,b,a]])
W = Matrix([[a,0,b],[0,den,0],[-b,0,a]])
test('noncommuting',U*W!=W*U)
R = [U,W,den*eye(3),den*eye(3)]
edges = [(i,d,(A if d==1 else A.T).tolist())
         for i,A in enumerate(R) for d in (1,-1)]
origin = (0,0,0,0)
cur = {origin:eye(3).tolist()}
small = walk(4,4,12)
for n in range(13):
    H = Matrix(cur.get(origin,zeros(3)))
    gap = (small[n]*den**n)**2*eye(3)-H.T*H
    for k in (1,2,3):
        for J in combinations(range(3),k):
            test('matrix return',gap.extract(J,J).det()>=0)
    nxt = {}
    for x,Y in cur.items():
        for i,d,A in edges:
            y = list(x)
            y[i] = (x[i]+d)%4
            sign = -1 if i==3 and x[i]+d!=y[i] else 1
            Z = nxt.setdefault(tuple(y),[[0]*3 for _ in range(3)])
            for r in range(3):
                for l in range(3):
                    if A[r][l]:
                        for s in range(3):
                            Z[r][s] += sign*A[r][l]*Y[l][s]
    cur = nxt

# Paired isometry, two quaternionic columns, 32 sites with three lines each.
J = Matrix([[0,1],[-1,0]])
K = diag(I,-I)
two = eye(2)
blocks = [two.row_join(zeros(2)),zeros(2).row_join(two)]
blocks += [two.row_join(A) for A in (two,-two,K,-K,J,-J)]
rows = blocks*12
T = Matrix.vstack(*rows)
test('paired',diag(*([J]*len(rows)))*T.conjugate()==T*diag(J,J))
test('frame',T.H*T==84*eye(4))
@lru_cache(None)
def mass(i,j):
    return abs(blocks[i].col_join(blocks[j]).det())/84**2

weights = {(i,j):mass(i%8,j%8) for i,j in combinations(range(len(rows)),2)}
test('line weights',sum(weights.values())==1)
marginals = []
collision = 0
for x in range(32):
    A = Matrix.vstack(*rows[3*x:3*x+3])
    H = A.H*A/84
    c0 = Rational(c.numerator,c.denominator)
    test('operator cap',(c0*eye(4)-H).is_positive_definite)
    prob = [0,0,0]
    for (i,j),z in weights.items():
        prob[int(i//3==x)+int(j//3==x)] += z
    mean = prob[1]+2*prob[2]
    test('half trace',mean==H.trace()/2 and mean<=3*c0)
    test('two hits',prob[2]**2==H.det() and prob[2]<=c0*mean/2)
    test('no hits',prob[0]**2==(eye(4)-H).det())
    marginal = sum(z for (i,j),z in weights.items() for u in (i,j) if u//3==x)/2
    test('label',marginal==mean/2)
    marginals.append(marginal)
    collision += prob[2]
test('nonuniform conditional',len(set(marginals))>1)
test('translated marginal',sum(marginals)/32==Rational(1,32))
test('collision',0<collision<=c0)
print('two-label collision',collision)

# Four paired columns, each with ten disjoint equal-amplitude copies.
# Choose four distinct columns, then an ordering of the labels.
hist = Counter()
for choices in product(range(10),repeat=4):
    sites = [(4*r+i)//3 for i,r in enumerate(choices)]
    hist[sites.count(0)] += 1
test('triple site',hist==Counter({0:7290,1:2430,2:270,3:10}))
test('rank three',F(sum(k*w for k,w in hist.items()),10000)==F(3,10)<=3*c)
test('first label',F(sum(k*w for k,w in hist.items()),40000)==F(3,40))
print(dict(counts))
print(sum(counts.values()),'independent exact checks passed')
```

```text
return count at 30 1079054103459778710405120
resolvent bound 144063751695653667107154757748912577473639968984865452652341024/460036417305408154597863469789579440614257202466718126102020537
slack 193841669122246718287185882507683439618396294842019471846712309/230018208652704077298931734894789720307128601233359063051010268500
two-label collision 25/882
{'walk mass': 136, 'no winding': 32, 'real seam': 41, 'odd': 20, 'monotone': 20, 'first winding': 1, 'two reversed signs': 1, 'ratio': 1, 'resolvent': 1, 'energy ceiling': 1, 'site bound': 1, 'polar': 1, 'two roots': 1, 'chirality': 1, 'half': 1, 'factor four': 1, 'zero column': 2, 'admitted commutator': 1, 'noncommuting': 1, 'matrix return': 91, 'paired': 1, 'frame': 1, 'line weights': 1, 'operator cap': 32, 'half trace': 32, 'two hits': 32, 'no hits': 32, 'label': 32, 'nonuniform conditional': 1, 'translated marginal': 1, 'collision': 1, 'triple site': 1, 'rank three': 1, 'first label': 1}
524 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
