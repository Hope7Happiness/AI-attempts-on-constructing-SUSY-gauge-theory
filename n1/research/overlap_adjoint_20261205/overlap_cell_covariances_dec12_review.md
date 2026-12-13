# Independent technical review of the overlap cell covariances

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15 and D01–D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(8) at fixed observation period $n$ and degree $h$, with the displayed mass dependence. One common fine gauge field determines all the mixing matrices. The replacement yields vanishing for odd occupancy of any site in the stated regimes. It does not identify the joint law of the even-site readings.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1) `ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1` has sole parent `1f16729e649c301c792d1d18f56cf4205ca50539`. Input main `a12e81edfbcd431d654f358c5e98c66e9dcae058`. Only the first two files were added. The aligned estimate matches the parent and the arbitrary-row estimate matches `58aa2ee6366091a50d1654a9fca5940d8cb8df5f`. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `overlap_cell_covariances_dec12.md` | `2c920e6a003d6610950c14e98af1182521cee77f` |
| `check_overlap_cell_covariances_dec12.py` | `4d6032aa660623a2115853e958e22ff4d8e10cb7` |
| `aligned_terminal_sources_dec12.md` | `53862f8fbdf030ed1c15edc498af6c62cd93eeda` |
| `overlap_arbitrary_rows_dec12.md` | `aef30e8778451c3777519b40004ed4cee4d90f24` |
| `overlap_source_signs_dec12.md` | `47a8dc5385bcc85e35d34b62880f32ca896d5eb1` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` |

The donor [Overlap.lean, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) at `986dd35e0c0c930b90b0cd5886fb066ff7126be0` has blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, checked against the source registry.

## Spin, mass and orientation

For $d=m+(1-m)z$ at a spectral value $z$ of the half-overlap, $|d|^2=m^2+(1-m^2)|z|^2$. Therefore

$$
 (1+m)m\operatorname{Re}d=m|d|^2+m^2,\qquad |d|\ge m .
$$

Dividing through by $|d|^2$ and using normality proves (3). For a fixed child and color, inject a spin column at that slot and lift by $Q_\ell^T$. This is an isometry. Compressing $P^\dagger P$ dominates the squared norm of the compression of $P$. Averaging over the $3M$ isometries and applying convexity to the squared norm gives (4). The real spin-trivial maps preserve both the chirality and quaternionic identities. The resulting charge equation $H_X^T C=C H_X$ implies $(H_X C^{-1})^T=-H_X C^{-1}$.

The positive exponent gives the raw mean covariance $-D_m^{-1}C^{-1}$ before applying the two mean rows. Including the dilation and the independent contact therefore gives the signs of (7) and $K$ exactly. For the top, $\operatorname{Re}H_X\ge m/(1+m)$ and the quaternionic symmetry pairs the nonreal eigenvalues. The real eigenvalues have even algebraic multiplicity since each real generalized eigenspace is invariant under an antiunitary with square $-1$. Each spin determinant in (5) is positive. At zero multiplier of $H_X$, one site's Pfaffian has sign $(-1)^3=-1$ in spin-color order, because $-C^{-1}=C$. The even number $n^4$ of sites makes the full sign positive. The interpolation stays nonsingular, proving (5) with the displayed power $3/2$.

## Uniform intermediate replacement

For fixed $n$ and $k\le\log\log\beta$, $\ell=N/(nk)$ tends to infinity and is divisible by three eventually. The common deletion costs at most

$$
 \sqrt{L/\ell}\le\beta^{-1/880}+\ell^{-1/2}
$$

per row by the uniform squared weight, uniformly smaller than the claimed rate. The retained tree paths avoid all longitudinal links beginning in those last positions. The translated tests retain their same-origin rows with the appropriate seam signs. Their number $p=(\ell/3)^3$ exceeds $\beta$ eventually. The sign test with $k_0=\lceil p\beta^{-1/880}\rceil$ has

$$
 \frac{k_0 L}{\beta}\ge
 \frac{V\beta^{-1-3/880}}{27 n^4 k^4},\qquad
 \frac{k_0 L}{p\beta}\ge\ell\beta^{-1-3/880}.
$$

The ratio of the first lower bound to $V\beta^{-1-4/880}$ diverges since $\beta^{1/880}/(\log\log\beta)^4\to\infty$. The second lower bound also diverges, and $L/\beta$ dominates the fixed-degree logarithmic cost. Thus the hypotheses used in the aligned argument hold uniformly. At most $4n^4 k^4$ centered terms are required. Every fixed reading of $2l$ prescribed rows of $Q_\ell$ includes precisely $m^l$ and no noise. The resulting estimate is (6).

For each term of the observed $h$-slot word expand the original contact separately and retain $2l$ mean slots. Each upper row has at most $3M$ entries of modulus at most $k^{-2}$. For a fixed selection of these entries the test in (6) includes their normalized product and the function of the assembled terminal $W$. Thus its total cost, apart from the mass and fixed-degree constants, is bounded by

$$
 k^4(3k^4)^{2l}k^{-4l}/\sqrt{\log\log\beta}
 \le 3^h k^{2h+4}/\sqrt{\log\log\beta}.
$$

Equation (6) applies to the whole ordered coefficient on the fine field. The independent Haar integral of its test can be represented by the same $W'$ in every term of the linear expansion. Recombination therefore gives a single Pfaffian at fixed $(U,W')$, with all mean contractions built from the same $H(U)$. The later average is over this whole Pfaffian. Replacing individual factors by independent draws can alter even a four-slot expectation, as checked below.

## Parent forest and the role of the deterministic roots

The hierarchical paths have a unique predecessor for every nonroot child. In local integer coordinates divide all coordinates by three while they are all divisible by three. Take the last direction whose remaining lowest ternary digit is nonzero. The final unit step into the original vertex is in this direction. Within an expanded coarse bond the two intermediate steps lie on the source root's straight internal axis. The last step enters the next root. Hence the predecessor rule is consistent at every scale and the predecessor decreases the sum of the original coordinates by one. It gives a connected internal tree with $M-1$ bonds. Each nonroot transport is the product of its predecessor transport and one new Haar bond, so the nonroot transports are independent Haar. Separate parent trees are disjoint.

Each observed straight product has a final child bond crossing between parents, outside every internal tree. Those final bonds are distinct and absent from every other straight product. Conditioning on the remaining bonds therefore leaves independent Haar observed products, including the products completing a winding. This also covers $k=1$, where there are no internal bonds.

For the adjoint rotations every nonroot has zero mean, and each conjugated color matrix has mean its trace divided by three times identity. The diagonal centered sum has second moment at most $12M$ before scaling. The root has a possible deterministic discrepancy of norm at most $2\sqrt{12}$. In the off-diagonal sum with two nonroots, an index appearing just once forces zero expectation. Identical and reversed pairs together cost at most twice the sum of squared block norms. A block row of $H$ contains twelve scalar rows of norm at most one, so that cost is at most $24M$. A single fixed root in either position costs at most twelve by the corresponding row or column bound, with the root-root term also bounded. Squaring the finite sum of these groups and dividing by $M^2$ yields (8).

## Variation and odd sites

For the fixed list of $h$ slots, Cauchy–Schwarz and (8) bound the expected maximum entry error by $C_h/\sqrt M=C_h k^{-2}$. Both the compressed and site-diagonal matrices have operator norm at most one. Telescoping a product of $h/2$ pairs in the sum of the mean and contact covariances costs at most $C_h(1+(bm)^{-1})^{h/2}$ times this error. This proves (2) after the independent terminal Haar integration.

For the largest power of three below or equal to $(\log\log\beta)^{1/(4h+12)}$, the second term in the parenthesis is at most $k^{-2}$ and the loss from rounding in $k^{-2}$ is at most nine. Any odd site occupancy forces a zero pairing sum in the direct sum covariance, regardless of the list order. Overall odd degree vanishes already before approximation. For $m=\mu/N$ the mass factor is $(1+n/\mu)^{h/2}$. In the stated smaller-mass regime, for $h>0$ take any $\epsilon$ with $h\epsilon/2<1/(2h+6)$ to absorb this factor. The case $h=0$ needs no mass bound. Even-site expectations still average a product in a single joint law.

## Exact replay

The submitted checker passed 113,865 tests. My independent checker passed **17,930** assertions. It checks the ternary parent rule and exit geometry, enumerates the binary tetrahedral group and its color moments, and evaluates the two-parent mean-square error including the root correction for a dense orthogonal mixing. It also tests the mass circle, charge and oriented top in a finite spin model, odd site occupancy, a common-draw four-slot counterexample to independent replicas, and the scale exponents.

~~~sh
git show ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1:n1/research/overlap_adjoint_20261205/check_overlap_cell_covariances_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from math import prod
from random import Random
import sympy as sp
count=Counter()
def check(name,ok):
    if not ok:raise AssertionError(name)
    count[name]+=1
rng=Random(298993)
# Parent map computed backwards from the least nonzero ternary level.
def incoming(y):
    if not any(y):return None
    x=y
    while all(q%3==0 for q in x):x=tuple(q//3 for q in x)
    return max(j for j,z in enumerate(x) if z%3)
def path(k,y):
    x=[0]*4
    while k>1:
        k//=3
        for d in range(4):
            for s in range(k*(y[d]//k%3)):
                x[d]+=1
                if incoming(tuple(x))!=d:raise ArithmeticError
    return tuple(x)
for k in (1,3,9):
    for y in product(range(k),repeat=4):
        check('path agrees with parent',path(k,y)==y)
for k in (27,81,243):
    for _ in range(200):
        y=tuple(rng.randrange(k) for j in range(4))
        check('deeper paths',path(k,y)==y)
for k in (1,3,9,27,81):
    for d in range(4):
        check('internal straight edge',all(incoming(tuple(x*int(j==d) for j in range(4)))==d
              for x in range(1,k)))
    edges=set()
    exits=set()
    for root in product((0,k),repeat=4):
        for d in range(4):
            for t in range(k):
                x=tuple((y+int(j==d)*t)%(2*k) for j,y in enumerate(root))
                z=tuple((y+int(j==d))%(2*k) for j,y in enumerate(x))
                local=tuple(y%k for y in z)
                check('line membership',incoming(local)==(d if t+1<k else None))
                edges.add((x,d))
                if t+1==k:exits.add((x,d))
    check('distinct exits',len(exits)==64 and len(edges)==64*k)
# Binary tetrahedral group in SU(2), quaternions given as twice the unit vector.
def times(q,r):
    a,b,c,d=q;w,x,y,z=r
    vals=(a*w-b*x-c*y-d*z,a*x+b*w+c*z-d*y,a*y-b*z+c*w+d*x,a*z+b*y-c*x+d*w)
    if any(v%2 for v in vals):raise ArithmeticError
    return tuple(v//2 for v in vals)
def inv(q):return (q[0],-q[1],-q[2],-q[3])
G=[tuple(2*s*int(j==d) for j in range(4)) for d in range(4) for s in (1,-1)]
G+=list(product((-1,1),repeat=4))
table=[[G.index(times(g,h)) for h in G] for g in G]
check('binary tetrahedral',len(G)==24 and all(sorted(v)==list(range(24)) for v in table))
# Two internal links and one independent exit. The root paths share a prefix.
data=Counter((x,table[x][y],table[table[x][y]][z]) for x,y,z in product(range(24),repeat=3))
check('full independence',len(data)==24**3 and min(data.values())==max(data.values())==1)
def adj(q):
    cols=[times(times(q,G[2*i]),inv(q))[1:] for i in range(1,4)]
    return tuple(tuple(x//2 for x in row) for row in zip(*cols))
R=Counter(map(adj,G))
rots=list(R)
check('center multiplicity',len(R)==12 and set(R.values())=={2})
for g in R:
    A=sp.Matrix(g)
    check('proper rotations',A.T*A==sp.eye(3) and A.det()==1)
for s,t in product(range(3),repeat=2):
    check('first moment',sum(g[s][t] for g in R)==0)
    for a,b in product(range(3),repeat=2):
        check('second moment',sum(g[s][a]*g[t][b] for g in R)==4*int(s==t and a==b))
# Two parents, each one root and two independent nonroot children.
# An exact dense orthogonal transport O=A/den mixes both parents.
M=3
v=[2,1,-1,1,-1,1,2,-1,1,-2,1,1,1,-1,2,-1,1,-1]
den=sum(x*x for x in v)
A=[[(-1)**j*(den*int((5*j+4)%18==k)-2*v[(5*j+4)%18]*v[k])
    for k in range(18)] for j in range(18)]
O=sp.Matrix(A)/den
check('orthogonal mixing',O.T*O==sp.eye(18))
def Qrows(g,h):
    return tuple(tuple((3*j+l,x) for j,block in enumerate((adj(G[0]),g,h))
            for l,x in enumerate(block[t]) if x) for t in range(3))
Qs=[Qrows(g,h) for g,h in product(R,repeat=2)]
traces=[]
for X,Z in product((0,1),repeat=2):
    tr=sum(A[9*X+j][9*Z+j] for j in range(9)) if X==Z else 0
    if X==Z:traces.append(F(tr,den*9))
    target=[int(j==k)*tr for j,k in product(range(3),repeat=2)]
    # Units below are 3*M*den. Retain the fixed-root discrepancy.
    roottr=sum(A[9*X+j][9*Z+j] for j in range(3)) if X==Z else 0
    bias=[3*A[9*X+j][9*Z+k]-int(j==k)*roottr for j,k in product(range(3),repeat=2)]
    total=[0]*9
    sq=0
    n=0
    for q in Qs:
        left=[[sum(x*A[9*X+j][9*Z+k] for j,x in row) for k in range(9)] for row in q]
        for t in ([q] if X==Z else Qs):
            values=[3*sum(x*row[k] for k,x in z) for row in left for z in t]
            delta=[a-b for a,b in zip(values,target)]
            sq+=sum(a*a for a in delta)
            total=[z+d for z,d in zip(total,delta)]
            n+=1
    check('root correction',total==[n*z for z in bias])
    check('nonzero root correction',sum(z*z for z in bias)>0)
    check('variance upper bound',0<M*sq<=12*n*(3*M*den)**2)
# Exact half-circle spin model with the same O in its off-diagonal block.
I=sp.I
E=sp.Matrix([[0,1],[-1,0]])
J=sp.diag(E,E)
chir=sp.diag(1,1,-1,-1)
C=-J*chir
U=sp.Matrix([[3,4*I],[4*I,3]])/5
kron=sp.kronecker_product
id4=sp.eye(4)
id72=sp.eye(72)
W=kron(U,O)
L=sp.Matrix([[sp.zeros(36),W],[-W.H,sp.zeros(36)]])
D=(id72+L)/2
check('unitary block',U.H*U==sp.eye(2) and U*E==E*U.conjugate())
check('anti-Hermitian generator',L.H==-L)
check('full skew',D.T*kron(C,sp.eye(18))==kron(C,sp.eye(18))*D)
def pf(A):
    @lru_cache(None)
    def rec(ids):
        if not ids:return sp.S.One
        if len(ids)%2:return 0
        return sp.expand(sum((-1)**(k+1)*A[ids[0],ids[k]]*rec(ids[1:k]+ids[k+1:])
             for k in range(1,len(ids)) if A[ids[0],ids[k]]!=0))
    return rec(tuple(range(A.rows)))
def loc(m,t,b):
    x=(1+m)/2
    y=(1-m)/2
    a,d=m*x/(x*x+y*y),m*y/(x*x+y*y)
    t=sp.Rational(t)
    G=sp.Matrix([[sp.zeros(2),U],[-U.H,sp.zeros(2)]])
    H=a*id4-d*t*G
    check('local reality',H*J==J*H.conjugate() and H.H==chir*H*chir)
    check('local charge',H.T*C==C*H)
    gap=((1+m)*(H+H.H)/2-m*id4-H.H*H).expand()
    check('matrix disk',gap==d**2*(1-t*t)*id4 and d**2*(1-t*t)>=0)
    B=(1-sp.Rational(1,b))*id4/2+H/(b*m)
    K=-kron(B*C.inv(),sp.eye(3))
    check('skew sign',K.T==-K)
    value=pf(K)
    det=B.det(method='domain-ge').expand()
    check('site orientation',det>0 and value<0 and value**2==det**3)
    return H,K
for b in (3,27,81):
    for m in (sp.Rational(1,32*b),sp.Rational(1,5),sp.S.One):
        x=(1+m)/2
        y=(1-m)/2
        a,d=m*x/(x*x+y*y),m*y/(x*x+y*y)
        check('mass circle',x*a+y*d==m and x*d-y*a==0 and (1+m)*a==m+a*a+d*d)
        P=a*id72-d*L
        blocks=[]
        for X,t in enumerate(traces):
            H,K=loc(m,t,b)
            calc=sp.Matrix(4,4,lambda j,k:sum(P[18*j+9*X+n,18*k+9*X+n] for n in range(9))/9)
            check('normalized spin trace',calc==H)
            blocks.append(K)
        total=sp.diag(*blocks)
        check('ordered top',pf(total)==pf(blocks[0])*pf(blocks[1])>0)
        for _ in range(22):
            size=rng.choice([1,3,5])
            ids=rng.sample(range(12),size)+rng.sample(range(12,24),size+2)
            rng.shuffle(ids)
            check('odd sites',pf(total.extract(ids,ids))==0)
# Two equiprobable common matrices. The product of the separate means
# vanishes, whereas the average of the entire ordered four-slot word does not.
cases=[]
for t in (1,-1):
    H,K=loc(sp.Rational(1,5),t,9)
    slots=[0,6,12,18]
    cases.append(sp.diag(K,K).extract(slots,slots))
check('one common draw',pf(cases[0])==pf(cases[1])!=0)
check('independent replicas fail',pf((cases[0]+cases[1])/2)==0)
# Arithmetic of the two errors and the use of one shared row coefficient.
for h in range(40):
    a=F(1,4*h+12)
    check('balance',2*a==F(1,2*h+6)==F(1,2)-(2*h+4)*a)
    for j in range(h//2+1):
        for k in (1,3,9,27,81):
            check('expansion count',(3*k**4)**(2*j)*F(k**4,k**(4*j))<=3**h*k**(2*h+4))
    for k in (1,3,9,27):
        for z in (k**(4*h+12),(3*k)**(4*h+12)-1):
            check('rounded scale',k**(4*h+8)*k**4<=z and z<(3*k)**(4*h+12))
check('growth margin',F(4,880)-F(1,880)-F(1,440)==F(1,880))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
