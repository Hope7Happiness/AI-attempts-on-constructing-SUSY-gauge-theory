# Independent technical review of the bare Wilson hierarchy

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18, D01–D04 and D11. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (2)–(5) on the full tail of the calendar for masses eventually in (1). The limits are for fixed lists of bare observables with the common equation subtraction and the original thermal denominator. The translated-cylinder mean-square statement uses nonnegative mass. The local contact does not establish a separated interaction, mass tuning or convergence of a renormalized composite hierarchy.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ee9c991585b43cb8ac3d6d1c97f5bcceaea3b1e9) `ee9c991585b43cb8ac3d6d1c97f5bcceaea3b1e9` adds only the first two files to sole parent `8933f0e28d35a64d058473a63ef193ce1943b246`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The equation and center proofs both match `154e3f550b563977d207c7684456a7356dab35a7`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_bare_hierarchy_dec12.md` | `cf8881eb2095d9bad0d713f5fadfabe2a1e81cc2` |
| `check_wilson_bare_hierarchy_dec12.py` | `3ff29240bc1b8c8ce35f022682df6e8f747554ad` |
| `wilson_graph_propagation_dec12.md` | `e4187bf28d422e60640927a12094808d47132540` |
| `wilson_equation_distributions_dec07.md` | `3e30c28545f76b2563ca8681e35fe39fafca7275` |
| `wilson_center_limits_dec07.md` | `a9ef7422941179c775e4336fc60915bd769c071f` |
| `wilson_graph_density_dec12.md` | `66b8900755fb43a4064e431083dc75be2421767d` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `wilson_seam_sectors_dec12.md` | `487c83517fc75e063cb01e180b1bcd294fe2ea0c` |
| `../stage30_20261124/wilson/fine/gap_and_locality.md` | `7c673e29fe984e0714495bbea9691dc089ea9be0` |
| `../stage30_20261124/wilson/fine/source_module.md` | `03ee916de014086ce360bfb059052bba4f720940` |
| `../overlap_adjoint_20261205/four_space_center_surfaces.md` | `9074d76da1b1626eeeea8346bf2be0b8ad9de9d7` |

## Undivided contacts

For invertible $D_W$, the negative Gaussian with odd sources on the left has quadratic source exponent

$$
 -\tfrac12(\xi^TD_W+\eta^T)(C D_W)^{-1}(D_W^T\xi+\eta).
$$

The transpose relation gives $D_W(CD_W)^{-1}=C^{-1}$ and $C^{-1}D_W^T=D_W C^{-1}$. The single global subtraction cancels the equation quadratic term, including mixed terms between different equation lists. The additional exponent relative to the ordinary-source polynomial is $-\xi^TC^{-1}\eta$. Replacing $D_W$ everywhere by $D_W+s1$ first proves this identity for all large real $s$. Both undivided coefficients are polynomials in $s$, hence agree also at zero for every real mass and singular field. This cancellation precedes all estimates, including at unbounded positive mass.

With $k=l$, the $k$ minus signs and $k(k-1)/2$ odd crossings yield $(-1)^{k(k+1)/2}\operatorname{sgn}(\pi)$ on the tags. The ordered physical word adds $(-1)^{k(2k-1)}$, giving $(-1)^{k(k-1)/2}\operatorname{sgn}(\pi)$. Thus the physical mixed contact is $+C^{-1}$ and the tag contact is $-C^{-1}$. Every contraction contains its own site delta. Coincidence is imposed before evaluating the path word. If $k>l$ there are too few ordinary tags, and odd surplus vanishes by parity. The remaining even surplus is the original undivided minor, including saturation terms.

## Physical powers and uniformity

Write $a=a_n$ and $l=k+2h$. With $u$ independent gauge bases the exact power is

$$
 a^{3k/2+5l/2+4u}=a^{4(k+u)}a^{5h}.
$$

For the fixed negative interval both the time and spatial rates have strictly positive minima. In the strict band the rate is $c_0/\beta$. For $m\ge1$ it is uniformly positive. Taking the minimum of these three bounds in units of $\beta^{-1}$, for $\beta\ge1$, gives a common $c_*>0$ even for sequences alternating between regimes. All three estimates already divide by the original thermal partition.

For any position tuple, each elementary edge has at most $N_n$ bonds eventually by compact support. From graph propagation, the absolute reading against $F$ costs the mass bound plus the centered density bound, hence (3) after enlarging $C'$ to absorb all long-edge factors as well. The graph may depend on every surplus site. For one surplus pair the sum over its second endpoint costs at most

$$
 \left(1+\frac{2}{e^{c_*/\beta}-1}\right)^4
 \le (1+2\beta/c_*)^4 .
$$

This uses at most two sites at each nonzero distance in each cyclic coordinate. The first endpoint costs at most $(2R/a+2)^4$, so the measured pair costs at most $aB_R(1+2\beta/c_*)^4$. Each identified mixed pair or gauge base costs at most $B_R$. There are $l!/(l-k)!$ injections and $(2h)!/(2^h h!)$ matchings in the distance majorant. This proves (4). With $aN_n=3^n$ and $36a^2 N_n=1$, the remaining factor for $h>0$ is bounded by a constant times $a^h(1+\beta)^{6J+4h}$, tending to zero. The bound uses no derivative of the test.

## Affine graphs on pairing diagonals

Substitution of a pairing into the vertex functions preserves integer slopes and the nested grid constants. Identically equal coordinate functions must stay equal. Zero segments are identities. On a fixed line collinear overlaps split at the union of the endpoints. For distinct axes two segments meet precisely when the other two coordinates agree and each fixed transverse coordinate lies in the closed interval of the other segment along that axis. This covers endpoint touches and interior intersections. Each crossing coordinate is therefore already among the endpoint coordinates in that direction. Coincident cuts add no positive segment. At most $2P$ collinear endpoints and $P$ transverse points per segment give the safe bound $J=P(3P+2)$. The resulting positive edges have disjoint bonds, including those in overlapping reversed words.

The coordinate order determines all of these tests and all traversal signs. Hence the pushforward of the independent Haar matrices to the finite word is constant in each open region even for a fixed Borel reading. In particular, for an edge and its inverse on a mixed diagonal the product is one identically. Separate off-diagonal readings do not determine this diagonal value.

There are at most $4(2P)^2$ nonconstant coordinate differences. A difference with nonzero integer slope has at most $2/\sqrt a+2$ sample points in any one-dimensional strip section. Multiplying by $a$ and bounding the other $4(k+u)-1$ factors gives the stated strip measure at most $4 A_\pi B_R^{k+u}\sqrt a$. For a cell crossing a comparison plane the initial difference is at most $a$ times the sum of absolute slopes, eventually at most $\sqrt a$. Constant nonzero differences are bounded away from zero for each fixed list. Thus outside these strips every nonempty edge has at least $a^{-1/2}$ bonds and the vacuum estimate gives (5). Inside the strips the absolute price is bounded by a constant times $\sqrt a(C'\beta^6)^J$, tending to zero.

Off the exceptional cells the charge and Haar graph reading are fixed within the cell. Sampling the identified test costs at most $4(k+u)a\|\nabla\Phi_\pi\|_\infty$ per unit volume. Its derivative already includes both arguments of each paired coordinate. The union of contributing cells has volume at most $B_R^{k+u}$. For zero variables only the fixed positive differences occur. The derivative is needed solely for convergence, leaving the stated order-zero bound. These estimates hold per permutation before summing (2).

## Joint and center statements

Subdivision preserves the Haar law by multiplication of independent factors. A common refinement handles reversal and omission and gives consistent finite laws on the countable fixed grids. For independently translated cylinders the overlap of collinear edges requires equality of transverse coordinates on a proper affine set. Off that null set their Haar readings factorize. Prescribed products at the same base use the common graph. The second moment with the conjugate cylinder gives mean-square convergence of the smear under the positive vacuum for $m_n\ge0$.

The exact compact center change of variables leaves $D_W$, the subtraction and the denominator unchanged. Reversal uses the same bond sign. Disjoint anchored polygons keep their linking sign and independent translated bases encounter the boundary only on null sets. The bounded precomposed readings use the same off-strip estimates and the same vanishing strip contribution on each identified diagonal. This retains the center identity without determining nonexact flux weights.

## Exact replay

The submitted checker passed 56,031 assertions. My independent checker passed **44,703** assertions. It multiplies the exterior polynomials directly in an invariant temporal Wilson block, including a zero mode, checks the full fiber charge, both boundary signs, all physical powers, four-dimensional affine subdivisions and contact permutations, strip cells and compact center signs.

~~~sh
git show ee9c991585b43cb8ac3d6d1c97f5bcceaea3b1e9:n1/research/november_majorana_transfer_20261201/check_wilson_bare_hierarchy_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,permutations,product
from math import factorial,prod,isqrt
import sympy as sp
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
# Full color charge and one invariant two-spin, one-color temporal block.
E=sp.Matrix([[0,1],[-1,0]])
C4=sp.Matrix([[sp.zeros(2),E],[E,sp.zeros(2)]])
C12=sp.kronecker_product(C4,sp.eye(3))
check('all fiber coordinates',C12.T==-C12 and C12.T*C12==sp.eye(12))
check('trace contact',sp.trace(C12*(-C12))==12)
C=sp.kronecker_product(E,sp.eye(2))
# Multiply even nilpotent bilinears in an exterior algebra.
# The increasing order is equation tags, ordinary tags, physical slots.
def multiply(poly,i,j,a):
    if not a:return
    assert i<j
    bits=(1<<i)|(1<<j)
    for m,x in list(poly.items()):
        if m&bits:continue
        s=(-1)**((m>>(i+1)).bit_count()+(m>>(j+1)).bit_count())
        poly[m|bits]=poly.get(m|bits,0)+s*x*a
def bil(poly,M,offset):
    check('skew',M.T==-M)
    for i,j in combinations(range(4),2):
        multiply(poly,i+offset,j+offset,Q(M[i,j]),)
def wedge(M,tag,physical,poly):
    for i,j in product(range(4),repeat=2):
        if M[i,j]:multiply(poly,tag+i,physical+j,Q(M[i,j]))
def parity(labels):
    return (-1)**sum(x>y for j,y in enumerate(labels) for x in labels[:j])
def indices(mask):return tuple(i for i in range(4) if mask>>i&1)
for seam,mass in product((-1,1),(-sp.Rational(1,2592),0,1,2**80)):
    T=sp.Matrix([[0,1],[seam,0]])
    D=(mass+1)*sp.eye(4)-sp.diag(T.T,T)
    A=C*D
    p={0:1}
    bil(p,-A,8)
    wedge(sp.eye(4),4,8,p)
    ordinary={j:p.get(15<<8|j<<4,0) for j in range(16)}
    wedge(D,0,8,p)
    bil(p,-D*C,0)
    if not mass and seam==1:
        check('kernel saturation',ordinary[0]==0 and ordinary[15]!=0)
    for u,v in product(range(16),repeat=2):
        I,J=indices(u),indices(v)
        k,l=len(I),len(J)
        direct=p.get(15<<8|v<<4|u,0)
        if k>l or (l-k)%2:
            check('excess or odd',direct==0)
            continue
        ans=0
        for sel in permutations(J,k):
            rem=tuple(t for t in J if t not in sel)
            s=parity(sel+rem)*(-1)**(k*(k+1)//2)
            ans+=s*prod(-C[i,j] for i,j in zip(I,sel))*ordinary[sum(1<<i for i in rem)]
        check('all tags',direct==ans)
        if k==l:
            minor=(-C).extract(I,J).det()
            check('ordered contact',(-1)**k*direct==
                  (-1)**(k*(k-1)//2)*minor*ordinary[0])
# Scaling before summing positions, using the actual calendar.
for n in range(11):
    H=36*3**n
    N=36*3**(2*n)
    a=Q(1,H)
    check('calendar',a*N==3**n and 36*a*a*N==1)
    for k,h,u in product(range(4),repeat=3):
        l=k+2*h
        power=3*k+5*l+8*u
        check('joint power',power%2==0 and a**(power//2)==a**(4*(k+u))*a**(5*h))
        check('surplus after sums',a**(power//2)*H**(4*(k+u+h))==a**h)
        check('assignment count',factorial(l)//factorial(2*h)*factorial(2*h)//(2**h*factorial(h))
              ==factorial(l)//(2**h*factorial(h)))
# Integer affine endpoints. Axis 0 carries coincident and reversed
# intervals, with transverse intersections, tangencies and skew lines.
def family(x,y,z,t,s):
    return [(0,(-3*s,0,0,0),(x,0,0,0)),
            (0,(z,0,0,0),(-3*s,0,0,0)),
            (0,(x,0,0,0),(y,0,0,0)),
            (0,(t,0,0,0),(y,0,0,0)),
            (1,(t,-s,0,0),(t,s,0,0)),
            (2,(x+y-z,0,-s,0),(x+y-z,0,z-t,0)),
            (3,(x,0,0,-s),(x,0,0,s)),
            (0,(2*z-t,0,x-z,0),(t-y,0,x-z,0)),
            (1,(y,0,0,0),(y,x-z,0,0))]
def cut(edges):
    endpoints=[p for d,a,b in edges for p in (a,b)]
    rank=[sorted({p[j] for p in endpoints}) for j in range(4)]
    chamber=tuple(tuple(rank[j].index(p[j]) for j in range(4)) for p in endpoints)
    labels={};used=set();words=[]
    for i,(d,a,b) in enumerate(edges):
        lo,hi=sorted((a[d],b[d]))
        def xy(r):return a[:d]+(r,)+a[d+1:]
        cuts={lo,hi}
        for e,c,f in edges:
            if e==d:
                for p in (c,f):
                    if xy(p[d])==p and lo<=p[d]<=hi:cuts.add(p[d])
            else:
                p=xy(c[d])
                if (lo<=p[d]<=hi and c[:e]+(p[e],)+c[e+1:]==p and
                    min(c[e],f[e])<=p[e]<=max(c[e],f[e])):
                    cuts.add(c[d])
        forward=a[d]<=b[d]
        pieces=[];expanded=[]
        for left,right in zip(sorted(cuts),sorted(cuts)[1:]):
            key=d,xy(left),xy(right)
            fine=[(d,xy(r)) for r in range(left,right)]
            if key not in labels:
                if used.intersection(fine):raise AssertionError('repeated bond')
                used.update(fine)
                labels[key]=len(labels)+1
            expanded.extend(fine);pieces.append(labels[key])
        check('exact refinement',expanded==[(d,xy(r)) for r in range(lo,hi)])
        words.append(tuple(pieces if forward else [-j for j in pieces[::-1]]))
    check('edge count',len(labels)<=len(edges)*(3*len(edges)+2))
    return chamber,tuple(words)
seen={}
for x,y,z,t in product(range(-2,3),repeat=4):
    for s in (1,3):
        key,words=cut(family(s*x,s*y,s*z,s*t,s))
        check('order chamber',words==seen.setdefault(key,words))
        if x==z:check('diagonal inverse',words[0]==tuple(-i for i in words[1][::-1]))
        if x==y:check('null segment',not words[2])
# Mixed contact permutations. The normalized trace of an unrepeated
# unmatched edge has zero Haar mean. Identity words have mean one.
for x,y in product(range(-3,4),repeat=2):
    for pi in [(0,1),(1,0)]:
        z,t=[(x,y)[i] for i in pi]
        key,w=cut(family(x,y,z,t,1))
        reduced=[]
        for j in w[0]+w[1]:
            if reduced and reduced[-1]==-j:reduced.pop()
            else:reduced.append(j)
        # The two paths may also have a common prefix. Cyclicity of
        # the normalized trace removes a conjugating word at the ends.
        while len(reduced)>=2 and reduced[0]==-reduced[-1]:reduced=reduced[1:-1]
        check('shared contact graph',(not reduced)==(x==z))
        check('uncancelled edges',len(set(map(abs,reduced)))==len(reduced))
# Strip cells for differences with two slopes after identification.
for n in range(6):
    H=36*3**n
    for u,v,r in product((-5,-1,1,3),(1,-3,5),(-2,0,1)):
        for j in range(-H,H+1,max(1,H//12)):
            # Grid units. u*i+v*j+r*H is the physical difference times H.
            b=v*j+r*H
            q=isqrt(H)
            low,high=sorted((Q(-q-b,u),Q(q-b,u)))
            lo=max(-H,-((-low.numerator)//low.denominator))
            hi=min(H,high.numerator//high.denominator)
            check('strip sections',max(0,hi-lo+1)<=2*q+2)
            if (abs(u)+abs(v))**2<=H:
                # Check every possible starting cell that could cross zero.
                for i in range((-b)//u-12,(-b)//u+13):
                    vals=[u*(i+e)+b+v*f for e,f in product((0,1),repeat=2)]
                    if min(vals)<=0<=max(vals):
                        check('crossing strip',vals[0]**2<=H)
# A compact dual three-chain with physical half-width one and normal 3.
def parity_bond(p,d,H):
    return int(d==3 and p[3]==0 and all(-H<r<=H for r in p[:3]))
for H in (6,18,36,108):
    for r in (-2*H,0,2*H):
        for s in (-2*H,0,2*H):
            cross=sum(parity_bond((i,0,0,t),3,H) for i in (r,s) for t in range(-H,H))
            check('linking sign',(-1)**cross==(-1)**(int(r==0)+int(s==0)))
            check('retracing contact',(-1)**(2*cross)==1)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
