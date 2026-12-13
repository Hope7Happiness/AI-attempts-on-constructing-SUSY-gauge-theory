# Independent technical review of Wilson graph insertions

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18, D01 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(3) for any fixed degree and cube radius per polynomial, with bounded center multiplicity for distinguished insertions only. The common price $e^{\epsilon k}\beta^{-l/4}$ holds even when scalars share bonds with the protected transports. The signed estimate here uses $Z_4$. Changing denominator and summing a propagator expansion require their own bounds.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1f94e0300c8d8b147e2b91fea940b262348929de) `1f94e0300c8d8b147e2b91fea940b262348929de` adds only the first two files to sole parent `bb9266f8fd9d0840944d2f87ed7c26437f685107`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The scalar, straight and shifted-moment proofs match `ce08a3bb55da57838fadb77aa0df11cd6af9d122`, `8b404a343d266089f6e4c6ea94e46aa2565d848e` and `1c3c04887a561cae7a6aac684468a886ec187fbb`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_graph_insertions_dec12.md` | `b3ce691fd1bf511f9e67085982a1081a1cadd4da` |
| `check_wilson_graph_insertions_dec12.py` | `d7c146ce285bcf5a6c7827433786f486f7b6abd2` |
| `wilson_graph_density_dec12.md` | `66b8900755fb43a4064e431083dc75be2421767d` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `wilson_disjoint_marks_dec12.md` | `99336de8646bfbd5227c39e4966e132d30ebef48` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../wilson_signed_magnetic_contact/README.md` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` |

## Pure product

Drop touched $T_i^2$ by positivity, retaining each untouched factor twice or zero times. Odd periods admit the same bound by conditioning on the slice common to both halves and applying Cauchy–Schwarz there and in the remaining integral. Surviving centers lie strictly in opposite interiors, so the multiplicity per center cannot increase. Overlaps of different cubes are allowed. Each face belongs to at most a fixed $M$ copies by the radius and multiplicity assumptions.

The transfer eigenvalue ratio for $\beta/2$ is largest at the trivial label by monotonicity of consecutive Bessel ratios. The substitution $s=2t$ in the radial integral bounds it by $2^{3/2}$. Changing one orientation at a time, with $N^3$ links on a slice and $N$ factors in the thermal trace, gives $(2^{3V/2})^6=2^{9V}$ also for odd $N$. For $t=\beta\sum_f E_f$ on a cube, $1+t\le4M e^{t/(4M)}$. Consequently the squared product on a nonempty leaf costs at most $(4MD'/\beta)^{2l'}2^{9V}$ in pure mean. The bound before the final simplification in (2) is

$$
 \tfrac12\log\mathbb E_{\rm g}\prod_i T_i^2
 \le -\mathbb E l'\log\beta
     +\mathbb E l'\log(4MD')
     +\tfrac92 V\log 2\,\Pr(l'>0).
$$

The original center image estimate gives $\Pr(l'>0)\le C_{D_0}l/V$ and the conditional touch and copy estimates give $3l/4\le\mathbb E l'\le l$. For large $N$ the displayed right side is at most $-(l/2)\log\beta$. The case $l=0$ gives equality.

## Shift and simultaneous color closure

A basis of polynomial restrictions in the fixed cube has uniformly bounded coefficient functionals in the real-link sup norm. A relation vanishing on all real links also vanishes on the continued path, by its vanishing for real shift. Original real prefixes give unit generators throughout the derivative estimate. This bounds the change by $C/\beta$ per polynomial, also for restrictions with reflected complex coefficients. For a distinguished factor combine $1+C/\beta$ with $D\sum_f E_f+C/\beta$ and take $D'\ge\max(D,C)$. Products of these inequalities and pure Cauchy–Schwarz give the scalar terms in (3). The shifted second moment in $Z_1$ units changes by at most $72V/((1+m)N)$ in the log after the square root, absorbed by $C_JVs$. Clipping at $\beta^{-1}$ costs $\beta^{h'/2}$. The angular term obeys $6C\kappa^2-\kappa l_j\le-3\kappa l_j/4$ for $6C\kappa\le1/4$ and $l_j\ge1$.

At the midpoint the sum over each free color contracts the two half matrices. For outgoing arcs this yields $D_l(g)D_l(h)^\dagger=D_l(gh^{-1})$. For incoming arcs the order is $D_l(h)^\dagger D_l(g)=D_l(h^{-1}g)$ with the corresponding choice of retained variables. Reversing traversal inverts the same link. The gauge and Fock transition uses that link as well. All such contractions are made inside the slab integrations, with the scalar product on each half independent of the free color. Fixing $h$ afterwards gives $g=(gh^{-1})h$ or $g=h(h^{-1}g)$. These are orthogonal changes of real quaternion coordinates. Dropping the modulus of the $h$-only factors by their unit bounds leaves at most one linear factor per old elementary crossing occurrence. The auxiliary supremum therefore preserves the class of marks without a new representation dimension. Shared-slice scalars commute with the canonical slice splitting.

## Conditional schedules

The unprotected schedule has $\lceil N/D_1\rceil$ cuts per axis. Its terminal spin is four-antiperiodic, with probability of a nonempty list at most $C_{D_1}(k+h+\Lambda)/V$. The footprint uses every site and bond midpoint in each original cube, even for an expansion chosen after seeing the cut. Empty leaves need no volume bound.

For protection at length $p$ write $D=\max(40,D_1)$ as the schedule integer here. The three transverse runs of $\lfloor N/D\rfloor$ cuts and one longitudinal run of $\lfloor N/(Dp)\rfloor$ cuts give

$$
 \mathbb E B'\ge(1-6/D-4/D)B/4\ge B/8,\qquad
 V\Pr(B'>0)\le C_{D_1}p a_{\rm des}\le C_{D_1}\Lambda.
$$

For zero longitudinal cuts use $1\le Dp/N$. On success (3) applies immediately for the current spin. On failure one applies the unprotected schedule conditional on the current list. Its expected volume charge is at most

$$
 C_{D_1}s\,\mathbb E\!\left[
  \mathbf1_{\{B'=0\}}(k'+h'+\Lambda')\right]
 \le C_{D_1}s\,(Ck+h+\Lambda).
$$

Here the primes denote counts at the end of the protected schedule. No conditioning can raise this upper bound because the indicator is inside the expectation.

With stopped branches padded by identity steps the total number of trials is at most $16N/D_1$ for $N\ge D_1$. Thus first touches have expectation at most $Ck/D_1$. Each produces boundedly many elementary factors, each with subsequent mean offspring at most one. The conditional recut probability $2/N$ bounds expected subsequent recuts by $Ck/D_1^2$. At the final leaf the expected scalar count is at most $k+Ck/D_1$ and expected distinguished count at least $(1-C/D_1)l$. Row and length means persist, with at most eight changes of coherent coordinates. Choose $D_1$ first for the coefficient cost $\epsilon k/3$ and retention $3l/4$, then $N$ for the other $2\epsilon k/3$. The distinguished gain is at least $(3l/8)\log\beta$. In the unit calculation retain the resolution dimension per surviving copy. In the long calculation increase the length threshold to absorb it. The two estimates have the same scalar price, so their geometric mean and Fourier inversion retain it. This includes the unprotected zero coefficient.

## Exact replay

The submitted checker passed 18,892 assertions. My independent checker passed **13,091** assertions. It tests simultaneous opposite fundamental and adjoint colors with repeated scalar marks, pure positive kernels with overlapping local weights and both cut parities, conditional stopped trees with genuine recuts, and the four-axis budgets.

~~~sh
git show 1f94e0300c8d8b147e2b91fea940b262348929de:n1/research/november_majorana_transfer_20261201/check_wilson_graph_insertions_dec12.py | python3 -I -B -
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
# Two simultaneous fundamental occurrences of opposite traversal
# and one adjoint. Evaluate a free color sum before any scalar bound.
coords=lambda A:sp.Matrix([tr(U.H,A)/2 for U in (E,X,Y,Z)])
L=sp.Matrix([1,-2,3,4])/6
Rr=sp.Matrix([4,3,-2,1])/6
c=[coords(U) for U in group]
A=[kron(u,u.conjugate(),d) for u,d in zip(group,D)]
for side in (1,-1):
    for h,H in enumerate(group):
        M=sp.Matrix.hstack(*(coords(mm(T,H) if side==1 else mm(H,T)) for T in (E,X,Y,Z)))
        check('auxiliary isometry',M.T*M==sp.eye(4) and (M.T*L).dot(M.T*L)==L.dot(L))
        occurrences=Counter()
        for g in range(16):
            w=times(g,inv[h]) if side==1 else times(inv[h],g)
            occurrences[w]+=1
            P,Qq=(A[g],A[h].H) if side==1 else (A[h].H,A[g])
            f=L.dot(c[g])**2*Rr.dot(c[g])
            a=Rr.dot(c[h])**2*L.dot(c[h])
            z=(M.T*L).dot(c[w])**2*(M.T*Rr).dot(c[w])
            check('shared marks',f==z and a**2<=1)
            i=(g+7*h)%12
            nz=next(j for j in range(12) if A[w][i,j])
            for j in (nz,(nz+1)%12):
                val=sum(f*P[i,k]*a*Qq[k,j] for k in range(12))
                check('joint color sum',sp.expand(val-z*a*A[w][i,j])==0)
        check('conditional Haar',occurrences==Counter(range(16)))
# One-link pure positive kernel on Q8 at beta=2 log 2.
# Rational floors may be chosen independently of the kernel for this test.
Q8=[E,-E,X,-X,Y,-Y,Z,-Z]
K=sp.Matrix([[4*2**tr(U,V.H) for V in Q8] for U in Q8])
check('positive',all(K[:j,:j].det()>0 for j in range(1,9)))
T=sp.Matrix(8,8,lambda i,j:min(1,(1+1-tr(Q8[i],Q8[j].H)/2)/3))
def slab(r,s):
    # Overlapping adjacent factors, repeated at both centers.
    return sp.Matrix(8,8,lambda i,j:K[i,j]*T[i,j]**(2*r)*T[i,0]**(2*s))
for r,s in product((1,2,4),repeat=2):
    U,V=slab(r,s),slab(s+1,r)
    def bil(X,Y,M):return sp.trace(X*M*Y.T*K)
    for cut in [K,K**2,*[K[:,i]*K[i,:] for i in range(8)]]:
        ab=bil(U,V,cut)
        check('pure product',0<=ab<=bil(K,K,cut) and
              ab**2<=bil(U,U,cut)*bil(V,V,cut))
    check('conditioned slice',bil(U,V,K**2)==
          sum(bil(U,V,K[:,i]*K[i,:]) for i in range(8)))
# Full conditional trees in one direction on a doubled circle.
# Units are half-bonds. Intact cubes have radius one site, two
# repeated linear marks on one of their incident bonds after a hit.
def folded(N,p,t,u):
    d=2*N
    initial=((0,0,2),(1,1),(2,4),tuple(range(1,2*p,2)),(0,))
    def step(state,c,e):
        cubes,marks,rows,bonds,paths=state
        def depth(j):return ((j-c)*e)%d
        def mirror(j):return (2*c-j)%d
        def pair(j,edge):
            y=depth(j)
            if y in (0,N):
                if edge:return [j]
                return [j,j] if e==1 else []
            return [j,mirror(j)] if y<N else []
        nxt=[]; mark=[]; hit=0
        for x in cubes:
            if min(depth(x)%N,(-depth(x))%N)<=2:
                hit+=1
                mark.extend(pair((x+1)%d,True)*2)
            elif depth(x)<N:nxt.extend((x,mirror(x)))
        recut=sum(depth(x) in (0,N) for x in marks)
        for x in marks:mark.extend(pair(x,True))
        kept=[]
        for x in paths:
            if all(0<depth((x+j)%d)<N for j in range(2*p+1)):
                kept.extend((x,mirror((x+2*p)%d)))
        row=[y for x in rows for y in pair(x,False)]
        b=[y for x in bonds for y in pair(x,True)]
        return tuple(tuple(sorted(z)) for z in [nxt,mark,row,b,kept]),hit,recut
    hist=Counter({initial:1});paid=Q(0);recost=Q(0)
    for j in range(t+u):
        new=Counter()
        for z,m in hist.items():
            if j>=t and z[4]:
                # Stop at success, pad this branch with identity operations.
                new[z]+=m*d
                continue
            stats=Counter()
            for c,e in product(range(1,d,2),(-1,1)):
                y,h,r=step(z,c,e)
                new[y]+=m
                for i,li in enumerate(y):stats[i]+=len(li)
                stats[5]+=h;stats[6]+=r
                if max(Counter(y[0]).values(),default=0)>2:raise ArithmeticError
                for x in y[4]:
                    if any(y[3].count((x+2*k+1)%d)!=1 for k in range(p)):raise ArithmeticError
            check('row and length',all(stats[i]==d*len(z[i]) for i in [2,3]))
            check('intact and recut',stats[0]+stats[5]==d*len(z[0]) and
                  stats[5]<=12*len(z[0]) and stats[6]<=4*len(z[1]))
            check('elementary',stats[1]==d*len(z[1])+2*stats[5])
            check('surviving weight',d*len(z[4])>=stats[4]>=
                  (d-4*(p+1))*len(z[4]))
            paid+=Q(m*stats[5],d**(j+1))
            recost+=Q(m*stats[6],d**(j+1))
        hist=new
        check('mass',sum(hist.values())==d**(j+1))
        if j+1==t:
            fall=[Q(sum(m*len(z[i]) for z,m in hist.items() if not z[4]),d**t)
                  for i in range(4)]
    def avg(i,fail=False):
        return Q(sum(m*len(z[i]) for z,m in hist.items() if not fail or not z[4]),d**(t+u))
    check('stopped means',avg(0)+paid==3 and avg(1)==2+2*paid and avg(2)==2 and avg(3)==p)
    check('fall means',avg(0,True)<=fall[0] and avg(2,True)==fall[2]<=2 and avg(3,True)==fall[3]<=p)
    check('retention',avg(4)>=1-Q(2*(p+1)*t,N))
    check('total touches',paid<=Q(18*(t+u),N) and recost<=Q(2*(t+u),N)*(2+2*paid))
for N in (5,6,7,8):
    for p in (1,2):folded(N,p,2,2)
for N in (40,41):
    folded(N,1,N//40,(N+39)//40)
# True four-direction schedules, including the zero-longitudinal case.
for D in [40,64,513]:
    for N in (D,D+1,2*D-1,10*D+1,200*D+7):
        for p in (1,2,10,N//D,N):
            a=N//D; b=N//(D*p); r=(N+D-1)//D
            check('budget',3*a+b+4*r<=8*r and Q(8*r,N)<=Q(16,D))
            check('protection',1-Q(6*a+2*(p+1)*b,N)>=Q(1,2))
            check('endpoint image',(9+Q(32*N,b) if b else N)<=(9+64*D)*p)
            for h in (1,5,17):
                l=Q(3*h,4)
                check('half gain',l/2>=Q(h,4))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
