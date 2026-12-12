# Independent technical review of Wilson open paths

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. Li Botao, human operator. Derivation by OpenAI Codex GPT-6 /root. Distinct internal AI reviewer OpenAI Codex GPT-6 /root/overlap_review. 12 December 2026.

**Verdict.** I accept (1)–(6) with the stated coupling and spin conditions, fixed $b_0>0$, $b_0\le |m|\le1/2592$ and $0<\delta<\min_m|\log(1+m)|$. The local estimate (1) is exponential in the number of rows with constants independent of that number. The general Euclidean row bound (2) and the power remainder (6) use fixed $h$. The constants need not stay bounded at a vanishing mass. No grade change or external verification.

## Revisions

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01) `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01`, parent `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4`, input main `8861e770d53d9e487c427b0f4b0f36a67a853e77`. I checked the three cited proof revisions including `ce08a3bb55da57838fadb77aa0df11cd6af9d122` and `ac0672d2f5356ee35085e386657633d7a243f080`. Only the first two files were added. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_open_paths_dec12.md` | `158fea1001cad51a35a30f47b3ea6d5f6c13babd` |
| `check_wilson_open_paths_dec12.py` | `46c060675f9eb04ebe87c39996a6ed4f6ce39d57` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `wilson_polynomial_inverse_dec12.md` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |

## Coincidence and the sign of an open path

The initial exterior word is zero if an external coordinate occurs twice. This observation does not allow deletion of a path through a restored pair containing that coordinate. For one pair with original upper entry $b$, added upper entry $i q$ and both external slots in order, suppress the common charge denominator. The negative-exponent vacuum is $-b$ and the auxiliary covariance has upper entry $-1/(b+i q)$. Hence the direct and one-internal-pair contributions are

$$
 \frac{b}{b+i q},\qquad
 -\frac{i q}{(b+i q)^2}\big[-(b+i q)\big]
 =\frac{i q}{b+i q}.
$$

Their sum is one. At $b=0$ the entire answer comes from the second term. This tests the distinction between coincidence of external coordinates and coincidence with a restored slot.

For the general sign, label matched **positions** separately even when their coordinate values agree. From the first unused external position, complete the path at external position $j$ in the remaining list numbered from one. Moving that endpoint beside the first costs $(-1)^{j-2}$. Moving whole internal pairs into traversal order is even. Entering an internal pair through its second slot instead of its first reverses the two slots and gives a minus. The remaining exterior positions retain their relative order. This proves the sign recursion used below. Cycles can be moved to the end by whole-pair exchanges. With the path pair set fixed, the sum over subsets and matchings of all other pairs gives the original partially shifted vacuum by (6) of the spin proof. No inverse of a partially shifted or unshifted matrix is used. This proves (3), including saturated kernels.

## Uniform summation of local sources

The unitary coordinate change costs at most $\sqrt{12}$ per unit site row. Each surviving expansion term has distinct external coordinates. Every path starts at the first unused external label. For a prescribed number $j$ of internal pairs, each of its first $j$ matching edges chooses a target coordinate via one charged inverse row. That coordinate determines a unique internal partner. Its last edge chooses from unused external coordinates, a subset of a single row sum. A coordinate available in both roles creates two possibilities at different path lengths, already counted in the series.

All paths together have distinct internal pair labels and at most six per site. Before enlarging the numerical sum, use (8)–(9) of the spin proof in the original signed measure to assign $C_2\beta^{-1/4}$ per internal pair. Thus the total weighted cost to finish one current path, summed over possible endpoints and all lengths, is at most

$$
 C_1\sum_{\substack{j\ge0\\\mathrm{internal\ pair\ counts}}}
               (C_1 C_2\beta^{-1/4})^j\le2 C_1 .
$$

This remains valid for every possible history of previous paths. Induction on the number of unused external coordinates gives $(2C_1)^h$ in total, without a separate matching factorial. The weights of each path dominate the exponential of the shortest cyclic distance between its endpoints because all intra-pair moves stay at one site. Taking the minimum over pairings therefore extracts $e^{-D}$. The coordinate conversion contributes $12^h$, allowing $C_0=\sqrt{24 C_1}$ after increasing $C_1$ if necessary. The normalization costs at most two by the spin proof. Two odd lists force at least one edge joining different lists.

For general rows the positive kernel of each edge has row sum bounded by

$$
 \frac{1+e^{-a}}{1-e^{-a}}
 \left(\frac{1+e^{-\zeta}}{1-e^{-\zeta}}\right)^3
$$

by the infinite lifted sum. Translation and Cauchy–Schwarz give this multiplier in the Euclidean norm. Summing all pairings costs $(2h)!/(2^h h!)$ only in the separate fixed-order estimate (2).

## Spin comparison and the higher-power remainder

The external representatives are in the same specified fundamental cube. A differing open sign requires a changed direction and a nonzero endpoint translate in it. Since the representative diameter is at most $s$, the absolute displacement in that direction is at least $N-s$. Summing over the four possible axes and $h$ choices of path and retaining the corresponding time weight gives the asserted exponential. The other paths need no distance gain.

For the complementary vacuum start (6) of the spin proof with the path pairs already excluded. The marked cycles are disjoint from them. The residual vacuum is shifted on the union, and expanding it by (8) there keeps each distinguished factor counted once. The single-cycle estimate and the auxiliary vacuum difference both cost at most $C V e^{-aN}$. The normalized denominator difference satisfies the same bound by the spin comparison since $Z_\eta,Z_{\eta'}\ge Z_4/2$. These three contributions give (5), with the fixed row signs transported if the seam is moved.

With a fixed power $p$, write the shift as a fixed scalar times $p$ normalized deficit factors. This raises the maximum added distinguished multiplicity to $6p$ per site. The optional pair insertion from the complement can still be an ordinary polynomial. Thus the ratio in (4) becomes $v=C_1 C_{2,p}\beta^{-p/4}$. For $0\le v\le1/2$,

$$
 (1-v)^{-h}-1\le h\,2^{h+1}v .
$$

This gives (6) after subtracting the no-internal-pair term. The latter uses the ordered auxiliary Wick Pfaffian on the external list multiplied by the original oriented vacuum. The subtraction only occurs after restoring the correct complement.

## Exact replay

The submitted checker passed 23,495 tests. My independent checker passed **83,851** assertions. It evaluates paths by recursion over the next internal pair, including the two opposite entry signs, and compares the resulting sum with direct Grassmann coefficients via complement elimination. It covers singular and saturated sectors, repeated exterior labels, and coincident internal labels. It also compares the exact count with a uniform stochastic row on all target coordinates, and tests both cyclic distances and changed signs. The finite identities do not prove uniform analytic constants.

~~~sh
git show bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01:n1/research/november_majorana_transfer_20261201/check_wilson_open_paths_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import factorial
import sympy as s
counts=Counter()
def ck(k,q):
    assert q,k
    counts[k]+=1
K=s.QQ_I
z,o,i=K.zero,K.one,K.from_sympy(s.I)
def mat(M):
    return [[K.from_sympy(s.expand(b)) for b in row] for row in M.tolist()]
def sub(m):
    j=m
    while j:
        yield j
        j=(j-1)&m
    yield 0
def spread(m):
    return sum(3<<(2*j) for j in range(m.bit_length()) if (m>>j)&1)
def pfaff(M):
    @lru_cache(None)
    def pf(mask):
        if not mask:return o
        r=mask&-mask
        j=r.bit_length()-1
        m=mask^r
        remain=m
        sign=1
        a=z
        while remain:
            b=remain&-remain
            u=M[j][b.bit_length()-1]
            if u:a+=sign*u*pf(m^b)
            sign=-sign
            remain^=b
        return a
    return pf
def subset_sum(m,f):
    return sum((f(j) for j in sub(m)),z)
from math import comb
from itertools import combinations
from random import Random
rng=Random(953219)
eps=s.Matrix([[0,1],[-1,0]])
def model(n,case):
    r=s.Matrix(2*n,2*n,lambda a,b:rng.randrange(-2,3))
    A=r-r.T
    if case==0:A=s.zeros(2*n)
    if case==1:A=s.diag(s.zeros(2),A[2:,2:])
    q=[17+3*k for k in range(n)]
    B=A+s.diag(*(s.I*x*eps for x in q))
    G=mat(B.inv(method='DM'))
    base=pfaff(mat(-A))
    U=(1<<(2*n))-1
    D=(1<<n)-1
    def coeff(E):
        a=U
        sign=1
        for u in E:
            if not (a>>u)&1:return z
            sign*=(-1)**((a&((1<<u)-1)).bit_count())
            a^=1<<u
        return sign*base(a)
    P={T:pfaff(mat(-A-s.diag(*[(s.I*x if (T>>r)&1 else 0)*eps for r,x in enumerate(q)])))(U)
       for T in sub(D)}
    @lru_cache(None)
    def path(a,b,T):
        if not T:return G[a][b]
        v=z
        for r,x in enumerate(q):
            if (T>>r)&1:
                m=T^(1<<r)
                v+=i*x*(G[a][2*r]*path(2*r+1,b,m)-G[a][2*r+1]*path(2*r,b,m))
        return v
    @lru_cache(None)
    def openpart(E,T):
        if not E:return z if T else o
        v=z
        for j in range(1,len(E)):
            tail=E[1:j]+E[j+1:]
            for m in sub(T):
                v+=(-1)**(j-1)*path(E[0],E[j],m)*openpart(tail,T^m)
        return v
    for h in range(n+1):
        ext=list(combinations(range(2*n),2*h))
        if n>4:ext=ext[:5]
        if h:ext+=ext[:1][0][::-1],(0,)*(2*h),tuple(rng.choices(range(2*n),k=2*h))
        for E in ext:
            y=coeff(E)
            val=sum((openpart(E,T)*P[T] for T in sub(D)),z)
            ck('open',val==y)
            if len(set(E))<len(E):ck('repeat',val==z)
            if case==0 and h==n and len(set(E))==2*n:
                ck('saturation',val in (o,-o) and P[0]==z and openpart(E,D)*P[D]==val)
    if n==1:
        b=K.from_sympy(A[0,1])
        v=i*q[0]
        ck('direct',G[0][1]*P[0]==b/(b+v))
        ck('same coordinate',path(0,1,D)*P[D]==v/(b+v))
    for T in sub(D):
        for r in range(2*n):
            ck('self',path(r,r,T)==z)
            j=(r+1)%(2*n)
            ck('reverse',path(r,j,T)==-path(j,r,T))
    path.cache_clear()
    openpart.cache_clear()
for n in range(1,6):
    for case in range(4):model(n,case)
# Uniform stochastic row with all target coordinates allowed.
for n in range(1,41):
    for h in range(1,n+1):
        pairs=factorial(2*h)//(2**h*factorial(h))
        a=F(0)
        for d in range(n+1):
            systems=pairs*comb(n,d)*factorial(d)*2**d*comb(d+h-1,h-1)
            v=F(systems,(2*n)**(h+d)*3**d)
            ck('one length',v<=F(comb(d+h-1,h-1),3**d))
            a+=v
        ck('all lengths',a<=F(3,2)**h)
for N in range(4,26):
    for x,y in product(range(N),repeat=2):
        v=abs(x-y)
        for j in (-3,-2,-1,0,1,2,3):
            b=abs(y-x+N*j)
            ck('metric',b>=min(v,N-v))
            if v*2<N and j%2:ck('changed spin',b>=N-v)
    for q in (F(1,3),F(2,3),F(15,16)):
        w=sum(q**min(t,N-t) for t in range(N))
        ck('cyclic row',w<=(1+q)/(1-q))
print(dict(counts),sum(counts.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
