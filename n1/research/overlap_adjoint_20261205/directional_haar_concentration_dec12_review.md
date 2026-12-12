# Independent technical review of directional Haar concentration

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(7) for the stated pure gauge law. The constants work for each prescribed Borel family, uniformly in that choice. No supremum over families is taken inside the event. This proof leaves the change to the physical massless density to a separate argument.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ae0339fd33e568e5265b5793afbb495a1001e06b) `ae0339fd33e568e5265b5793afbb495a1001e06b` has sole parent [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/86ea1af8b6b3bb87bd4ff701d84d06848e14303d) `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. Only the first two files were added. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `directional_haar_concentration_dec12.md` | `e7bd58ee28fb09a1d3b6104161017042353ad860` |
| `check_directional_haar_concentration_dec12.py` | `58e464da43f88f960ff4d73c415f532896abc5c8` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `terminal_link_haar_limit.md` | `1543dc4740dfcb1bfb1b109c717ed8c50f9e4e31` |
| `original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |
| `../joint65_20261211/overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |

## Conditional laws and the uniform Haar component

No face meets two selected links. Thus on each complement of positive conditional normalization the density splits into the products of the six one-link factors, including all collars. The remaining fibers have zero marginal mass. The staples and eligibility of every selected link are measurable on the complement even for the common packing. In the eligible case the normalized sum of the six centers is within $4\delta$ of each center. For $h=\beta^{-1/2}\le\delta$, the angle-$h$ ball there keeps all six collars uniformly positive. The Wilson loss from the maximum is at most $6\beta(1-\cos h)\le3$. The upper bound for the whole integral after removing the peak is $C h^3$ by the Gaussian radial integral. The ball has Haar mass at least $c h^3$. This gives a common positive mixture weight.

For (2) one may take $A=12$ when $h\le1$. The relative radial mass of the interval in §2 is at least $7/(32A^3)$ by $\theta/2\le\sin\theta\le\theta$. For $2\le l\le A/h$ all angles in the character average there have modulus at most one. The cosine deficit is at least one quarter of the squared argument. Thus

$$
 1-|a_l|\ge \frac7{32A^3}\cdot\frac14
           \left(\frac h{2A}\right)^2\frac{l^2-1}{3}
 \ge\frac7{2048A^5}l^2 h^2,\qquad
 |a_l|\le\frac{h^2/(2l)}{h^3/12}=\frac{6}{lh}.
$$

For $s>3$ the sum over $l>A/h$ is at most
$2^{-s}[(A/h)^2+(A/h)^3/(s-3)]$. The low modes cost $C e^{-cs/\beta}$ by reserving half their Gaussian exponent at $s/\beta\ge1$. The high-mode polynomial in $h^{-1}$ is absorbed for $s\ge C\beta$. Absolute convergence of the character series gives the density bound pointwise. Translated central ball laws can be moved to one end of the convolution, leaving the other factors in their original order.

With mixture weight $\eta>0$, at least $q/2$ eligible sites give at least $\eta q/4$ balls except with probability at most $e^{-\eta q/16}$. For a good vector piece, product domination therefore loses at most $C v e^{-c\ell/\beta}$. A fixed $C_0\ge1$ in $\ell=\lceil C_0\beta\log(2v)\rceil$ makes this at most $1/4$ for every $v\ge2$. A vector refresh uses one Bernoulli draw of probability $3/4$ for the entire vector. The residual measure is the original vector law minus $3/4$ product Haar, divided by $1/4$.

## Conditioning the original products

For a longitudinal displacement $s$ the exact word identity is
$P_Y(s)(W_{x+s\hat\mu})_{YZ}=(W_x)_{YZ}P_Z(s)$. Both sides traverse the same $b+s$ positive edges including at a seam. The segment for a final vertex supplies the second prefix even when that vertex has no outgoing test edge.

Condition on the complement and on a successful choice of the outer refresh flags. On the product group of the $v$ vertices, let $A$ be the first-third product, $M$ the middle product, and $D$ the last-third product including the remainder. Given all middle increments, $A,D$ are independent Haar by the two fresh draws. For bounded Borel functions $\phi,\psi$, with normalized product Haar integration,

$$
 \int \phi(A)\psi(AMD)\,dA\,dD
 =\int\phi(A)\,dA\int\psi(D)\,dD .
$$

This is independent of all middle increments and successful flags. The flags concern only the outer thirds. Consequently even after fixing the vector of full products, or just the tested sublist, the initial prefix is Haar independent of the original middle increments. Conditioning before providing the last draw would require a different argument.

The action on a list obeys $(W^g)^h=W^{gh}$. Haar averaging of a Borel table is Borel and constant along each orbit. This proves zero Haar mean separately at every index in (3), including cycles, with no assumption on stabilizers or continuity. Arbitrary dependence on $U_{\ne\mu}$ is fixed on this fiber.

In the middle, all intervening increments preserve product Haar. The final increment at a retained index gives $\operatorname{osc}(K f)\le\operatorname{osc}(f)/4$ for that transition $K$, where oscillation is supremum minus infimum. The present value plus the conditional future sum has range at most $16/3$. The successive centered differences therefore cost at most $32 k t^2/9$ in the log moment generating function on success. At $|t|\le(\log2)/4$ the extra term before the logarithm is bounded by

$$
 2\cdot 2^{-k}(e^{2k|t|}-1)
 \le 4 k |t|e^{-k(\log 2)/2}.
$$

This gives (5) even for a complement yielding an empty retained list.

## Packing, omission and the final tail

Parallel links sharing a plaquette differ by one signed transverse step. Their possible coarse differences are among at most $\min(v^2,n^4)$ values. Including coincidences and longitudinal offsets gives at most $7(2b-1)d$ forbidden origins per selection. A maximal packing thus has $p\ge V/[7(2b-1)d]$. For each translate of the packing every retained test depends only on its own selected links and the common complement. The conditional bounds multiply. The arithmetic mean of the translated sums is exactly $(p/V)\sum_{x\ \mathrm{origins}}S_x$ for the original labels at those origins. Convexity gives (6) without independence between translates.

For $k\ge8$ one has $b<3(k+1)\ell\le4k\ell$. If $B_x\le b/32$, there are at most $2 B_x/\ell\le k/4$ bad indices in all thirds. The lost sum has modulus at most $4 B_x/\ell\le16k B_x/b$. Above the cutoff the loss is at most $2k\le64 k B_x/b$. Thus (4) holds with 64. Failure of the staple condition forces one incident face above $\delta^2/2$ in energy by the triangle inequality. A face has at most two positive $\mu$-links. Each such link occurs exactly $vb$ times over all translations. Hence (7) holds with

$$
 \sum_{x\ \mathrm{origins}} B_x\le4\delta^{-2}vb E,\qquad
 \left|\overline F-\frac1{kV}\sum_{x\ \mathrm{origins}}S_x\right|
 \le256\delta^{-2}v E/V .
$$

The paper containing the all-face input is set in a narrower thermal family. Its pure estimate applies here at every periodic $N\ge2$ and $\beta>0$. Indeed choose any transfer axis and halve the Wilson coefficient on all its crossing faces in the rescaled weight $e^{-\beta E_f}w/w(1)$. There are $3N^3$ such faces per step. The one-face operator comparison gives the modified positive transfer bounded above by $2^{9N^3/2}$ times the original. Eigenvalue min–max and the trace of the $N$th powers bound the exponential moment at coefficient $\beta/2$ for this axis by $2^{9V/2}$. Hölder over the four axes counts each face twice, giving $\mathbb E_{\rm g}e^{\beta E/4}\le2^{9V/2}$. No parity or coupling restriction enters this pure argument. In particular

$$
 \mathbb P_{\rm g}\{\beta E>(4+18\log2)V\}\le e^{-V}.
$$

For $\beta\ge1$ one has $\ell\le2 C_0\beta\log(2v)$. Taking $b\ge48 C_0\beta\log(2v)$ gives $k\ge8$ and $pk\ge V/[112 C_0 d\beta\log(2v)]$. The choices $t=\pm u/16$ fit the stated range and give exponent at most $-7 p k u^2/144$ after allowing $4e^{-k(\log2)/2}$ in the threshold. Combining with (7) and the energy tail proves (1).

## Exact replay

The submitted checker passed 84,358 tests. My independent checker passed **174,594** assertions. It uses the binary dihedral subgroup of order twelve, noncommuting path and cycle products, arbitrary finite tables, and exact backward conditional sums. It builds packings directly from incident plaquettes in all four directions and checks the translated loss, radial constants, and binomial estimates. These calculations test finite identities. The continuous Haar and uniform probability estimates follow from the arguments above.

~~~sh
git show ae0339fd33e568e5265b5793afbb495a1001e06b:n1/research/overlap_adjoint_20261205/check_directional_haar_concentration_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(305412)
count=Counter()
def check(tag,ok):
    assert ok,tag
    count[tag]+=1
# Binary dihedral subgroup of SU(2). Elements are a^i b^j with
# ord(a)=6, b^2=a^3 and b a b^{-1}=a^{-1}.
G=range(12)
def times(x,y):
    i,j=x%6,x//6
    k,l=y%6,y//6
    return (i+(-1)**j*k+3*j*l)%6 + 6*((j+l)%2)
op=[[times(i,j) for j in G] for i in G]
inv=[op[i].index(0) for i in G]
def mul(x,y):return op[x][y]
def prod(seq):
    m=0
    for x in seq:m=mul(m,x)
    return m
for i,j,k in product(G,repeat=3):
    check('group',mul(mul(i,j),k)==mul(i,mul(j,k)))
check('noncommutative',mul(1,6)!=mul(6,1))
def apply(w,h):
    x,y=w
    g,k=h
    return mul(mul(inv[g],x),k),mul(mul(inv[k],y),g)
H=list(product(G,repeat=2))
idx={x:i for i,x in enumerate(H)}
size=len(H)
def both(x,y):return mul(x[0],y[0]),mul(x[1],y[1])
for n,b in product((2,3,5),(3,8,13)):
    N=n*b
    z=rng.choices(G,k=N)*3
    for start in range(N):
        segment=lambda p,q:prod(z[start+p:start+p+q])
        for j in range(b+1):
            g=segment(0,j)
            check('periodic edge',segment(j,b)==prod([inv[g],segment(0,b),segment(b,j)]))
            check('cycle',segment(j,N)==prod([inv[g],segment(0,N),g]))
# Last Haar draw with arbitrary multiplication on both sides.
# Count the joint law with the whole first prefix at each fixed
# sequence of middle states. Marginalize also to an open path.
for trial in range(7):
    u,v,r,s,tail=[rng.choice(H) for _ in range(5)]
    middle=[rng.choice(H) for j in range(5+trial)]
    M=(0,0)
    for g in middle:M=both(M,g)
    pre=[both(both(u,h),v) for h in H]
    suf=[both(both(r,h),both(s,tail)) for h in H]
    joint=Counter()
    partial=Counter()
    for x in pre:
        y=both(x,M)
        for z in suf:
            w=both(y,z)
            joint[x,w]+=1
            partial[x,w[0]]+=1
    check('success law',len(joint)==size**2 and set(joint.values())=={1})
    check('one terminal',len(partial)==size*len(G) and set(partial.values())=={len(G)})
# Origin-dependent arbitrary real tables. The last increment is
# 3/4 Haar and 1/4 of a nonstationary two-point residual.
orbit=[[idx[apply(w,h)] for h in H] for w in H]
steps=9
maps=[]
for j in range(steps):
    skipped=(0,0)
    for _ in range(j%4):skipped=both(skipped,rng.choice(H))
    updates=[both(skipped,rng.choice(H)) for _ in (1,2)]
    maps.append([[idx[both(g,u)] for g in H] for u in updates])
for cycle in (False,True):
    table=[]
    for j in range(steps):
        f=[rng.choice((-1,0,1)) for _ in range(size)]
        table.append([f[idx[w]] if cycle else f[w[0]] for w in H])
    sums=[[sum(t[u] for u in row) for row in orbit] for t in table]
    for w,row in enumerate(orbit):
        value=[0]*size
        scale=size
        for lag in range(steps):
            j=steps-1-lag
            total=sums[j][w]
            check('orbit projection',all(sums[j][u]==total for u in row))
            f=[size*table[j][u]-total for u in row]
            check('centering',sum(f)==0 and max(map(abs,f))<=2*size)
            if lag==0:
                value=f
            else:
                m1,m2=maps[j+1]
                tail=[value[p]+2*value[q] for p,q in zip(m1,m2)]
                check('oscillation',max(tail)-min(tail)<=3*(max(value)-min(value)))
                scale*=12
                value=[x*(scale//size)+y for x,y in zip(f,tail)]
            check('martingale mean',sum(value)==0)
            ran=max(value)-min(value)
            check('range',3*ran*4**(lag+1)<=16*scale*(4**(lag+1)-1))
            weights=[1+(p+j+w)%11 for p in range(size)]
            n=sum(weights)
            one=sum(x*a for x,a in zip(value,weights))
            two=sum(x*x*a for x,a in zip(value,weights))
            check('variance',4*(two*n-one*one)<=n*n*ran*ran)
# Explicit incident-face sets on the fine torus. No formula for
# conflicting origin differences is used to construct these packs.
for n,b,axis in [(2,2,0),(2,3,1),(3,2,2),(2,4,3),(3,3,1)]:
    N=n*b
    V=N**4
    fine=list(product(range(N),repeat=4))
    coarse=list(product(range(n),repeat=4))
    def jump(x,j,h,l):
        r=list(x)
        r[j]=(r[j]+h)%l
        return tuple(r)
    def code(x):
        a,b0,c,d=x
        return a+N*(b0+N*(c+N*d))
    incident={}
    for x in fine:
        i=code(x)
        incident[i]=[j*V+code(jump(x,j,h,N))
                     for j in range(4) if j!=axis for h in (-1,0)]
    starts=([coarse[-1]],[jump(coarse[0],axis,h,n) for h in range(n)],
            rng.sample(coarse,n+1),coarse)
    for init in starts:
        vertices=set(init)|{jump(x,axis,1,n) for x in init}
        v=len(vertices)
        links=[jump(tuple(b*i for i in x),axis,h,N)
               for x in vertices for h in range(b)]
        check('link multiplicity',len(set(links))==v*b)
        base={f for x in links for f in incident[code(x)]}
        check('no shared faces',len(base)==6*v*b)
        forbidden=0
        seen=set()
        pack=[]
        copies=[0]*V
        for a0,a1,a2,a3 in fine:
            crossed=set()
            for i,j,y,z in links:
                a=(a0+i)%N+N*((a1+j)%N+N*((a2+y)%N+N*((a3+z)%N)))
                crossed.update(incident[a])
                copies[a]+=1
            if not crossed.isdisjoint(base):forbidden+=1
            if crossed.isdisjoint(seen):
                seen.update(crossed)
                pack.append((a0,a1,a2,a3))
        d=min(v*v,n**4)
        check('all translated copies',set(copies)=={v*b})
        check('forbidden',forbidden<=7*(2*b-1)*d)
        check('coverage',len(pack)*forbidden>=V)
        check('packing',len(seen)==6*v*b*len(pack))
        # Translation average with fixed arbitrary labels on the fine torus.
        labels=[rng.randrange(-9,10) for _ in fine]
        total=0
        for a0,a1,a2,a3 in pack:
            total+=sum(labels[(a0+i)%N+N*((a1+j)%N+N*((a2+y)%N+N*((a3+z)%N)))]
                       for i,j,y,z in fine)
        check('translation',total==len(pack)*sum(labels))
# Translation budgets per transverse copy, with periodic wrap.
for n,k,ell in product((2,4),(8,11,17),(1,2,5,8)):
    b=3*k*ell+rng.randrange(3*ell)
    N=n*b
    starts=sorted({0,1,n-1})
    vals=[rng.randrange(-2,3) for _ in range(N)]
    for rough in (set(),{N-1},set(range(ell)),set(range(b//32)),
                  set(range(b//32+1)),set(range(0,N,19))):
        pref=[0]
        for i in range(2*N):pref.append(pref[-1]+(i%N in rough))
        total=0
        missed=0
        for x in range(N):
            roots=[(x+b*y)%N for y in starts]
            B=sum(pref[r+b]-pref[r] for r in roots)
            retained=0
            missed+=B
            uncut=sum(vals[(x+j*ell)%N] for j in range(k+1,2*k+1))
            if 32*B<=b:
                good=[]
                for j in range(1,3*k+1):
                    good.append(all(2*(pref[r+j*ell]-pref[r+(j-1)*ell])<=ell
                                    for r in roots))
                check('outer thirds',2*min(sum(good[:k]),sum(good[2*k:]))>=k)
                check('missed pieces',(3*k-sum(good))*ell<=2*B)
                retained=sum(vals[(x+j*ell)%N] for j in range(k+1,2*k+1) if good[j-1])
            total+=retained
            check('local discard',b*abs(retained-uncut)<=64*k*B)
        check('multiplicity',missed==len(starts)*b*len(rough))
        check('translated discard',b*abs(k*sum(vals)-total)<=64*k*missed)
# Radial deficit and high-frequency integral constants.
A=12
for j in range(2,15):
    h=Q(1,j)
    L=A*j
    radial=((h/A)**3-(h/(2*A))**3)/(4*h**3)
    check('radial mass',radial==Q(7,32*A**3))
    for l in range(2,L+1):
        square=Q(sum(w*w for w in range(1-l,l,2)),l)
        check('low frequency',radial*square*(h/(2*A))**2/4>=Q(7,2048*A**5)*l*l*h*h)
    for s in (4,5,9,13):
        tail=sum(l*l*Q(L,2*l)**s for l in range(L+1,2*L+1))
        check('frequency tail',tail<=Q(L**3,2**s*(s-3)))
from math import comb
for q in range(1,1025,7):
    s=(q+1)//2
    small=sum(comb(s,i)*15**(s-i) for i in range((q+63)//64))
    check('binomial',small*256**q<=16**s*255**q)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
