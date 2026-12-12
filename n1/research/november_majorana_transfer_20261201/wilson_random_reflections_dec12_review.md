# Independent technical review of all-period Wilson product bounds

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. Li Botao, human operator. Derivation by OpenAI Codex GPT-6 /root. Distinct internal AI reviewer OpenAI Codex GPT-6 /root/overlap_review. 12 December 2026.

**Verdict.** I accept (2)–(7) under the fixed locality, degree, distinguished multiplicity and deficit assumptions of §1, $0<b_0\le |m|\le1/2592$, and $\beta/\log N$ in a compact positive interval. The estimate is uniform in list lengths and all real spin signs for sufficiently large $N$ of either parity. It uses units of $Z_4$. It does not estimate the integrated absolute value in (2) or permit arbitrary multiplicity of distinguished centers. No grade change or external verification.

## Source pins

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ce08a3bb55da57838fadb77aa0df11cd6af9d122) `ce08a3bb55da57838fadb77aa0df11cd6af9d122`, parent `6043944792b142661afd9504ab3ebe822530ff3c`, input main `8861e770d53d9e487c427b0f4b0f36a67a853e77`. Only the first two files were added. I checked these Git objects relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `check_wilson_random_reflections_dec12.py` | `f5dcf98c8c43a7593c0fb9a8eaade9379fe7b495` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../joint65_20261211/wilson_clipped_rows_dec12.md` | `f734425ee6883558e5ac8af931435d0f700ccf2d` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../wilson_signed_magnetic_contact/README.md` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` |

## Floor and terminal bound

The two polynomial trace errors cost $24\delta V$ in total. The factor $1/4$ uses all $12V$ eigenvalues of $D_W^*D_W$. At the free thermal grid the floor is inactive because $\sigma_{\min}\ge |m|$. For fixed polynomial degree below $N/2$, a diagonal hopping term has zero displacement on the cover. Swapping adjacent steps in different axes gives a represented plaquette error bounded by $2\sqrt{2E_f}$. Each fixed loop shape uses a bounded number of faces and each face occurs in a bounded number of translates. After the scalar quadratic inequality on each $\sqrt{E_f}$ the additional tilt in (3) uses $\beta-2\sqrt\beta$. The interpolation fraction towards $\beta/2$ equals $4/\sqrt\beta$. Halving each of the six plane couplings costs $2^{3V/2}$ by the magnetic calculation and its anisotropic application in the electric flux proof. Hence the log price per site is at most $36\log(2)/\sqrt\beta$. The pressure comparison at thermal spin and the surface bound to $Z_4$ supply the remaining vanishing cost. First fixing $\delta$ and then letting it decrease gives (3) uniformly.

With $h$ even, the row wedge has norm at most one. Its complementary skew compression uses the largest $12V-h$ singular values in the determinant upper bound. The square root loses at most $u^{-h/2}$ from the clipped product even if the matrix has a kernel. If $M$ is the maximum face incidence over the intact distinguished cubes, apply $t\le M(e\sqrt\beta)^{-1}\exp(\sqrt\beta\,t/M)$ to each cube sum $t$ in (1). Their total is at most $M$ times the global sum of deficits. This proves the terminal modulus estimate. An empty word at the final spin costs exactly one after normalization.

## Colored coefficients before gluing

Write $U,V$ for successive spatial configurations. At the retained temporal links $g$, the action on link-space wavefunctions is pullback by the inverse of the endpoint site rotations, tensored with the exterior action of the adjoint matrices. Thus $K G(g)$ has kernel $K(U,g\cdot V)$ times that exterior action. On a spatial bond from $x$ to $y$ its plaquette argument is $U_{xy}^{-1}g_x V_{xy} g_y^{-1}$, up to cyclic order. The coherent overlap carries $\bar\psi_t\operatorname{Ad}(g)\psi_{t+1}$ in canonical units. This reproduces both projected temporal Majorana hoppings by skew transposition. No gauge fixing of a colored coefficient is used. Integrating a marked link as an unweighted Gauss projection would in general be wrong.

Bi-invariance of each scalar convolution under simultaneous left and right translations gives $[K,G(g)]=0$. Conditional on two independent Haar half links, the cut operator therefore factors as claimed. After adjunction the two possible gluing orders contain $K G(g h^{-1})$ or $K G(g^{-1}h)$. In the first case retain $h$ and replace $g$ by the full link times $h$. In the second retain $g$ and replace $h$ by $g$ times the full link. These are product Haar changes on the whole set of crossing links. The same auxiliary variable is used for all marks on one bond. At fixed auxiliary variable one copy contributes scalars of modulus at most one and the other contributes one real linear quaternion functional of norm at most one per occurrence. This works also for inverse orientations, since quaternion conjugation is orthogonal on the real coordinates.

A bounded fixed-degree polynomial on a fixed cube has uniformly bounded expansion cost by equivalence of norms on the finite-dimensional restriction space. Expansion is required only when the cube meets a plane. An intact polynomial on one side may remain inside its half integral. At a shared slice the scalar is multiplication in the common spatial variable. Each half remains Hilbert–Schmidt since the end factors $K^{1/2}$ are Hilbert–Schmidt and the internal convolution kernels and slice matrices are bounded at fixed cutoff. These arguments apply on the full gauge and Fock Hilbert space.

## Odd periods, coherent order and seams

The spin decomposition $\psi=v$, $\bar\psi=u^T\epsilon$ preserves the row norm. The scaling by $\sqrt{2\kappa}$ per original coordinate cancels the source-map factor. After ordering the variables, moving each annihilator past earlier odd coefficients contributes the same permutation sign as moving its coherent variable to the left. This gives (4), including odd slice words. An interior word $c_I B c_J^\dagger$ has adjoint $c_{J^{\rm rev}} B c_{I^{\rm rev}}^\dagger$, with the superscript denoting reversal of the label list.

At the slice cut the two genuine factors are $c_I B^{1/2}$ and $B^{1/2}c_J^\dagger$. Their reflected products at that slice, after cyclic rotation of the ordinary matrix trace, are respectively

$$
 c_I B c_{I^{\rm rev}}^\dagger,\qquad
 c_{J^{\rm rev}} B c_J^\dagger .
$$

No exchange of two canonical letters across $B$ is involved. This retains contact terms even when both lists contain the same label. The two new row counts there are $2|I|$ and $2|J|$. Multiplication by a periodic-spin parity at the crossing is unitary and disappears in the Hilbert–Schmidt inequality. Moving the seam uses site signs with unit Berezin Jacobian and at most an overall sign on the chosen monomial. The ordinary reflected trace reinstates antiperiodicity in that axis only. Any permutation sign in the Berezin ordering has modulus one. Odd periods use one slice and one midpoint throughout, without changing the number of time steps.

## Iteration

For each cut the triangle inequality and the maximum of products of the two norms are taken before the logarithm. For a nonzero starting modulus a positive product can be chosen. The logarithmic inequality averages two children with equal weights and adds one log expansion cost. The cut may be randomized independently because each deterministic cut gives an upper bound. Term selection at a given node needs no future cuts.

An untouched cube produces either two copies or zero, each with probability one half. Mirror interiors are disjoint, preserving the distinguished multiplicity. Among $4s$ operations with $s=\lceil N/L\rceil\le2N/L$, each existing cube incurs probability at most $C/N$ of first expansion. This gives (5) and an expected total of at most $Ck/L$ first expansions. Off a crossing a linear mark contributes two copies or zero, including when a shared slice is assigned to one side. At a crossing it contributes at most one after fixing the auxiliary variable. Their accumulated mean count is bounded by $Ck/L$ at each step, so the additional expected expansion cost is at most $Ck/L^2$. Row counts have constant conditional mean. Reversal preserves the chosen coordinate basis within each axis, so the total basis cost is $4h\log\sqrt{12}$.

On the doubled circle, integer sites and edge midpoints have different parities. Both are preserved by the fold. Every surviving descendant maps back into the original footprint, including a linear mark obtained on a cut edge and a row at a fixed slice. The sequence of projection maps is independent of term choices. Reversal in law therefore applies to the image of the entire circle. For length $d\ge8$ an interval of length $d/2$ in the middle contains at least $d/2-1\ge d/4$ possible first cuts, and folding there removes at least $d/4$ of length. For smaller lengths use nonexpansion. Jensen then gives (6). For $s\ge2$ the reciprocal increment yields $z_s\le8+16N/(s-1)\le8+32N/s$, and $s=1$ is immediate.

At each fixed grid parity the number of points in a length-$d$ closed arc is at most $d+1$ in the original coordinate. Translation invariance and independence across the four axes give (7) by a union bound over at most $C(k+h)$ footprint points. The terminal log cost $\rho_N V$ then contributes at most $C\rho_N L^4(k+h)$. At fixed large $L$ the distinguished retention is at least $3/4$, and $(3/4)\log(\sqrt\beta/C)\ge(\log\beta)/4$ eventually. Choosing $N$ afterwards absorbs the two scalar costs into $\epsilon k$ and permits $C_{b_0}=e\,12^2(2/b_0)^{1/2}$.

## Exact replay

The submitted checker passed 112,169 tests. My independent checks passed **190,656** assertions, split into 19,392 and 171,264. The first compares direct ordered Berezin coefficients with two-mode transfer traces, including both spin signs, then compares the two odd-cut norm squares with separately evaluated reflected Grassmann integrals. The second checks noncommutative finite-group gluing and exact evolution of the distribution of image arcs. Finite models test identities only.

~~~sh
git show ce08a3bb55da57838fadb77aa0df11cd6af9d122:n1/research/november_majorana_transfer_20261201/check_wilson_random_reflections_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from functools import lru_cache
from random import Random
from fractions import Fraction as F
cnt=Counter()
def ck(tag,val):
    assert val,tag
    cnt[tag]+=1
def tr(A):return sum(x[i] for i,x in enumerate(A))
def t(A):return tuple(zip(*A))
def mm(A,B):
    C=t(B)
    return tuple(tuple(u[0]*v[0]+u[1]*v[1]+u[2]*v[2]+u[3]*v[3] for v in C) for u in A)
def word(seq):
    a=E
    for b in seq:a=mm(a,b)
    return a
def diag4(a,b,c,d):
    return ((a,0,0,0),(0,b,0,0),(0,0,c,0),(0,0,0,d))
E=diag4(1,1,1,1)
P=diag4(1,-1,-1,1)
C=[tuple(tuple((-1)**((j&((1<<k)-1)).bit_count())*int((j&(1<<k))!=0 and i==j-(1<<k))
               for j in range(4)) for i in range(4)) for k in range(2)]
def gamma(g):
    a,b,c,d=g
    return ((1,0,0,0),(0,a,b,0),(0,c,d,0),(0,0,0,a*d-b*c))
def inv(g):
    a,b,c,d=g
    return a,c,b,d
def mul(g,h):
    a,b,c,d=g
    x,y,z,w=h
    return a*x+b*z,a*y+b*w,c*x+d*z,c*y+d*w
one=(1,0,0,1)
group=[g for a,b in product((-1,1),repeat=2) for g in [(a,0,0,b),(0,a,b,0)]]
# Direct coefficient extraction in psi_0 bar_0 psi_1 bar_1 order.
def direct(slices,links,sign):
    N=4*len(slices)
    A=[[0]*N for _ in range(N)]
    def plus(i,j,v):
        A[i][j]+=v
        A[j][i]-=v
    for p,(B,a) in enumerate(slices):
        for i,j in product(range(2),repeat=2):
            plus(4*p+2*i+1,4*p+2*j,-B[2*i+j])
            plus(4*p+2*i+1,(4*p+4+2*j)%N,links[p][2*i+j]*(sign if p==len(slices)-1 else 1))
        plus(4*p,4*p+2,-a)
        plus(4*p+1,4*p+3,a)
    @lru_cache(None)
    def pf(mask):
        if mask==0:return 1
        bit=mask&-mask
        m=mask-bit
        i=bit.bit_length()-1
        s=0
        for j,v in enumerate(A[i]):
            if v and (m>>j)&1:s+=(-1)**((m&((1<<j)-1)).bit_count())*v*pf(m^(1<<j))
        return s
    def val(labels):
        mask=(1<<N)-1
        z=1
        for p,(I,J) in enumerate(labels):
            for mode,rows in enumerate((I,J)):
                for j in rows:
                    k=4*p+2*j+mode
                    if not (mask>>k)&1:return 0
                    z*=(-1)**((mask&((1<<k)-1)).bit_count())
                    mask^=1<<k
        return z*pf(mask)
    return val
@lru_cache(None)
def operators(b,a,I,J):
    # B=R R^T, R lower triangular with entries h,l,k.
    h,l,k=b
    S=((h*k,0,0,a),(0,l,k,0),(0,-h,0,0),(0,0,0,1))
    L=word([C[i] for i in I]+[S])
    R=word([t(S)]+[t(C[i]) for i in J])
    return L,R,mm(L,R)
def spatial(p):
    (h,l,k),a=p
    return (h*h,h*l,h*l,l*l+k*k),a
def rev(x):
    I,J=x
    return J[::-1],I[::-1]
lists=[(),(0,),(1,),(0,1)]
labels=list(product(lists,repeat=2))
rng=Random(55209)
for n in (3,4,5,7):
    pars=[((2+p%3,1-2*(p%2),2+p%2),p%3-1) for p in range(n)]
    data=[spatial(p) for p in pars]
    links=[group[(3+p)%8] for p in range(n)]
    for sign in (-1,1):
        lhs=direct(data,links,sign)
        closures=[E if sign==-1 else P]
        for q in (product(labels,repeat=n) if n==3 else [rng.choices(labels,k=n) for i in range(256)]):
            ops=[operators(*p,*r)[2] for p,r in zip(pars,q)]
            rhs=tr(word([z for U,g in zip(ops,links) for z in (U,gamma(g))]+closures))
            ck('ordered coefficient',lhs(q)==rhs)
    if n%2==0:continue
    h=n//2
    la=links[:h]+[one]+[inv(u) for u in reversed(links[:h])]
    lb=[inv(u) for u in reversed(links[h+1:])]+[one]+links[h+1:]
    va=direct(data[:h+1]+data[h:0:-1],la,-1)
    vb=direct([data[0]]+data[:h:-1]+data[h+1:],lb,-1)
    for I,J in labels:
        for _ in range(50):
            q=[(I,J)]+rng.choices(labels,k=n-1)
            ops=[operators(*p,*r)[2] for p,r in zip(pars,q)]
            L,R,_=operators(*pars[0],I,J)
            g=rng.choice(group)
            u=mul(inv(g),links[h])
            A=word([R]+[z for i in range(1,h+1) for z in (gamma(links[i-1]),ops[i])]+[gamma(g)])
            B=word([gamma(u)]+[z for i in range(h+1,n) for z in (ops[i],gamma(links[i]))]+[L])
            qa=[(J[::-1],J)]+q[1:h+1]+[rev(x) for x in q[h:0:-1]]
            qb=[(I,I[::-1])]+[rev(x) for x in q[:h:-1]]+q[h+1:]
            x=va(qa)
            y=vb(qb)
            ck('odd right',x==tr(mm(A,t(A))))
            ck('odd left',y==tr(mm(B,t(B))))
            for seam in (E,P):
                ck('odd cyclic',tr(word([A,seam,B]))**2<=x*y)
for g,h in product(group,repeat=2):
    ck('exterior',mm(gamma(g),gamma(h))==gamma(mul(g,h)))
print(dict(cnt),sum(cnt.values()))
PY
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from fractions import Fraction as F
cnt=Counter()
def ck(tag,truth):
    assert truth,tag
    cnt[tag]+=1
# Binary dihedral group q^6=1, j^2=q^3, j q j^-1=q^-1.
G=list(product(range(6),range(2)))
def mul(x,y):
    i,j=x
    k,l=y
    return ((i+(-1)**j*k+3*j*l)%6,(j+l)%2)
def inv(x):
    i,j=x
    return (-i%6,0) if j==0 else ((i+3)%6,1)
def act(g,x):
    p,q=g
    return mul(mul(p,x),inv(q))
def image(g,i):
    k,j=g
    return (k+(-1)**j*i)%3
# Half kernel I+ones with counting measure. Square is I+14*ones.
def half(x,y):return 1+(x==y)
def full(x,y):return 14+(x==y)
for g in product(G,repeat=2):
    for h in [(G[i],G[(3*i+1)%12]) for i in range(12)]:
        a,b=g
        c,d=h
        f=(mul(a,inv(c)),mul(b,inv(d)))
        for i in range(3):ck('color',image(a,image(inv(c),i))==image(f[0],i))
        for x in G:
            y=act(g,x)
            ck('endpoints',act(f,act(h,x))==y)
    for x,y in product(G,repeat=2):
        ck('kernel',full(act(g,x),act(g,y))==full(x,y))
        ck('split',sum(half(x,z)*half(z,act(g,y)) for z in G)==full(x,act(g,y)))
# Integer numerator of the scalar quaternion coordinate.
def re(x):return [2,1,-1,-2,-1,1][x[0]] if x[1]==0 else 0
for m in range(1,9):
    def weight(g):
        z=1
        for i in range(m):z*=re(mul(G[(3*i+2)%12],g))
        return z
    for flip in (0,1):
        d=Counter()
        for g,h in product(G,repeat=2):
            x=mul(g,inv(h)) if not flip else mul(inv(g),h)
            d[x]+=weight(g)*weight(h)
        for x in G:
            r=sum(weight(g)*weight(mul(g,x) if flip else mul(x,g)) for g in G)
            ck('joint half',r==d[x])
# Exact Markov evolution of all image arcs on doubled circles.
def fold(i,c,s,n):
    y=(i-c)%(2*n)
    return (c+s*min(y,2*n-y))%(2*n)
for n in (7,8,9,12,15,16,23,24,31,32,41,42):
    U=frozenset(range(2*n))
    maps=[tuple(fold(i,c,s,n) for i in U)
          for c in range(1,2*n,2) for s in (-1,1)]
    states=Counter({U:1})
    prev=None
    for j in range(1,10):
        after=Counter()
        for arc,count in states.items():
            for f in maps:after[frozenset(f[i] for i in arc)]+=count
        total=(2*n)**j
        ck('mass',sum(after.values())==total)
        weight=Counter()
        mean=0
        for arc,count in after.items():
            ck('arc',sum((i+1)%(2*n) not in arc for i in arc)==1)
            mean+=(len(arc)-1)*count
            for i in arc:weight[i]+=count
        z=F(mean,2*total)
        if prev is not None:
            ck('recurrence',z<=prev-max(0,prev-8)**2/(16*n))
        ck('length',z<=8+F(32*n,j))
        for i in U:
            ck('point',F(weight[i],total)<=(z+1)/n)
            ck('translation',weight[i]==weight[i%2])
        prev=z
        states=after
    # One old elementary crossing mark leaves one child mark per
    # choice. On an odd shared slice assign both copies to one side.
    for c in range(1,2*n,2):
        for i in U:
            pair=[sum(fold(t,c,s,n)==i for t in U) for s in (-1,1)]
            if n%2 and i==(c+n)%(2*n):pair=[2,0]
            ck('budget',sum(pair)==2)
            ck('support',all(not r or fold(i,c,s,n)==i for r,s in zip(pair,(-1,1))))
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
