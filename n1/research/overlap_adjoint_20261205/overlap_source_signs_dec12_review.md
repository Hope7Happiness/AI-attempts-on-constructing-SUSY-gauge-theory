# Independent technical review of the overlap source signs

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(9) for $0<m\le1$, including the empty-source case and arbitrary fixed choices of real or imaginary components. The joint signs retain the full interacting coefficient. Products of their individual conditional means need not equal their joint conditional moments. The estimate includes $m^l$ and the frame factor $t^l$.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a1796863d37b1ab27f8149106ea8cb6e9429c988) `a1796863d37b1ab27f8149106ea8cb6e9429c988` has sole parent and input main `a12e81edfbcd431d654f358c5e98c66e9dcae058`. Only the first two files were added. The many-line and imaginary-shift inputs match `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` and `a821f23a1d702de4a7e9fd03715a6c04b8192f41`. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `overlap_source_signs_dec12.md` | `47a8dc5385bcc85e35d34b62880f32ca896d5eb1` |
| `check_overlap_source_signs_dec12.py` | `a6b1af128a25bdc3e9187de587a50ea9b4c63a0e` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `marked_locality.md` | `0b5c0f5b8866befacdf4454b1467a008cdf697c7` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` |

The donor [Overlap.lean, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) at `986dd35e0c0c930b90b0cd5886fb066ff7126be0` returned blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, matching the source registry. The definition has the full factor $1/2$.

## Orientation and polarization

The thermal family has even site count. With the stipulated spin and color ordering, $\operatorname{Pf}(C)=(-1)^{3V}=1$. At $m=1$ the oriented vacuum is one. On the real admissible support $D+D^\dagger=2D^\dagger D$, so

$$
 A^\dagger A=m^2 1+(1-m^2)D^\dagger D\ge m^2 1 .
$$

Reality and continuity in mass give $p_m>0$. For a skew entry $A_{ij}$, $i<j$, differentiating the positive-exponent integral gives the insertion $\lambda_i\lambda_j$. The Pfaffian derivative is $(A^{-1})_{ji}p_m$, hence the contraction is $-A^{-1}$. The conjugated integral with $\overline A=\mathrm{spinJ}^T A\,\mathrm{spinJ}$ is restored by the determinant-one substitution in §2. This conjugation preserves row order.

Since $\Theta^2=-1$, applying $\Theta$ to $P(v)$ gives $-\lambda(\Theta v)\lambda(v)=P(v)$. Nilpotence follows from the repeated row. For fourth roots $\zeta$ the terms in $\zeta P(h-\zeta\Theta h')$ are

$$
 \zeta P(h)+\lambda(h)\lambda(h')
 -\zeta^2\lambda(\Theta h')\lambda(\Theta h)
 -\zeta\lambda(\Theta h')\lambda(h').
$$

Averaging gives (4) in exactly the specified order. Applying this separately to consecutive pairs preserves the full order in each word.

## Positive conditional law

Each of the odd and even row stacks has norm at most $\sqrt B$ by (1). Antiunitary transformation of every row and multiplication by diagonal unit phases preserve that norm. Thus each of the two stacks in (5) has norm at most $2\sqrt B$. Transposition preserves singular values, so the two terms together cost at most $8B$. Along the perturbation the relative norm is at most $m t(8B)/m=1/2$. No zero can occur, and invariance of each perturbing bilinear under $\Theta$ keeps the Pfaffian real. The initial positive sign persists on the entire path.

Expanding the commuting even nilpotents in (6) produces a multilinear polynomial in the pair signs. Fair averaging picks out the constant term one. Inserting a product of any subset of pair signs picks out precisely the corresponding coefficient. This proves normalization and all conditional moments without any factorization of the readings. Each product of the $P$ has a real reading, so the independent phase projections recover either requested component after averaging (4). For $l=0$ the real mean is $G_x$, and the imaginary mean is zero. These finite Borel kernels do not change the gauge marginal.

## Joint moment bound

For a specified set of $k$ words, integrate out every other sign first. The remaining coefficient has exactly one denominator $p_m$, canceled by the original gauge law. Its $2lk$ rows are the ordered $v,\Theta v$ pairs, of norms at most two. If the degree exceeds the dimension, the coefficient is zero. Otherwise the undivided skew bound gives on the deformed contours

$$
 |I|\le (4/u)^{lk} C_m(i\tau;u),\qquad u=\beta^{-1}.
$$

The physical prefactor $(mt)^{lk}$ is at most one. The functions of $\mathcal F$ and the conditioned unused links stay fixed throughout each deformation. Only the selected-link dependence of the undivided coefficient needs to be holomorphic, and the simultaneous majorant is uniform in all these row choices. In particular (3) of the imaginary estimate applies after integration over the whole pure law. No conditional moment bound at each fixed exterior is necessary. The remaining test is the product of the separately centered $G_x$ and bounded exterior factors. Selected links occur once, with no shared face, by the explicitly inherited many-line hypotheses. The many-line estimate then yields (3) with the same original $Z_m$. Uniformity in positive mass follows from that majorant and the cancellation just checked.

## Comparison on the sign cube

One may decrease $c_1$ in (3) so that $c_1\le12/C$. Since $k_0\le p/2$, the second inequality of (7) then implies $L\ge12\beta/c_1\ge C\beta$, also when $l=0$. Each exterior Walsh coefficient has modulus at most $\mathbb E_0F$. For degrees below $k_0$ there are at most

$$
 (p/k_0)^{k_0}(1+k_0/p)^p\le(ep/k_0)^{k_0}
$$

terms by the binomial polynomial. For every higher degree $k$, the exponent in (3), including the prefactor, is bounded by

$$
 C_1V\beta^{-221/220}-c_1 kL/(2\beta)\le -3p.
$$

Summing gives at most $2^pe^{-3p}\le e^{-2p}$. This is (8), including dependence on the exterior.

For independent fair signs the two values of the next conditional mean differ by at most $C/p$. Centering gives symmetric increments of size at most $C/(2p)$. The product of conditional exponential bounds is at most $e^{y^2 C^2/(8p)}$. Optimizing at $y=4pu/C^2$ proves the stated tail for $C>0$, with the constant case immediate. Write $u_*=C\sqrt{k_0\log(ep/k_0)/p}$ for the splitting point in (9). Beyond $u_*$ the exponential in (8) times that tail is bounded by $e^{-pu^2/C^2}$. Integrating the two pieces therefore costs at most $u_*+C\sqrt\pi/(2\sqrt p)+Ce^{-2p}$, which gives (9).

## Exact replay

The submitted checker passed 3,936 tests. My independent checker passed **26,029** assertions. It uses a complex half-circle block and a chiral kernel, direct exterior multiplication in Gaussian integers, complete phase and sign enumeration with repeated and overlapping rows, and Walsh reconstruction of the mixed real and imaginary sign laws. It verifies the empty case, dependent signs and concentration estimates separately. The integer scaling in the script cancels in each ratio as indicated and leaves the original mass weight.

~~~sh
git show a1796863d37b1ab27f8149106ea8cb6e9429c988:n1/research/overlap_adjoint_20261205/check_overlap_source_signs_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
from math import prod,comb,factorial
from random import Random
import sympy as sp
count=Counter()
def check(name,ok):
    if not ok:raise AssertionError(name)
    count[name]+=1
i=sp.I
E=sp.Matrix([[0,1],[-1,0]])
J=sp.diag(E,E,E,E)
chir=sp.diag(1,1,-1,-1,1,1,-1,-1)
C=-J*chir
U=sp.Matrix([[3,4*i],[4*i,3]])/5
K=sp.Matrix([[sp.zeros(2),U],[-U.H,sp.zeros(2)]])
D=sp.diag(0,0,1,1,(sp.eye(4)+K)/2)
check('half circle',D.H*D==(D+D.H)/2)
check('reality',D*J==J*D.conjugate() and D.T*C==C*D)
check('orientation',J.det()==1 and J**2==-sp.eye(8))
check('chiral kernel',D.nullspace()==[sp.eye(8)[:,0],sp.eye(8)[:,1]])
# Integer pairs below implement exact Gaussian arithmetic.
one=(1,0);zero=(0,0)
roots=(one,(0,1),(-1,0),(0,-1))
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def bar(a):return a[0],-a[1]
def times(a,b):return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def scale(a,t):return a[0]*t,a[1]*t
def join(terms):
    a=b=0
    for u,v in terms:a+=u;b+=v
    return a,b
def phase(terms):
    s=one
    for t in terms:s=times(s,t)
    return s
def gaussian(z):
    a,b=z.as_real_imag()
    if not a.is_Integer or not b.is_Integer:raise ArithmeticError
    return int(a),int(b)
def theta(v):
    return tuple(scale(bar(v[j^1]),(-1)**j) for j in range(8))
def wedge(v,w):
    return tuple(tuple(plus(times(a,d),neg(times(b,c))) for c,d in zip(v,w))
                 for a,b in zip(v,w))
def pair(v):return wedge(v,theta(v))
def as_matrix(A):return sp.Matrix([[x+i*y for x,y in row] for row in A])
def pfaffian(A):
    @lru_cache(None)
    def rec(ids):
        if not ids:return one
        row=A[ids[0]]
        return join(scale(times(row[ids[j]],rec(ids[1:j]+ids[j+1:])),(-1)**(j-1))
                     for j in range(1,len(ids)) if row[ids[j]]!=zero)
    return rec(tuple(range(8)))
# Direct exterior multiplication without Wick contraction or inversion.
def extend(P,v):
    dst={}
    for mask,x in P.items():
        for j,a in enumerate(v):
            k=1<<j
            if mask&k or a==zero:continue
            s=(-1)**((mask>>(j+1)).bit_count())
            dst[mask|k]=plus(dst.get(mask|k,zero),scale(times(x,a),s))
    return dst
def exponent(A):
    d={0:one}
    for j in range(8):
        for k in range(j+1,8):
            if A[j][k]==zero:continue
            u=tuple(A[j][k] if n==j else zero for n in range(8))
            v=tuple(one if n==k else zero for n in range(8))
            for mask,x in extend(extend(d,u),v).items():
                d[mask]=plus(d.get(mask,zero),x)
    return d
def read(P,rows):
    for v in rows:P=extend(P,v)
    return P.get(255,zero)
def matrix_sum(A,bs,eps):
    return tuple(tuple(plus(A[j][k],join(scale(B[j][k],s) for B,s in zip(bs,eps)))
                       for k in range(8)) for j in range(8))
def project(h,z,w):return tuple(plus(x,neg(times(z,y))) for x,y in zip(h,theta(w)))
def row(j):
    h=[zero]*8
    h[j]=(3,0)
    h[(j+1)%8]=scale(roots[(j*j+3*j+1)%4],4)
    return tuple(times((0,1),x) for x in h) if j==7 else tuple(h)
def test(q,p,l,ix,B):
    # h_integer=5h, A_integer=400 B q A, m=1/q, t=1/(16B).
    # Therefore each pair inserted in the scaled integral contributes mt.
    m=sp.Rational(1,q)
    A0=C*(m*sp.eye(8)+(1-m)*D)
    mat=(400*B*q*A0).expand()
    A=tuple(tuple(gaussian(mat[j,k]) for k in range(8)) for j in range(8))
    P=exponent(A)
    base=read(P,[])
    check('direct vacuum',base==pfaffian(A)==((400*B*q)**4*m*(1+m*m)/2,0))
    check('common mass',A0.H*A0==m*m*sp.eye(8)+(1-m*m)*D.H*D)
    H=[row(j) for j in ix]
    if H:
        HH=as_matrix(H)
        frame=(HH.H*HH).expand()
        check('frame',all((25*B*sp.eye(8)-frame)[:j,:j].det().expand()>0 for j in range(1,9)))
    check('row norm',all(sum(x*x+y*y for x,y in h)<=25 for h in H))
    for h in H:
        check('theta',theta(theta(h))==tuple(map(neg,h)))
    for a,b in zip(H[::2],H[1::2]):
        val=read(P,[a,b])
        m0=as_matrix([a,b])
        w=(-m0*mat.inv()*m0.T*base[0]).expand()
        check('positive exponent',val==gaussian(w[0,1]))
        check('order',val==neg(read(P,[b,a])))
    masks=range(1<<p)
    n=p*l
    signs=list(product((-1,1),repeat=n))
    projections=list(product((0,1),repeat=p))
    total=Counter()
    full=zero
    for z in product(roots,repeat=n):
        vs=[project(H[2*j],z[j],H[2*j+1]) for j in range(n)]
        bs=list(map(pair,vs))
        wts=[]
        for eps in signs:
            M=matrix_sum(A,bs,eps)
            wt=pfaffian(M)
            check('positive',wt[1]==0 and wt[0]>0)
            wts.append(wt[0])
        check('normalized',sum(wts)==len(signs)*base[0])
        for mask in range(1<<n):
            val=sum(w*prod(s for j,s in enumerate(eps) if mask>>j&1)
                    for w,eps in zip(wts,signs))
            rows=[h for j,v in enumerate(vs) if mask>>j&1 for h in (v,theta(v))]
            check('all pair marginals',(val,0)==scale(read(P,rows),len(signs)))
        xphases=[phase(z[l*x:l*x+l]) for x in range(p)]
        for mask in masks:
            chosen=[x for x in range(p) if mask>>x&1]
            val=sum(w*prod(prod(eps[l*x:l*x+l]) for x in chosen) for w,eps in zip(wts,signs))
            for modes in projections:
                total[mask,modes]+=val*prod(xphases[x][modes[x]] for x in chosen)
            if mask==(1<<p)-1:full=plus(full,scale(phase(z),val))
    check('polarized full',full==scale(read(P,H),4**n*len(signs)))
    for x in range(p):
        direct=read(P,H[2*l*x:2*l*(x+1)])
        for modes in projections:
            check('requested projection',total[1<<x,modes]==4**n*len(signs)*direct[modes[x]])
    return total,4**n*len(signs)*int(base[0])
cases=[(5,2,2,[1,4,0,6,3,7,2,5],2),(10**6,3,1,[0,1,2,0,3,7],3),
       (1,2,1,[0,1,1,0],3),(9,2,0,[],1)]
examples=[test(*args) for args in cases]
# Reconstruct the full sign law by Walsh inversion after averaging
# phases and the two independent sign families at each origin.
dependent=False
for (moments,z),(_,p,l,ix,B) in zip(examples,cases):
    G=(Q(1,3),Q(-2,5),Q(3,4))
    for modes in product((0,1),repeat=p):
        targets=[Q(moments[k,modes],z)*prod(G[j] for j in range(p) if k>>j&1)
                 for k in range(1<<p)]
        if targets[3]!=targets[2]*targets[1]:dependent=True
        def chi(k,x):return (-1)**((k&x).bit_count())
        weights=[sum(chi(k,x)*v for k,v in enumerate(targets))/(1<<p) for x in range(1<<p)]
        check('positive projected law',min(weights)>0 and sum(weights)==1)
        for k,t in enumerate(targets):
            check('all projected moments',sum(w*chi(k,x) for x,w in enumerate(weights))==t)
        if l==0:
            for j in range(p):check('empty source',targets[1<<j]==(1-modes[j])*G[j])
check('correlation retained',dependent)
# A finite exterior with a different biased low-order law on each fiber
# and an explicit high-order perturbation. Check the event supremum.
for p in range(2,11):
    for k in range(1,p//2+1):
        low=sum(comb(p,j) for j in range(k))
        check('low count',low*k**k*p**(p-k)<=(p+k)**p)
        for ext in (-1,1):
            q=1<<p
            den=32**p
            w=[prod((2+ext*(-1)**(x>>j&1)) for j in range(k-1))*(den//2**(k-1))+
               ext*(-1)**x.bit_count() for x in range(q)]
            check('joint law',sum(w)==q*den and min(w)>0)
            trs=w.copy()
            for j in range(p):
                for r in range(q):
                    if not r>>j&1:
                        s=r+(1<<j)
                        trs[r],trs[s]=trs[r]+trs[s],trs[r]-trs[s]
            for r in range(q):
                if r.bit_count()>=k:check('high spectator terms',abs(trs[r])<=q)
            check('event supremum',sum(max(0,n-low*den) for n in w)*9**p<=q*den)
# Exact one-sided binomial tails. The rational right side is
# (1-x/M)^M <= exp(-x) with x=2p u^2.
for p in range(2,33):
    for r in range(p//2+1,p+1):
        tail=Q(sum(comb(p,j) for j in range(r,p+1)),2**p)
        x=Q((2*r-p)**2,2*p)
        M=2*p*p
        check('fair concentration',tail<=(1-x/M)**M)
for j in range(30):
    check('cosh series',2**j*factorial(j)<=factorial(2*j))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
