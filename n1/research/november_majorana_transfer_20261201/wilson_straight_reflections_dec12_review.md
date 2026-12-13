# Independent technical review of straight Wilson reflections

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18, D01 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6) at the corrected revision. The estimate uses positive-length straight paths, the designated bond exclusion and $Z_4$ units. The proof also permits the indicated removal of the endpoint cost.

**Resolved defect.** [Original submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8fc2c351d3643f815b4283068c74d006d8039171) `8fc2c351d3643f815b4283068c74d006d8039171`, proof blob `ada3def61727ea980f4ad621f4236de61c12a55c`, did not explicitly exclude a closed zero-bond path. Its unnormalized trace at $l\ge1$ with four antiperiodic directions and no other insertions gives $l+1$ on the left of (1), with $A=B=\Lambda=h=0$ and right side one. I raised this counterexample. The [corrected revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8b404a343d266089f6e4c6ea94e46aa2565d848e) `8b404a343d266089f6e4c6ea94e46aa2565d848e` has that submission as sole parent and adds exactly the positive-length hypothesis in §1. The checker is unchanged. Straight orientation fixes the direction and sense of traversal throughout a path.

## Immutable inputs

Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The first submission adds only the proof and checker to the adjacent-transport commit `022b584bda8c01afe9a41f028151e2496a562d4b`. I verified that the gluing predecessor matches `ce08a3bb55da57838fadb77aa0df11cd6af9d122`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` |
| `check_wilson_straight_reflections_dec12.py` | `1021d47ce26db8f26a6e6455bc22644807ce1197` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |

## A single cut

For the normal link array $g$ use the unitary $G(g)$ sending a spatial configuration and coherent ket to their site transforms. Its action on a positive spatial bond is $U_{ij}\mapsto g_i U_{ij}g_j^{-1}$. Thus the kernel at $U,V$ of $K G(g)$ contains the weight of $U_{ij}^{-1}g_i V_{ij}g_j^{-1}$ and the coherent overlap contains the adjoint transport from that same $g$. Simultaneous site covariance gives $K G(g)=G(g)K$. In particular the kinetic convolution splits before any site Haar average. The temporal spin twist is a parity operator at a bisected link. Its square with its adjoint is one. Each slab contains a Hilbert–Schmidt $K^{1/2}$ with the remaining factors bounded at fixed cutoff. Direct-sum Hilbert–Schmidt Cauchy–Schwarz gives (2), without a count of summands.

For two independent copies of a retained oriented slab, let $g_+,h_+$ be its incoming half links and $g_-,h_-$ its outgoing half links. In the cyclic product with the adjoint the two seams read

$$
 G(h_+)^\dagger K G(g_+)=K G(h_+^{-1}g_+),\qquad
 G(g_-)K G(h_-)^\dagger=K G(g_-h_-^{-1}).
$$

Each pair pushes product Haar to normalized Haar. Let $U,V$ be the two interior transports of an arc. Its two exposed color indices contract to

$$
 \operatorname{tr}\!\left[
 D_l(g_+ U g_-)D_l(h_+ V h_-)^\dagger\right]
 =
 \operatorname{tr}D_l\!\left(U(g_-h_-^{-1})V^{-1}(h_+^{-1}g_+)\right).
$$

This is the unnormalized trace. Inverse traversal inverts both joined links and reverses the order. With only the outgoing cut exposed one gets $u^\dagger D_l(U(g_-h_-^{-1})V^{-1})u$ for the original free column $u$. With only the incoming cut exposed one gets $v^\dagger D_l(V^{-1}(h_+^{-1}g_+)U)v$ for the other column $v$. The color sums factor by retained arc even for multiple windings. All occurrences at a given seam use the very same Haar product. The interiors remain independent.

For the source word $c_I B_{\rm slice}c_{J'}^\dagger$ the adjoint reverses both lists and interchanges them. At a shared slice the two choices produce exactly

$$
 c_I B_{\rm slice}(c_I)^\dagger,\qquad
 (c_{J'}^\dagger)^\dagger B_{\rm slice} c_{J'}^\dagger .
$$

Here each displayed dagger on a parenthesized list reverses its order. These identities follow by joining the two positive half densities, with cyclicity on the shared slice. No generator crosses the density. A tangential scalar on the shared slice multiplies its conjugate at the same gauge configuration. The two list lengths after gluing are $2|I|$ and $2|J'|$. Interior rows are doubled or erased. The mean row count is therefore unchanged. The canonical coherent scaling and the underlying Berezin orientation cancel as in the source map. Ordering signs are common to the fixed coordinate lists. Once per axis run a unit row costs at most $\sqrt{12}$ by the unitary coordinate change.

## Counting and conditional folds

An uncut retained arc gives two copies. A single-ended cut arc gives one path with two copies of its free endpoint. An arc between successive mirrors has length $N/2$ and gives one closed path of length $N$. Counting half bonds makes this last identity exact for odd periods. A free endpoint on the slice mirror is assigned with its incident arc. In each spin sector the sum over both choices of the resulting endpoint counts and lengths is therefore twice the original count and length. A tangential trace has length at least $N$ by the corrected hypothesis. These observations prove (3) and the final bound $\Lambda_l'/N$ on the number of traces.

For a nonzero parent the upper bound may use a maximizing coordinate term before choosing the retained side. Both resulting norms must be nonzero. Conditioning on previous cuts and such choices preserves all the count identities. No maximization over future folds is needed. A new link midpoint maps to an old midpoint under the fold, including the rejoined bisected link. The same property holds for every surviving row site.

In each axis the inverse chronological composition has the same distribution as the forward composition. With arc length $d\ge8$, a mirror lies in its middle half with probability at least $d/(4N)$ and then decreases its length by at least $d/4$. Thus the mean obeys the cited arc recursion, and $a\ge1$ folds leave mean length at most $8+32N/a$. On either grid the number of points in an arc is at most its length plus one. Integer translation invariance and independent axis choices give

$$
 \Pr(\text{nonempty after }N\text{ folds per axis})
 \le 41^4(\Lambda+h)/V.
$$

On the empty branch all four spins are now antiperiodic and the normalized modulus is exactly one. On every other branch extract only the final trace dimensions and apply the adjacent estimate with no selected bonds. Its volume cost is paid on that branch. Taking mean logarithms proves (4). No endpoint dimension was used.

## Protection

A protected segment missing both mirrors lies wholly in one strict interior. Its protected children in the retaining outcome have disjoint bond midpoints. Any other occurrence at one of those midpoints would map back to an occurrence on the old protected segment, contradicting the previous exclusion. This also rules out a collision with descendants of a path which lost protection. A bisected link on a mirror is outside both protected interiors.

The per-step expected protected weight of a copy is its old weight conditional on a miss, and zero conditional on a hit. By the two grid counts the total fractional loss is at most

$$
 3\lfloor N/D_0\rfloor\,2/N+
 \lfloor N/(D_0b)\rfloor\,2(b+1)/N\le10/D_0 .
$$

This yields (5) for the heaviest axis. Survival implies that some original endpoint lies in the fold image. With $\lfloor N/(D_0 b)\rfloor\ge1$ the longitudinal probability per endpoint is at most $(9+64D_0)b/N$. Otherwise $D_0 b/N>1$. Each transverse probability is at most $(9+64D_0)/N$ eventually. There are at most $2B$ candidate endpoints. This gives (6) without conditioning the arc law on survival.

Use the protected bound on $B'>0$ and (4) on its complement. All positive length, trace and row costs can be averaged over both outcomes by (3). At most eight runs contribute at most $4h\log12$ for coordinate changes. The remaining log contribution is at most

$$
 C_J B b s-\frac{c_1 bB}{8\beta}
 \le-\frac{c_1 bB}{16\beta}
$$

eventually since $\beta s=\beta^{-1/220}$. This establishes the stated bound including the case $b=N$.

## Exact replay

The submitted checker passed 178,608 assertions. My independent checker passed **32,217** assertions. It compares direct ordered Berezin Pfaffians with even and both odd slab closures, including complex pairing and parity. A binary dihedral test uses the adjoint action on a two-mode invariant plane, a nontrivial gauge permutation and central kinetic operator. It compares integrated Hilbert–Schmidt sums for opposite coincident colors against the single joined link with its source Pfaffian. Further checks cover windings, endpoint assignments, protected descendants and exact arc-image distributions on both grids. This finite group tests the representation and joining identities. The full Wilson measure enters through the analytic calculation above.

~~~sh
git show 8b404a343d266089f6e4c6ea94e46aa2565d848e:n1/research/november_majorana_transfer_20261201/check_wilson_straight_reflections_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import sympy as sp
count=Counter()
def check(tag,condition):
    if not condition:raise AssertionError(tag)
    count[tag]+=1
I=sp.I
R=sp.Rational
kron=sp.kronecker_product
E=sp.eye(2)
X=sp.diag(I,-I)
Y=sp.Matrix([[0,1],[-1,0]])
Z=X*Y
def mm(*args):
    M=sp.eye(args[0].rows)
    for A in args:M=(M*A).expand()
    return M
def tr(*args):return mm(*args).trace().expand()
# Binary dihedral subgroup. Its adjoint preserves the Y,Z plane.
u=(E+X)/sp.sqrt(2)
group=[mm(u**i,Y**s) for s in (0,1) for i in range(8)]
lookup={tuple(U):i for i,U in enumerate(group)}
mul=[[lookup[tuple(mm(U,V))] for V in group] for U in group]
inv=[lookup[tuple(U.H)] for U in group]
def times(*ids):
    v=0
    for t in ids:v=mul[v][t]
    return v
states=[X,-X,Y,-Y,Z,-Z]
def permutation(g):
    out=sp.zeros(6)
    for j,B in enumerate(states):
        out[states.index(mm(g,B,g.H)),j]=1
    return out
def adjoint(g):
    return sp.Matrix([[-tr(A,g,B,g.H)/2 for B in (X,Y,Z)] for A in (X,Y,Z)])
G=list(map(permutation,group))
D=list(map(adjoint,group))
rot=[M[1:,1:] for M in D]
def exterior(M):return sp.diag(1,M,M.det())
T=list(map(exterior,rot))
root=sp.eye(6)+sp.ones(6)/6
K=root**2
check('nonabelian',T[1]*T[8]!=T[8]*T[1])
for side in (-1,1):
    freq=Counter()
    for g,h in product(range(16),repeat=2):
        a,b=(g,inv[h]) if side==1 else (inv[h],g)
        m=times(a,b)
        freq[m]+=1
        check('kinetic seam',mm(G[a],root,root,G[b])==K*G[m])
        check('Fock seam',T[a]*T[b]==T[m])
        check('fundamental seam',mm(group[a],group[b])==group[m])
        check('opposite seam',mm(group[inv[b]],group[inv[a]])==group[m].H)
    check('Haar pushforward',freq==Counter({k:16 for k in range(16)}))
# Full trace closure and one-endpoint closure of simultaneous arcs.
def color(p,q):
    l,x,r=p
    L,y,Rr=q
    P=times(l,x,r)
    Qq=times(L,y,Rr)
    A,B=group[P],group[Qq]
    left,right=times(inv[L],l),times(r,inv[Rr])
    merged=times(x,right,inv[y],left)
    idx=list(product(range(2),repeat=2))
    fw=sum(A[i,j]*B[i,j].conjugate() for i,j in idx)
    bw=sum(A.H[i,j]*B.H[i,j].conjugate() for i,j in idx)
    adj=sum(D[P][i,j]*D[Qq][i,j] for i,j in product(range(3),repeat=2))
    check('trace closure',fw.expand()==tr(group[merged]) and bw.expand()==tr(group[inv[merged]]))
    repeated=sum(A[i,j]*A[k,l]*(B[i,j]*B[k,l]).conjugate()
                 for (i,j),(k,l) in product(idx,repeat=2))
    check('two windings',repeated.expand()==tr(group[merged])**2)
    check('coincident colors',(fw*bw*adj).expand()==tr(group[merged])**2*tr(D[merged]))
    a=sp.Matrix([3,4*I])/5
    b=sp.Matrix([4*I,3])/5
    open1=a.H*group[x]*group[r]
    open2=a.H*group[y]*group[Rr]
    start1=group[l]*group[x]*b
    start2=group[L]*group[y]*b
    check('free start',sp.expand(sum(open1[k]*open2[k].conjugate() for k in range(2)))
          ==(a.H*group[times(x,right,inv[y])]*a)[0].expand())
    check('free end',sp.expand(sum(start1[k]*start2[k].conjugate() for k in range(2)))
          ==(b.H*group[times(inv[y],left,x)]*b)[0].expand())
    if p==q:check('unnormalized',fw.expand()==2 and bw.expand()==2 and adj==3)
    return left,right,merged
examples=[(1,8,3),(10,7,14),(9,1,2),(6,11,7),(1,8,2)]

# Two adjoint modes, a nonzero pairing, and unintegrated temporal hops.
c0=sp.Matrix([[0,1],[0,0]])
c=[kron(E,c0),kron(c0,sp.diag(1,-1))]
parity=sp.diag(1,-1,-1,1)
B=[4*E,sp.diag(2,3),sp.Matrix([[3,1],[1,4]]),sp.diag(4,3)]
A=[0*Y,(1+I)*Y,(2-I)*Y,(1-2*I)*Y]
def density(i):
    V=sp.eye(4)-A[i][0,1]*c[0]*c[1]
    return mm(V,B[i].det()*exterior(B[i].inv()),V.H)
F=list(map(density,range(4)))
H=sp.diag(4,2,2,1)
check('slice square root',H**2==F[0])
def op(i,ann,cre):
    return mm(*[c[j] for j in ann],F[i],*[c[j].H for j in cre])
def star(w):return (w[0],w[2][::-1],w[1][::-1])
def integral(words,hops,spin=-1):
    # Pfaffian in the interleaved psi,bar basis. Put all source rows first.
    n=4*len(words)
    M=sp.zeros(n)
    ids=[]
    for t,((i,ann,cre),g) in enumerate(zip(words,hops)):
        ids.extend(4*t+2*j for j in ann)
        ids.extend(4*t+2*j+1 for j in cre)
        for j,k in product(range(2),repeat=2):
            x,y=4*t+2*j,4*t+2*k
            M[x,y]-=A[i][j,k]
            M[x+1,y+1]-=A[i].H[j,k]
            M[x+1,y]-=B[i][j,k]
            M[y,x+1]+=B[i][j,k]
            z=(y+4)%n
            a=rot[g][j,k]*(spin if y+4>=n else 1)
            M[x+1,z]+=a
            M[z,x+1]-=a
    check('skew',M==-M.T)
    rest=tuple(i for i in range(n) if i not in ids)
    ordered=tuple(ids)+rest
    s=(-1)**sum(x>y for j,x in enumerate(ordered) for y in ordered[j+1:])
    @lru_cache(None)
    def pf(v):
        if not v:return sp.Integer(1)
        return sp.expand(sum((-1)**(j-1)*M[v[0],v[j]]*pf(v[1:j]+v[j+1:])
                             for j in range(1,len(v)) if M[v[0],v[j]]!=0))
    return sp.expand(s*pf(rest))
def seam_trace(words,hops,spin):
    return tr(*[f for w,g in zip(words,hops) for f in (op(*w),T[g])],
              parity if spin==1 else sp.eye(4))
def slab_even(p,u,v):
    l,x,r=p
    return mm(T[l],op(*u),T[x],op(*v),T[r])
def slab_left(p,u,indices):
    l,x,r=p
    return mm(H,*[c[j].H for j in indices],T[x],op(*u),T[r])
def slab_right(p,u,indices):
    l,x,r=p
    return mm(T[l],op(*u),T[x],*[c[j] for j in indices],H)
def checktrace(kind,P,Qq,words,hops):
    raw=tr(P,Qq.H)
    check(kind+' Berezin',raw==integral(words,hops))
    check(kind+' transfer',raw==seam_trace(words,hops,-1))
    check(kind+' parity',integral(words,hops,1)==seam_trace(words,hops,1))
    check(kind+' parity norm',tr(P,parity,parity,Qq.H)==raw)
    return int(raw!=0)
def entry(p,q):
    l,x,r=p
    L,y,s=q
    left,right,merged=color(p,q)
    active=[0,0,0]
    labels=[(),(0,),(1,),(0,1)]
    for a,b in list(zip(labels,labels[::-1]))+[((0,),()),((0,1),(1,)),((),())]:
        u,v=(1,a,b),(2,b,())
        U,V=(3,a,b),(1,b,())
        check('adjoint order',op(*u).H==op(*star(u)))
        active[0]+=checktrace('even',slab_even(p,u,v),slab_even(q,U,V),
                              [u,v,star(V),star(U)],[x,right,inv[y],left])
        active[1]+=checktrace('odd left',slab_left(p,u,a),slab_left(q,U,a),
                              [(0,a[::-1],a),u,star(U)],[x,right,inv[y]])
        active[2]+=checktrace('odd right',slab_right(p,u,b),slab_right(q,U,b),
                              [(0,b,b[::-1]),star(U),u],[inv[y],left,x])
    return active
samples=[entry(p,q) for p,q in product(examples,repeat=2)]
for k in range(3):
    check('distinct nonzero histories',any(z[k]>0 for j,z in enumerate(samples)
                                          if j%len(examples)!=j//len(examples)))
# Close a pair of oppositely oriented arcs on the SAME link under
# the sum of squared Hilbert-Schmidt norms. The tangential mark
# acts on a shared gauge slice. Its reflected copy uses that slice.
gauge=mm(sp.diag(1,2,3,1,2,4),K,G[1],sp.diag(4,2,1,2,3,1))
source=mm(H,c[0].H,T[1],op(1,(1,),()))
for side in (1,-1):
    raw=[]
    for g in range(16):
        if side==1:
            M=kron(mm(gauge,G[g],root),mm(source,T[g]))
            V=group[g]
        else:
            M=kron(mm(root,G[g],gauge.H),mm(T[g],source.H))
            V=group[g].H
        raw.append((kron(V,V.conjugate()),M))
    norm=0
    for i,j in product(range(4),repeat=2):
        slab=sum((D0[i,j]*M for D0,M in raw),sp.zeros(24))/16
        norm+=tr(slab,slab.H)
    answer=0
    for g in range(16):
        word=(1, (1,), ())
        val=integral([(0,(0,),(0,)),word,star(word)],[1,g,inv[1]])
        check('shared-slice Pfaffian',val==tr(source,T[g],source.H))
        answer+=tr(group[g])**2*tr(gauge,K,G[g],gauge.H)*val/16
    check('integrated colored closure',norm.expand()==answer.expand()>0)
# Integer sites have even coordinates on this doubled circle.
def fold(N,c,side):
    M=2*N
    return tuple(x if ((x-c)%M<=N)==side else (2*c-x)%M for x in range(M))
for N in range(3,12):
    M=2*N
    for length,direction in product(range(1,3*N+1),(-1,1)):
        # Walk every half-bond and reconstruct the two doubled histories.
        old=Counter((direction*(2*j+1))%M for j in range(length))
        for c in range(1,M,2):
            segments=[]
            doubled=[Counter(),Counter()]
            for j in range(2*length):
                side=int((direction*(2*j+1)-2*c)%(2*M)<M)
                if not segments or side!=segments[-1][0]:segments.append([side,0])
                segments[-1][1]+=1
                center=direction*(2*(j//2)+1)%M
                doubled[side].update([center,(2*c-center)%M])
            for side,C in enumerate(doubled):
                f=fold(N,c,side)
                check('bond ancestors',all(C[x]==2*old[f[x]] for x in range(1,M,2)))
            check('length mean',sum(sum(C.values()) for C in doubled)==4*length)
            for closed in range(1+int(length%N==0)):
                runs=[z.copy() for z in segments]
                if closed and runs[0][0]==runs[-1][0]:runs[0][1]+=runs.pop()[1]
                e=[0,0]
                cycles=[0,0]
                for j,(side,size) in enumerate(runs):
                    ends=0 if closed else int(j==0)+int(j+1==len(runs))
                    e[side]+=2*ends
                    if ends==0:
                        cycles[side]+=1
                        check('full winding',size==N)
                check('endpoint mean',sum(e)==4*(1-closed))
                check('final trace price',all(2*N*cycles[i]<=sum(doubled[i].values())
                                              for i in range(2)))
# Conditional protection on a fine circle. All other old bonds carry
# two unrelated occurrences. Endpoints count as mirror hits.
for N in (5,6,9,10):
    M=2*N
    mirrors=[(c,s,fold(N,c,s)) for c in range(1,M,2) for s in (0,1)]
    for b in (1,2):
        chosen=[tuple((2*i+j)%M for j in range(2*b+1)) for i in (0,N//2)]
        used={x for arc in chosen for x in arc[1::2]}
        old=tuple(int(x in used)+2*int(x not in used) for x in range(M))
        def branches(arcs,weights):
            total=0
            ans=[]
            for c,s,f in mirrors:
                out=[]
                for arc in arcs:
                    if any((x-c)%N==0 for x in arc):continue
                    if f[arc[0]]==arc[0]:
                        out.extend((arc,tuple((2*c-x)%M for x in arc)))
                new=tuple(weights[t] for t in f)
                bonds={x for arc in out for x in arc[1::2]}
                check('protected disjoint',len(bonds)==b*len(out) and all(new[x]==1 for x in bonds))
                total+=len(out)
                ans.append((out,new))
            check('conditional retention',total>=2*N*len(arcs)*(1-Q(2*(b+1),N)))
            return ans
        for arcs,w in branches(chosen,old):branches(arcs,w)
# Exact arc-image law on both coordinate grids. Translation classes
# retain the starting parity and doubled arc width.
for N in (5,6,11,12,19,20,33,40):
    M=2*N
    mirrors=[fold(N,c,s) for c in range(1,M,2) for s in (0,1)]
    def state(seq):
        values=set(seq)
        left=next(x for x in values if (x-1)%M not in values)
        if {(left+j)%M for j in range(len(values))}!=values:raise ArithmeticError
        return left%2,len(values)-1
    hist=Counter(state(f) for f in mirrors)
    trans={}
    for a in range(1,N+1):
        check('image mass',sum(hist.values())==M**a)
        mean=Q(sum(n*w for (s,w),n in hist.items()),2*M**a)
        check('mean arc',mean<=8+Q(32*N,a))
        for parity0 in (0,1):
            locations=sum(n*((w+1+int(s==parity0))//2) for (s,w),n in hist.items())
            check('fixed-point probability',Q(locations,N*M**a)<=(mean+1)/N)
        nxt=Counter()
        for key,n in hist.items():
            s,w=key
            if key not in trans:
                step=Counter(state(f[s:s+w+1]) for f in mirrors)
                avg=Q(sum(j*v for (_,j),v in step.items()),2*M)
                d=Q(w,2)
                check('arc drift',avg<=d-max(d-8,0)**2/(16*N) if d>=8 else avg<=d)
                trans[key]=step
            for j,v in trans[key].items():nxt[j]+=n*v
        hist=nxt
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
