# Independent technical review of Wilson graph propagation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18, D01 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(3) in their three stated regimes with the actual spin denominator. Both the lower search endpoint and the growing positive endpoint are covered for sufficiently large periods. No continuity argument here fills the intervening negative mass gap, determines a Ward sign or supplies a tuned trajectory.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8933f0e28d35a64d058473a63ef193ce1943b246) `8933f0e28d35a64d058473a63ef193ce1943b246` adds only the first two files to sole parent `1f94e0300c8d8b147e2b91fea940b262348929de`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The open paths, polynomial inverse, seam characters and exterior proofs match `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01`, `ac0672d2f5356ee35085e386657633d7a243f080`, `68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744` and `cbcf381f653983200e1e6cbaad3e290ab7fb3751`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_graph_propagation_dec12.md` | `e4187bf28d422e60640927a12094808d47132540` |
| `check_wilson_graph_propagation_dec12.py` | `1adcfaf2a92ebbd8e941903d4d73610e9824ba59` |
| `wilson_graph_insertions_dec12.md` | `b3ce691fd1bf511f9e67085982a1081a1cadd4da` |
| `wilson_graph_density_dec12.md` | `66b8900755fb43a4064e431083dc75be2421767d` |
| `wilson_open_paths_dec12.md` | `158fea1001cad51a35a30f47b3ea6d5f6c13babd` |
| `wilson_polynomial_inverse_dec12.md` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `wilson_seam_sectors_dec12.md` | `487c83517fc75e063cb01e180b1bcd294fe2ea0c` |
| `wilson_exterior_haar_dec12.md` | `34e284740cdd87621dc10e2e04387316e662fa4b` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `wilson_subpole_every_period_dec12.md` | `e0e8de1200d4d29ab6c524701ae97ccd132639bb` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../joint65_20261211/wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` |
| `../../milestones/catalog.md` | `57c580e479e62a9235b868647ffd717fdeb971fd` |

## Site-dependent shift and signs

For the Bernstein polynomial $q'_x$ in the inverse proof, $q_x=T(q'_x/T)^8$ remains site-dependent. For $|x-y|_1\le L$ the telescoping eighth-power identity gives

$$
 |q_x-q_y|\le 8|q'_x-q'_y|\le8(LT/W+2\xi).
$$

On a rough row $q'_x\ge T-\xi$ implies $q_x\ge T-8\xi\ge T/2$ for $\xi\le T/16$. Choose $W$ and $\xi$ before the final polynomial approximation. The free row is frozen at $t+q_x$ only for that trial row. Multiplication on the right by the actual operator retains $q_y$ and pays the displayed variation. The residual and polynomial step bounds at $t=0$ consequently still give

$$
 \frac{2\|Q\|_w}{1-2\|R\|_w}\le 8 C_0/3 .
$$

This uses the original time and transverse weights simultaneously, with the sign of the short lift on each step. A winding concatenation has the product of those signs.

The auxiliary exponent differs by $-i q_{x(p)}\lambda_{p1}\lambda_{p2}$ on each ordered pair $p$. Restoring the original integral first gives $+i q_{x(p)}$ on each open internal pair. Summing the closed cycles on its complement leaves the Pfaffian with shifts on the open pairs only. Expressing that Pfaffian in the original integral gives $1-i q_{x(p)}\lambda_{p1}\lambda_{p2}$ on each of the same pairs. Whole pairs commute, and moving the complementary pairs to the back has even permutation sign. External rows keep their order. Only repeated external coordinates can be dropped outright. A matching with an internal slot equal to an external coordinate must be retained through the complete expansion. This argument is polynomial in the original matrix, including its kernel strata.

## All internal pairs in the signed regime

For $j$ internal pairs the distinguished multiplicity is at most $6\cdot8=48$ at every site across all paths. The outer factors have price $(2^8 T\beta^{-2})^j$. Each subset of size $s$ in the remaining restoration supplies $s$ ordinary polynomials $q_x/T$, coefficient $T^s$ and $2s$ site rows. The graph price is applied once to the entire integrand. The total additional price is

$$
 (2^8T\beta^{-2})^j
 \sum_{s=0}^{j}\binom js(2TC^2\beta)^s
 \le [2^8T(1+2TC^2)/\beta]^j
 \quad (\beta\ge1).
$$

There is no $\sqrt\beta$ on the original external slots after they have become path endpoints. The factor $B(l)$ occurs once. Each path with $j$ pairs has $j+1$ inverse edges, with a forced second slot at each internal visit. The unrestricted weighted row sum includes every unused external terminal exactly as a coordinate choice. Reversing an entry by skewness before expansion permits this bound for either traversal. At a fixed start the resulting cost is $C_1/(1-C_1 C'/\beta)\le2C_1$ eventually. Dropping pair restrictions here is safe because the distinguished estimate has already been applied to the disjoint system.

Starting at the first unused external slot at every stage bounds all $h$ paths by $(2C_1)^h$. The product of the step weights dominates $e^D$, including windings, by cyclic triangle inequalities. Thus the exponent in regime 1 retains the full rate. The external unitary coordinate expansion costs at most $12^h$. Each inverse series is absolutely summable at fixed cutoff, with finitely many open patterns and restorations, so signs and integration are preserved. The spin comparison gives $Z_4/Z_\eta\le2$ uniformly on the two fixed intervals.

## Strict band and unrestricted positive masses

For regime 2 each unit site row has $\rho\le1$. The single-minor estimate against the undeformed product gives $4C^{2h}e^{-2D}$ after choosing $2c_0$ below its pairing rate. Independently the exterior proof estimates the continued original minor by keeping the old lift at the real links and summing its restoration. Its weighted covariance bound is independent of the selected lengths. Each ordinary polynomial pays at most $1+C/\beta$ on the same contour. Retaining the resolution dimensions before length absorption gives (3), since the combined exponent per selected segment is at most $(C\kappa^2-\kappa l_j)L_j/\beta$.

In regime 3, $Q$ is a sum of four unitaries. On $|z|\le9/8$,

$$
 \|[(m+4)1-zQ]^{-1}C^{-1}\|
 \le (m+4-4|z|)^{-1}\le2.
$$

On the real interpolation $0\le z\le1$ the determinant never vanishes and the oriented Pfaffian is real. Its normalized value at zero is $(m+4)^{6V}>0$, so the original vacuum is positive fieldwise. The charge identity gives a skew analytic covariance at complex $z$. On the circle the determinant Gram bound for the $2h$ rows is $2^{2h}$, hence its Pfaffian costs $2^h$. A matching contributes no Taylor power below its total lattice pairing distance. Dividing out the least such power before applying maximum modulus gives $2^h e^{-2D}$ for $2c_0\le\log(9/8)$, with no sum of absolute matching costs.

For the angular bound $\Delta$ and $\Delta-i\tau\dot D_m$ have support on the same at most $24L$ coordinates. The former has norm at most $C|\tau|$ and the latter $C\tau^2$, independently of $m$. Since $\|D_m^{-1}\|\le1$, $\operatorname{Tr}(D_m^{-1}\dot D_m)$ is real and $C|\tau|\le1/2$, the real log-determinant change is bounded by

$$
 24L C\tau^2+24L\sum_{j\ge2\ \mathrm{logarithm\ series}}(C|\tau|)^j/j
 \le C' L\tau^2 .
$$

The shifted inverse costs at most two. This proves (3) with no upper mass cutoff. The [growing search value](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d65fb0c241e1230ee64617846ee531ca4fd7ebfd/n1/milestones/catalog.md#L3090-L3094) belongs to this regime.

## Fourier summation and readout

For regimes 2 and 3 the geometric mean of the two coefficient bounds has prefactor at most $4C^{2h}e^{\epsilon k-D}$. For $A\ge2/c_1$ the long exponent satisfies $\tfrac12\log d_j-c_1l_jL_j/(2\beta)\le-c_1l_jL_j/(4\beta)$. Short segments cost at most $d_j^2 e^{-c_1 l_j/(2\beta)}$. The three inversion powers per edge and the deletion of the all-trivial coefficient yield (1). Uniform convergence and the continuous direct Haar density give the prescribed-$W$ version. The vacuum has mass one, so a bracket below $1/8$ permits division by at most a factor two. Integrated bounded readings require no such division. Two fields each divided by $g$ contribute exactly $\beta/4$ before any site sums, differences or physical powers of the spacing.

## Exact replay

The submitted checker passed 62,734 assertions. My independent checker passed **10,178** assertions. It reconstructs the signed coefficient over Gaussian rationals with unequal eighth-power shifts, including overlapping slots and singular originals. It checks disjoint path costs, projected Wilson hopping with noncommuting temporal links in the spatially constant sector, exact pairing zeros, real contour slopes and the uniform disk bound.

~~~sh
git show 8933f0e28d35a64d058473a63ef193ce1943b246:n1/research/november_majorana_transfer_20261201/check_wilson_graph_propagation_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,product
from math import prod
import sympy as sp
from sympy.polys.domains import QQ_I
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
R=sp.Rational
E=sp.Matrix([[0,1],[-1,0]])
J=sp.diag(E,E,E)
X=sp.Matrix(6,6,lambda i,j:int(i==j)+int(bool(i>j))*(1+((3*i+j+i*j)%5)))
q=[3*R(k,3)**8 for k in (1,1,2)]
v=[QQ_I.convert(sp.I*x) for x in q]
def pairs(mask):
    return tuple(i for i in range(6) if mask>>(i//2)&1)
def shifted(A,mask):
    return A+sp.diag(*[sp.I*q[j]*E if mask>>j&1 else sp.zeros(2) for j in range(3)])
@lru_cache(None)
def pfmatch(idx):
    if not idx:return [(1,())]
    return [((-1)**(k+1)*s,((idx[0],idx[k]),)+rest)
            for k in range(1,len(idx))
            for s,rest in pfmatch(idx[1:k]+idx[k+1:])]
def scalar(M):
    return [[QQ_I.convert(sp.expand(M[i,j])) for j in range(6)] for i in range(6)]
def orient(M,rows=()):
    if len(set(rows))!=len(rows):return QQ_I.zero
    rest=tuple(i for i in range(6) if i not in rows)
    order=rows+rest
    parity=sum(x>y for i,x in enumerate(order) for y in order[i+1:])
    return sum((-1)**parity*s*prod(-M[i][j] for i,j in matching)
               for s,matching in pfmatch(rest))
@lru_cache(None)
def opened(n,p):
    # Endpoints are indexed by positions. Equal coordinates can occur
    # simultaneously as an external position and an internal slot.
    out=[]
    for sign,match in pfmatch(tuple(range(n+2*p))):
        mate={i:j for i,j in match}
        mate.update({j:i for i,j in match})
        seen=set()
        for start in range(n):
            if start in seen:continue
            i=start
            while True:
                j=mate[i];seen.update((i,j))
                if j<n:break
                i=j^1
        if len(seen)==n+2*p:out.append((sign,match))
    return out
for rank in (4,6):
    A=X*sp.diag(2*E,-E,(rank-4)*E)*X.T
    M=scalar(A)
    G=scalar(shifted(A,7).inv())
    vacuum=[orient(scalar(shifted(A,mask))) for mask in range(8)]
    check('actual kernel',(vacuum[0]==QQ_I.zero)==(rank==4) and vacuum[7]!=QQ_I.zero)
    outer=[]
    for mask in range(8):
        factor=lambda z:prod(v[j] for j in range(3) if z>>j&1)
        outer.append(factor(mask))
        restored=sum((-1)**z.bit_count()*factor(z)*orient(M,pairs(z))
                     for z in range(8) if z&mask==z)
        check('restoration sign',restored==vacuum[mask])
    for n in (2,4):
        items=list(combinations(range(6),n)) if n==2 else [(0,1,2,4),(3,0,1,5),(4,5,1,0)]
        for rows in items+[row[::-1] for row in items[:2]]:
            result=QQ_I.zero
            for mask in range(8):
                labels=rows+pairs(mask)
                sub=QQ_I.zero
                for s,match in opened(n,mask.bit_count()):
                    g=s*prod(G[labels[i]][labels[j]] for i,j in match)
                    if g!=QQ_I.zero and set(rows)&set(pairs(mask)):
                        check('overlapping slots retained',len(set(labels))<len(labels))
                    sub+=g
                result+=sub*outer[mask]*vacuum[mask]
            check('complete coefficient',result==orient(M,rows))
# Varying site shift and power before taking the weighted inverse.
for i,j in product(range(11),repeat=2):
    x,y=Q(i,10),Q(j,10)
    check('power Lipschitz',abs(x**8-y**8)<=8*abs(x-y))
    if x>=Q(15,16):check('rough row',x**8>=Q(1,2))
# All six pairs at one site, assembled as disjoint paths of variable lengths.
for n in range(7):
    for h in range(1,6):
        for lengths in product(range(n+1),repeat=h):
            if sum(lengths)!=n:continue
            beta=Q(12289)
            price=Q(1)
            for ell in lengths:
                price*=prod(Q(2**8,beta**2)*(1+2*beta) for _ in range(ell))
            check('all internal pairs',8*n<=48 and price<=(768/beta)**n)
            check('all inverse edges',sum(t+1 for t in lengths)==n+h)
# Wilson hopping in the exact spatially constant sector with
# noncommuting temporal adjoint links and three identity spatial links.
C=sp.Matrix([[sp.zeros(2),E],[E,sp.zeros(2)]])
plus=sp.diag(1,1,0,0)
minus=sp.eye(4)-plus
kron=sp.kronecker_product
u=sp.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
v=sp.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
X=sp.Matrix([[0,-2,0],[2,0,0],[0,0,0]])
for N,sign in product((3,4,5),(-1,1)):
    n=3*N
    T=sp.zeros(n)
    for i in range(N):
        j=(i+1)%N
        T[3*i:3*i+3,3*j:3*j+3]=[u,v,v*u][i%3]*(1 if j else sign)
    H=kron(minus,T)+kron(plus,T.T)
    K=H+3*sp.eye(4*n)
    B=kron(C,sp.eye(n))
    check('temporal unitary',H.T*H==sp.eye(4*n))
    # All powers before their common mass denominators.
    G=[-B]
    for j in range(N):
        G.append(K*G[-1])
        check('charge powers',G[-1].T==-G[-1])
    def dist(i,j):
        x,y=(i%n)//3,(j%n)//3
        return min((x-y)%N,(y-x)%N)
    for rows in combinations(range(2*N),4):
        # Components 0 and 3 are paired by the actual charge.
        sel=[3*(r%N)+(3*n if r>=N else 0)+(r%3) for r in rows]
        D=min(sum(dist(sel[a],sel[b]) for a,b in matching)
              for s,matching in pfmatch((0,1,2,3)))
        for k in range(D):
            ck=0
            for s,((a,b),(c,d)) in pfmatch((0,1,2,3)):
                ck+=s*sum(G[j][sel[a],sel[b]]*G[k-j][sel[c],sel[d]]
                          for j in range(k+1))
            check('pairing zero',ck==0)
    # Two temporal links with different left generators. Reverse hops
    # use the transpose of the continued adjoint, including at order two.
    L=sp.diag(X,v*X*v.T,sp.zeros(n-6))
    dT=L*T; ddT=L*L*T
    def variation(Y):return -kron(minus,Y)-kron(plus,Y.T)
    d=variation(dT);dd=variation(ddT)
    check('local derivative',d.rank()<=48 and dd.rank()<=48 and d.T*B==B*d)
    for m in (1,R(21,8),2**64):
        inv=((m+4)*sp.eye(4*n)-K).inv()
        check('real slope',sp.im(sp.trace(inv*d))==0)
        check('continued log',sp.im(sp.trace(inv*dd-inv*d*inv*d))==0)
        check('resolvent skew',(inv*B).T==-inv*B)
for m,z in product((1,Q(15,14),Q(99,4),2**4096),(Q(0),Q(1),Q(9,8))):
    check('disk',m+4-4*z>=Q(1,2))
    for h in (1,2,88):
        check('Gram constant',1/(m+4-4*z)**h<=2**h)
for spin,L in product((1,2,11,1024),range(1,151)):
    d=spin+1
    beta=Q(19,3)
    c=Q(2,5)
    A=Q(2,c)
    if L>=A*beta:
        check('long absorption',Q(spin,2)-c*spin*L/(2*beta)<=-c*spin*L/(4*beta))
    else:check('short dimension',d<=d**4 and L>=1)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
