# Independent AI technical review of the projected residual and low singular-value count

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7) at the corrected revision for sufficiently large $N$ under the two stated pure gauge laws. This includes $s=0$, both signs, arbitrary field-dependent orthogonal projections of the indicated ranks, and all complex slots in the kernel. Integrating against an oriented Majorana coefficient requires separate work.

## Immutable inputs and correction

[Corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4c2e1fa2ab6ae98d240138b217c1178c38273a70) `4c2e1fa2ab6ae98d240138b217c1178c38273a70` has sole parent `a1d9e82767bebb47bb280feffa14842bd0f00173`. That submission added the proof and checker to `6e5b6762b4bffa3de8b90c625bcbe481766b7842`. The strip proof is unchanged. The last six files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `check_joint_projected_residual_dec12.py` | `4ce26f080f3316691f9ba479ad897eccd88891ca` |
| `joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |

The earlier proof blob `c6d54a14f0d65c023881c14bc6c3191885eabfdd` said all integer Wilson sides without explicitly carrying over $\beta\ge1$. Read literally, $N=4$, $\beta=1/8$, $v=q=2$, $s=0$ give zero on the left of the third line of (5) and $C_B\sqrt V\,\beta^{-5/6}(1-\log 8)<0$ on the right. I reported this issue. The correction adds $N\ge4$, $\beta\ge1$, sufficiently large $N$ and both Wilson parities. It changes no other argument or checker. The example concerns the auxiliary estimate, with no obstruction to the count itself.

## One gauge event

Apply (4) of the strip law at each integer $0\le h\le4\beta$. Multiplying the Markov bound by $32j^2/\beta$ gives

$$
 \frac j\beta H_h
 \le \frac{32j^2}{\beta}\left[
 C\frac VN(1+\log\beta)+C\frac Vj e^{-h/8}
 +(B+2)Vq^2\right].
$$

The first term in brackets is bounded by $CVq^2$ since $\beta/\log N$ is in a compact positive interval. The logarithm of $CN(1+\beta)$, even with another factor $N$ for seam choices, is smaller than $Vq^2$ eventually. The earlier strip event can be required at allowance $B+1$ as well. The total exceptional probability is at most $e^{-BVq^2}$. Rounding down costs at most $e^{1/8}$ and preserves equality at a measured threshold. Larger thresholds give the empty set since $X_j\le4\beta/j$. Mass, spectral parameter and projection require no union.

At fixed displacement the centered runs and the appended step are unaffected by translating the root. For $d\le N/3$ the appended step stays inside the unique centered choices for large $N$. Moving it through each later run gives a translated strip of length at most $r$. Reverse runs give the same chords at shifted bases. For fundamental eigenangles $\pm\theta$ the squared adjoint Hilbert–Schmidt chord is $8\sin^2\theta\le8|1-U|^2$. There are at most $24$ strips for the eight hops together. Summing small pieces pointwise and applying Cauchy–Schwarz to the large pieces yields (3) from (2). Using $h=0$ in (2) gives the full squared bound.

## Free thermal signs and column transport

For Wilson the squared free singular value is at least $m^2+4(1+m)|p|^2/\pi^2$ in the principal cube. For the half overlap the free squared singular value is at least $1/2$ when the Wilson numerator is nonnegative, and otherwise at least half the sum of $1-\cos p_i$ over axes. The massive overlap value is bounded below by its massless value. Thus both squared symbols dominate $c|p|^2$ uniformly on their mass intervals. Temporal antiperiodicity gives $|p|\ge\pi/N$ at every sample on either parity.

At $s=0$ one may smoothly remove the ball through radius $\pi/(2N)$ with the cutoff restored at $\pi/N$. This leaves every thermal sample intact and permits a final smooth shell at radius $1/N$. At nonzero $s$ the innermost scale is bounded above and below by constant multiples of $\max(1/N,|s|)$. The resolvent difference is exactly

$$
 G_{{\rm f},s}-G_{{\rm f},-s}=2is(A_{\rm f}^2+s^2)^{-1}.
$$

On a momentum piece of scale $h'$ the ordinary and difference bounds after $l$ summation-by-parts steps are $C_l(h')^3(1+h'd)^{-l}$ and $C_l|s|(h')^2(1+h'd)^{-l}$. Indeed the difference costs one additional resolvent and the factor $2|s|$. Grid differences supply $N^{-l}$ against the spatial multiplier bounded below by $(cd/N)^l$ for $d>0$. The direct sum handles $d=0$. Splitting the geometric sums at $1/r$ with $l>k+3$ gives $C_k r^{-3}(1+|s|r)^{-k}$ and $C_k |s|r^{-2}(1+|s|r)^{-k}$. The triangle bound on the two signs supplies the minimum in (4).

In the column frame, multiplication by $\chi$ preserves the source at $y$. Expanding $L_s$ leaves only the free commutator and the changed operator times $\chi G_{{\rm f},s}$. Thus their difference uses precisely $G_{{\rm f},s}-G_{{\rm f},-s}$ and no additional term in $s$. The commutator costs $CN^{-4}$ per block at distances between $N/20$ and $N/4$ from the cutoff slope and the free bound, plus exponentially small tails. Squaring and summing costs $CVN^4N^{-8}=C$.

The Wilson difference has one changed hop. For overlap the Wilson gap $H^2\ge1/2$ on the original support and the bounded stencil yield fixed exponential contour bounds by the weighted conjugation in the transported proof. The resolvent identity inserts one changed hop between two such kernels. The spin seam is common. Ratios of the radial majorants cost at most powers of one plus the shift distance, also for $\min(1,|s|r)$ when $s\ne0$. At zero the difference vanishes identically. The powers are absorbed by lowering the exponential decay constant. This gives (6), retaining the cutoff to suppress $r>N/4$. Reaching $d(z,y)>N/3$ at $r\le N/4$ also requires a distance of order $N$.

## Projected shells

Column-dependent unitary frame changes preserve block norms. Schur estimates and unprojected Hilbert–Schmidt bounds can therefore be made in those norms before the arbitrary projection acts in the original matrix space. No global commutation with the frames is used.

There are at most $CR^4$ shell displacements. For $K_s$ this yields operator cost $CR$ and squared Hilbert–Schmidt cost $CV/R^2$. Projection gives the smaller of the full cost and $\sqrt V v^2$ times the operator cost. Summing $\min(v^2R,1/R)$ over powers of two costs at most $4v$, including $v>1$.

For the residual at $R\le\beta$, the first bound in (3) contributes at most $CR^{-3}\sqrt{Rh/\beta}$ per block after exponential convolution, hence $CR^{3/2}\sqrt{h/\beta}$ in operator norm. The second bound, after squaring by weighted Cauchy–Schwarz and summing at fixed displacements, costs at most

$$
 C_B V R^{4-6}\left[\frac R\beta e^{-h/8}+\frac{R^2}{\beta^{5/3}}\right]
$$

in squared Hilbert–Schmidt norm. The extra powers from $z-x$ are exponentially summable. The proportional split is valid for matrix blocks by homogeneity. When $x=vR<1$ and $h=1+16\log(1/x)$,

$$
 e^{-h/16}=e^{-1/16}x,\qquad
 x^2 h\le16x-15x^2\le64/15 .
$$

The projected first term thus costs at most $C\sqrt{V/\beta}\,R^{-1/2}x$, just as the first term from the squared estimate after taking its square root. For $x\ge1$ the full bound gives (7) directly. The difference gains $\min(1,|s|R)$ on both parts. The product of minima is at most $\min(1,\min(v,|s|)R)$. Summing $R^{-1/2}\min(1,vR)$ over the dyadic radii on either side of $1/v$ gives at most $2\sqrt v/(1-2^{-1/2})$. Replacing $v$ by $\min(v,|s|)$ yields the required sign gain, with zero sum at $s=0$.

The remaining squared-shell term contributes $C_B\sqrt V\,\beta^{-5/6}(1+\log\beta)$ after summation. The distant shells $R>\beta$ cost $C\sqrt V/\beta$ by bounded hops. This and the commutator fit the additive error. For the individual residual the ratio of the additive error to $\sqrt{Vv/\beta}$ is bounded by $C_B\beta^{-1/6}(1+\log\beta)$ because $v\ge q$. This proves (5) without a logarithm multiplying its second line.

## Count

Since $A^2=D_m^*D_m$, the specified $P$ commutes with $A$ and $\|PAK_0\|_{\rm HS}=\|PAP K_0\|_{\rm HS}\le t\|P K_0\|_{\rm HS}$. At rank $k_0\ge Vq^4$, $q\le v=(k_0/V)^{1/4}\le12^{1/4}$. Apply (5) to $P=PAK_0-PL_0$ and divide by $\sqrt V$. If $v>2Ct$ then $v^2/2\le C_B\sqrt{v/\beta}$ and $v^4\le(4C_B^2)^{4/3}q^4$. Otherwise $v^4\le16C^4t^4$. Lower ranks already satisfy (1). At $t=0$ the identity reduces to $PL_0=-P$, with no interacting inverse.

## Exact replay

The unchanged submitted checker reported 27,015 counted tests. My three independent scripts passed **52,436** assertions, respectively 2,043, 38,563 and 11,830. Run the commands from a checkout containing the correction.

The first script uses two spin components on a thermal circle with opposite shift directions, testing the zero spatial momentum Wilson and half-overlap formulas. A color sign holonomy cancels the temporal spin sign on one component. The additional diagonal perturbation tests a changed interior block. These finite chain tests check both resolvent signs, the column identity, arbitrary compression and exact zero modes. The second uses both even and odd dyadic exponents and rational rank and sign scales, including zero shift. The last uses the eight quaternion units to test translated strip bases and ordered swaps, including opposite steps and torus seams.

~~~sh
git show 4c2e1fa2ab6ae98d240138b217c1178c38273a70:n1/research/joint65_20261211/check_joint_projected_residual_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as Q, diag, eye, zeros, I
from math import prod
def sq(X):return sum(v*v for v in X)
def block(D):
    Z=zeros(D.rows)
    return Z.row_join(D.T).col_join(D.row_join(Z))
cnt=0
for n in (6,7,11):
    E=eye(2*n)
    T=zeros(n)
    for i in range(n): T[i,(i+1)%n]=1 if i<n-1 else -1
    u=[-1 if i==2 else 1 for i in range(n)]
    U=diag(*u)*T
    assert T**n==-eye(n) and U**n==eye(n)
    cnt+=1
    def offset(x,y):return ((x-y+n//2)%n)-n//2
    def path(x,y):
        k=offset(x,y)
        return prod(u[j%n] for j in range(y+min(0,k),y+max(0,k)))
    W=Matrix(2*n,2*n,lambda i,j:path(int(i),int(j)))
    C=Matrix(2*n,2*n,lambda i,j:max(0,min(1,2-Q(10,n)*abs(offset(i,j)))))
    mask=W.multiply_elementwise(C)
    v=Matrix([(-1)**i*(i+1) for i in range(2*n)])
    P=v*v.T/v.dot(v)
    cases=[(Q(1,4),1,0),(1,1,0),(1,1,2),(Q(1,2),Q(1,2),0),
           (Q(3,4),Q(1,4),0),(1,0,0)]
    for a,b,d in cases:
        F=block(a*eye(n)-b*T)
        A=block(a*eye(n)-b*U+d*eye(n)[:,0]*eye(n)[0,:])
        assert F.det()!=0 and 2*n-A.rank()==2*int(a==b and d==0)
        cnt+=1
        for s in (0,Q(1,37),Q(2,3),1):
            R=(F**2+s*s*E).inv()
            h=F*R
            g=s*R
            K=mask.multiply_elementwise(h)
            M=mask.multiply_elementwise(g)
            L=A*K+s*M-E
            B=A*M-s*K
            for sign in (-1,1):
                assert ((F-sign*I*s*E)*(h+sign*I*g)).expand()==E
                assert ((A-sign*I*s*E)*(K+sign*I*M)-E).expand()==L+sign*I*B
                cnt+=2
            for j in range(n):
                w=diag(*W[:,j])
                c=diag(*C[:,j])
                H=F*c-c*F+(w*A*w-F)*c
                assert w*L[:,[j,n+j]]==H*h[:,[j,n+j]]
                assert w*B[:,[j,n+j]]==H*g[:,[j,n+j]]
                cnt+=2
            for X in (L,B,K,M):
                assert sq(P*X)<=sq(X)
                assert sq(P*X)<=max(sum(map(abs,t)) for t in X.tolist())*max(
                                  sum(map(abs,t)) for t in X.T.tolist())
                cnt+=2
            if a==b and d==0 and s==0:
                Q0=Matrix.hstack(*A.nullspace())
                Z=Q0*(Q0.T*Q0).inv()*Q0.T
                assert Z*L==-Z and sq(Z*L)==2 and B==zeros(2*n)
                cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
cnt=0
for b in (1,2,3,5,7,11,13):
    beta=b**6
    for k in range(1,2*b+1):
        v=F(k,b)**2
        free=0
        stored=[]
        for j in range(40):
            R=2**j
            x=v*R
            free+=min(v*v*R,F(1,R))
            if x<1:
                h=1+16*(1/x-1)
                assert x**2*h<=F(64,15)
                assert v**4*R**3*h<=F(64,15)*x*x/R
                cnt+=2
            weight=F(1,2**(j//2))*(F(3,4) if j%2 else 1)
            assert 1<=R*weight**2<=F(9,8)
            cnt+=1
            stored.append((R,weight))
        assert free<=4*v
        cnt+=1
        for i in range(0,b+1):
            s=F(i,b)**2
            total=0
            for R,w in stored:
                t=min(1,v*R)*min(1,s*R)
                assert t<=min(1,min(v,s)*R)
                total+=w*t
                cnt+=1
            assert total<=8*F(min(k,i),b)
            cnt+=1
        for t in [0,F(1,3),v/2,2*v,1]:
            for c in [F(1,4),1,2]:
                if v*v<=t*v or (v*v-t*v)**2<=c*c*v/beta:
                    assert (v<=2*t or v**3<=4*c*c/beta)
                    cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from random import Random
from fractions import Fraction as F
from functools import lru_cache
rng=Random(150523)
def mul(x,y):
    table=((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
    return table[abs(x)-1][abs(y)-1]*(1 if x*y>0 else -1)
def inv(x):return x if abs(x)==1 else -x
def chord(x):return 0 if x==1 else 4 if x==-1 else 2
def move(y,mu):
    return tuple((a+(1 if mu>0 else -1)*int(i==abs(mu)))%n
                 for i,a in enumerate(y,1))
@lru_cache(None)
def bond(n,y,i):return rng.choice((1,-1,2,-2,3,-3,4,-4))
def tr(y,word):
    a=1
    for mu in word:
        z=move(y,mu)
        a=mul(a,bond(n,y,mu) if mu>0 else inv(bond(n,z,-mu)))
        y=z
    return a,y
def seg(a,i):
    return [i if a[i-1]>=0 else -i]*abs(a[i-1])
def tree(a):return sum([seg(a,i) for i in range(1,5)],[])
cnt=0
for n in [11,12]:
    for _ in range(40):
        a=[0]*4
        for k in range(n//3):a[rng.randrange(4)]+=rng.choice([-1,1])
        r=1+sum(map(abs,a))
        for step in (1,-1,2,-2,3,-3,4,-4):
            i=abs(step)
            c=a[:]
            c[i-1]+=1 if step>0 else -1
            offsets=set()
            for y in [(0,)*4,(n-1,)*4,tuple(rng.randrange(n) for _ in range(4))]:
                old=tree(a)+[step]
                z,end=tr(y,old)
                strips=[]
                for j in range(4,i,-1):
                    run=seg(a,j)
                    if not run:continue
                    p=old.index(step,len(old)-1-sum(abs(a[k-1]) for k in range(j+1,5)))
                    new=old[:p-len(run)]+[step]+run+old[p+1:]
                    w=tr(y,old[:p-len(run)])[1]
                    for mu in run+[step]:
                        if mu<0:w=move(w,mu)
                    loop=[i]+[j]*len(run)+[-i]+[-j]*len(run)
                    d=chord(tr(w,loop)[0])
                    assert d==chord(mul(tr(y,old)[0],inv(tr(y,new)[0])))
                    cnt+=1
                    strips.append((d,len(run),tuple((s-t)%n for s,t in zip(w,y))))
                    old=new
                assert tr(y,old)==tr(y,tree(c)) and end==tr(y,old)[1]
                cnt+=1
                offsets.add(tuple(x[2] for x in strips))
                d=chord(mul(z,inv(tr(y,old)[0])))
                for h in (1,7,14,28):
                    tail=sum(x for x,k,w in strips if 7*x>=h*k)
                    assert d<=3*(3*F(r*h,7)+tail)
                    cnt+=1
            assert len(offsets)==1
            cnt+=1
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
