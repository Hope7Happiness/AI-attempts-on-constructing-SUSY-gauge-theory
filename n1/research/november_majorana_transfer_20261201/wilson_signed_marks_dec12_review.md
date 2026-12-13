# Independent technical review of signed Wilson marks

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 at B08. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(5) for the specified disjoint marks and deterministic site rows in their union. The constants in (1) can be fixed independently of $M$, with the lower cutoff on $N$ subsequently chosen for each fixed $M$. All numerators retain their original spins and use $Z_4$ units.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/dba644d43ede4b45db8f708db4bcf5fcb4c98733) `dba644d43ede4b45db8f708db4bcf5fcb4c98733` adds only the first two files to sole parent `373f9b1478757de9972cb1de213c0ff92fb4d2d5`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The corrected straight-reflection proof and signed comparison match `8b404a343d266089f6e4c6ea94e46aa2565d848e` and `1c3c04887a561cae7a6aac684468a886ec187fbb`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `check_wilson_signed_marks_dec12.py` | `0921e252ee98d07ec3007e47b73c322dded5cd90` |
| `wilson_disjoint_marks_dec12.md` | `99336de8646bfbd5227c39e4966e132d30ebef48` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |

## Fixed clipping multiplier

At $u=1/\beta$ and $t=Mu$ the per-slot ratio in the fourth root of the regularized determinant relative to the thermal floor is bounded by

$$
 1\le\frac{\sigma^2+t^2}{\max(\sigma,u)^2}
 \le\begin{cases}
 1+M^2&\sigma\le u,\\
 1+M^2u^2/r^2&r<\sigma\le2r,\quad r\ge u .
 \end{cases}
$$

On the common counting set the lower slots cost at most $C_M V(u^4+\beta^{-4/3})$ in the logarithm. The dyadic bands up to one cost at most $C_M V(u^2+\beta^{-4/3})$ by the geometric sums of $u^2r^2$ and $u^2\beta^{-4/3}/r^2$. Higher slots cost $C_M Vu^2$. The exceptional fourth moment in the many-line proof has log cost at most $C_J V(1+\log\beta)^2/\beta+C_M V/\beta^2$, dominated after Cauchy–Schwarz by the counting tail at speed $V\beta^{-2/3}$. The seam rank is at most $96N^3$ and the log cost per affected slot is at most $C_{J,M}(1+\log\beta)$. This and the signed partition change cost $o(Vs)$. This proves (2) uniformly in the sixteen signs for fixed $M$. Omitting the smallest $h'/2$ skew pairs costs $t^{-h'/2}$, including exact kernels. Odd or excessive degree vanishes.

## Signed folds

Each intact scalar belongs to a strict half unless hit. Its reflection obeys the same spectral cutoffs because the spin lift interchanges the two normal hops and the central noise is invariant under reversal. If touched, its Fourier series is inserted before taking the two-half inequality. The absolute coefficient sum with one dimension factor per matrix entry is bounded by $\exp(C\beta^2\log\beta)$ since $|T|\le16\beta^2$. The remaining entry is a single oriented link divided by its dimension. Trivial representations can be omitted.

At the leaf, if the carried scalar modulus is $a_*$, the available upper bound for its log contribution with all color factors is

$$
 \log a_*+\sum_{l\ge1\ \mathrm{spin\ labels}}
                    \frac{\Lambda_l}{N}\log(l+1).
$$

Indeed the final unnormalized traces have length at least $N$ and the open entries cost at most one. Carrying the same external scalar into both estimates preserves its log contribution under the fair average. The length term is preserved in conditional mean by the half-link identity. At creation an entry of dimension $l+1$ changes this budget by $(1/N-1)\log(l+1)\le0$. This calculation is uniform in each term, including any later recut. Backward induction over the finite plane tree therefore works before taking the absolute Fourier sum. No expectation of a maximal random spin is needed.

The two planes hit any intact projected interval with probability at most $4\sqrt\beta/N$. The expected sum of surviving boxes and cumulative first expansions is exactly $k$. Thus for $a=\lfloor N/L\rfloor$ cuts along each axis,

$$
 \mathbb E k_{\rm cut}\le16ak\sqrt\beta/N\le16k/(\log\beta)^2,
 \qquad \mathbb E k'=k-\mathbb E k_{\rm cut}.
$$

All original row slots survive the scalar expansion. Each is doubled or erased on an interior, while the two opposite lists on a shared slice together contribute twice their initial count. Thus the mean final number is $h$. The four basis changes cost at most $h\log(12^2)$ in mean, including repeated and coincident slots.

The footprint of every surviving mark, generated path midpoint or row projects into some initial box under the common folds. There is no penalty per interior point. An arc of width $d$ intersects an interval of at most $2\sqrt\beta$ vertices for at most $d+2\sqrt\beta+2$ integer shifts, counting also half-bond positions. By the arc estimate and $a\ge N/(2L)$ eventually, the one-axis probability is at most $C L/N$. Independence of the axes and the union over original boxes give (4), even for choices of expansion terms depending on the preceding cuts.

## Terminal law and complete mass expansion

Every empty branch, after factoring out the carried scalar, has the four-antiperiodic trace and costs one. Only on a nonempty terminal branch is the absolute numerator bounded by the clipped product. Cauchy–Schwarz with the pure probability uses the intact scalar square bounded by its pure joint event. No mark is deleted by a monotonicity claim for a signed integral. The averaged log contribution apart from the rows is at most

$$
 k\beta^2\left[
 -c_0(1-16/(\log\beta)^2)+\frac C{\log\beta}
        +C_{J,M}(\log\beta)^8\beta^{-221/220}
 \right].
$$

For each fixed $M$ this is at most $-c_0 k\beta^2/2$ eventually. The row factor is $(12^2\sqrt{\beta/M})^h$, proving (1).

With the negative exponent and division by $\operatorname{Pf}(C)$, inserting the displayed exponential changes $-CD_m$ to $-C(D_m+H)$ on the prescribed sites. Each canonical charge pair contributes $1-H\lambda_i\lambda_j$ in its ordered frame. The six even factors commute. At one site, apart from the scalar multiplier, the sum of the row costs over all subsets is

$$
 \sum_{j=0\ \mathrm{pair\ counts}}^6
       \binom6j H^j(C^2\beta/M)^j
 =(1+HC^2\beta/M)^6\le(1+C^2a_0/M)^6 .
$$

Here $C$ in the row estimate is the numerical constant in (1). Including all scalar multipliers costs at most $96k\beta^2[\log(1+\lambda a_0/\beta)+\log(1+C^2a_0/M)]$ in the log. Choose $M$ first to make the second log less than $c/384$, then $N$ large enough for (1) at that $M$ and for the first log to obey the same strict bound. This proves (5) with $c'=c/2$.

## Exact replay

The submitted checker passed 36,686 assertions. My independent checker passed **2,285** assertions. It enumerates successive cut histories with first expansions and charged dimensions, tests the clipped determinant comparison and computes every one of the 64 charge-pair insertions on a one-site Wilson stencil at three masses, two gauge backgrounds and all sixteen seams. It checks the result against the charge-divided Pfaffian of the shifted operator. On the entirely singular stencil only the top insertion survives. The one-site tests verify the local algebra. The large-period probability and pressure estimates use the preceding analytic bounds.

~~~sh
git show dba644d43ede4b45db8f708db4bcf5fcb4c98733:n1/research/november_majorana_transfer_20261201/check_wilson_signed_marks_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from functools import lru_cache
from fractions import Fraction as Q
from math import prod,comb
import sympy as sp
count=Counter()
def check(tag,test):
    if not test:raise AssertionError(tag)
    count[tag]+=1
# Use doubled coordinates, sites even. Each generated edge carries
# log_2 dimension 1,2 or 3. Rows carry annihilation / creation slots.
def fold(N,c,keep):
    return tuple(x if ((x-c)%(2*N)<N)==keep else (2*c-x)%(2*N) for x in range(2*N))
def children(N,state):
    boxes,rows,dim,paid,cuts,origin=state
    for c in range(1,2*N,2):
        edge=list(dim)
        survivors=[]
        d=paid
        n=cuts
        for box in boxes:
            if any((x-c)%N==0 for x in box):
                n+=1
                for j,x in enumerate(box[1::2]):
                    size=1+(j+x)%3
                    edge[x]+=size
                    d+=size
            else:survivors.append(box)
        for keep in (False,True):
            f=fold(N,c,keep)
            B=[]
            for box in survivors:
                if f[box[0]]==box[0]:
                    B.extend((box,tuple((2*c-x)%(2*N) for x in reversed(box))))
            pair=[]
            for x in range(0,2*N,2):
                old=rows[f[x]//2]
                if (x-c)%N==0:pair.append((old[int(keep)],)*2)
                elif f[x]==x:pair.append(old)
                else:pair.append(old[::-1])
            yield (B,pair,[edge[i] for i in f],d,n,[origin[i] for i in f])
for N in (5,6,7):
    boxes=[tuple(range(5)),tuple(range(6,9))]
    witness=set().union(*boxes)
    slots=[(1,0),(0,2),(1,1),(1,0),(0,1)]+[(0,0)]*(N-5)
    states=[(boxes,slots,[0]*(2*N),0,0,list(range(2*N)))]
    for step in range(3):
        new=[]
        for state in states:
            kids=list(children(N,state))
            tot=lambda fn:sum(map(fn,kids))
            check('intact and cut',tot(lambda s:len(s[0])+s[4])==2*N*(len(state[0])+state[4]))
            check('slot average',tot(lambda s:sum(map(sum,s[1])))==2*N*sum(map(sum,state[1])))
            check('paid length',tot(lambda s:sum(s[2])-s[3])==2*N*(sum(state[2])-state[3]))
            new.extend(kids)
        states=new
        good=True
        for B,r,d,k,a,f in states:
            points=set().union(*B)
            good=good and len(points)==sum(map(len,B))
            points.update(x for x,v in enumerate(d) if v)
            points.update(2*x for x,v in enumerate(r) if sum(v))
            good=good and all(f[x] in witness for x in points)
        check('footprint',good)
        check('net dimensions',sum(sum(s[2])-N*s[3] for s in states)<=0)
# A dyadic decomposition of the determinant / thermal clipped product.
for beta,M in product((31,256,4099),(1,2,7,31)):
    u=Q(1,beta)
    t=M*u
    sig=[Q(0),u/7,u,2*u,3*u,4*u,11*u,17*u,Q(3,4),Q(1),Q(4)]
    for s in sig:
        r=(s*s+t*t)/max(s,u)**2
        check('floor envelope',max(s,t)**2<=s*s+t*t and r>=1)
        if s<=u:check('low slots',r<=1+M*M)
        else:
            w=u
            while 2*w<s:w*=2
            check('band slots',r<=1+M*M*u*u/(w*w))
    for j in range(len(sig)+1):
        check('complementary degree',t**j*prod(sig[j:])<=prod(max(s,t) for s in sig))
# Actual 12-coordinate charge at a single periodic site. Compare
# every minor term with direct mass-shifted, charge-divided Pfaffians.
I=sp.I
Y=sp.Matrix([[0,1],[-1,0]])
X=sp.diag(I,-I)
Z=X*Y
kron=sp.kronecker_product
C=kron(sp.Matrix([[0,1],[1,0]]),Y,sp.eye(3))
gam=[sp.diag(1,1,-1,-1)]+[kron(I*Y,-I*S) for S in (Z,Y,X)]
def adj(U):
    return sp.Matrix([[-sp.trace(A*U*B*U.H).expand()/2 for B in (X,Y,Z)] for A in (X,Y,Z)])
E=sp.eye(2)
grid=[(E,E,E,E),((E+X+Y+Z)/2,(E+X-Y+Z)/2,Y,Z)]
def wilson(links,eta,m):
    D=(m+4)*sp.eye(12)
    for P,U,s in zip(gam,links,eta):
        A=adj(U)
        D-=s*(kron(sp.eye(4)-P,A)+kron(sp.eye(4)+P,A.T))/2
    return D
def minors(A):
    @lru_cache(None)
    def pf(v):
        if not v:return sp.Integer(1)
        return sp.expand(sum((-1)**(j-1)*A[v[0],v[j]]*pf(v[1:j]+v[j+1:])
                             for j in range(1,len(v)) if A[v[0],v[j]]!=0))
    return pf
allslots=tuple(range(12))
charge=minors(C)(allslots)
pairs=[(i,j,C[i,j]) for i in allslots for j in allslots if i<j and C[i,j]]
check('original charge',charge==-1 and len(pairs)==6 and C.T*C==sp.eye(12))
cuts=[]
for mask in range(64):
    sel=[z for j,z in enumerate(pairs) if mask>>j&1]
    ids=tuple(i for x,y,_ in sel for i in (x,y))
    rest=tuple(i for i in allslots if i not in ids)
    v=ids+rest
    sign=(-1)**sum(x>y for j,x in enumerate(v) for y in v[j+1:])
    cuts.append((rest,len(sel),sign*prod(z for _,_,z in sel)))
beta,a0,lam=sp.Integer(43),5,2
H=a0/(beta+lam*a0)
scale=1+lam*a0/beta
for links,eta,m in product(grid,product((1,-1),repeat=4),(-1/beta,0,sp.Rational(1,3))):
    D=wilson(links,eta,m)
    A=-C*D
    check('charge skew',A.T==-A)
    check('bare mass',-C*wilson(links,eta,m+H)==A-H*C)
    pf=minors(A)
    terms=[z*(-H)**j*pf(ids)/charge for ids,j,z in cuts]
    direct=minors(A-H*C)(allslots)/charge
    check('all pair subsets',sp.expand(sum(terms)-direct)==0)
    check('scaled lift',sp.expand(sum(terms)*scale**6-
           minors(scale*(A-H*C))(allslots)/charge)==0)
    if A==sp.zeros(12):check('full saturation',terms==[0]*63+[H**6])
for M,c in product((1,5,1000),(1,4,144)):
    single=sum((H*c*c*beta/M)**j for ids,j,z in cuts)
    check('six-pair price',single==(1+H*c*c*beta/M)**6 and
          single<=(1+sp.Rational(c*c*a0,M))**6)
    for sites in (2,3,7):
        bill=sum(comb(6*sites,j)*(H*c*c*beta/M)**j for j in range(6*sites+1))
        check('all degrees',bill==single**sites)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
