# Independent technical review of the spatial Wilson slice

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(10). The probability and conditional law in (1) use an antiperiodic normal direction. For a periodic normal, (10) transfers the stated test and event bounds on the compact mass range separated from zero. It gives no positivity claim for that signed marginal.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d) `9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d` has sole parent `1c3c04887a561cae7a6aac684468a886ec187fbb`. Input main `75505b985dff51c164909d695e35051282bc64b1`. Only the first two files were added. The many-line theorem is unchanged from the parent. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_slice_haar_dec12.md` | `55875b3c12b6c6b2f09e6388fb85511b5d180906` |
| `check_wilson_slice_haar_dec12.py` | `3f739e77f01f85d1981f455c484d5c8050a355e3` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../overlap_adjoint_20261205/full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |

## Packing and the signed high coefficients

Within a list the distinct segments on one fine line occupy disjoint intervals of length $b$ even for $n=2$. Distinct parallel lines are separated by at least $b\ge2$ in the transverse torus. Collinear links sharing a vertex are allowed. Across translates, a common link or plaquette requires equal longitudinal coordinates of some two fine links and transverse displacement zero or one signed transverse step. The number of forbidden differences is at most $5(2b-1)\min(a^2,n^3)$. Greedy selection thus gives $p\ge N^3/(10bd)$. The selected times have cyclic gaps two and $2+r$ across the seam. Each chosen spatial link is incident to temporal faces with lower times $2j-1,2j$, so the times prevent every temporal collision. Hence $D=ph\ge V/(30bd)$.

Successive Haar averages of a test in $[0,1]$ stay in $[0,1]$. Each difference has modulus at most one and zero integral over its designated word at fixed other arguments. Expanding $k$ chosen copies uses only $a^k$ terms. All other words and every transverse argument are independent of the selected links as functions on that fiber. The preceding signed theorem therefore applies to $q=k,L=b$ with denominator $Z_\eta$ and gives (4).

## Full-space trace

The Wilson multiplier $B$ includes the canonical Fock density and the spatial gauge weight. For $m>-1$ its one-particle spatial matrix has lower bound $1+m$. The kinetic convolution $K$ is positive trace class. Both commute with the gauge representation. Retaining each temporal link until its own integration inserts $\mathcal P_{\rm G}$ independently after every $K$. A spatial multiplier commutes with $B^{1/2}$ and may fail to commute with $\mathcal P_{\rm G}$. Cyclically splitting each $B$ therefore gives the transfer $T'$ in (5) on the full Hilbert space, with one projection per transition. For a nonnegative multiplier $F$,

$$
 \operatorname{Tr}[(T')^N F]=\operatorname{Tr}[F^{1/2}(T')^N F^{1/2}]\ge0.
$$

The trace defines a countably additive slice probability after division by $Z_\eta$ by normality. Translated spin seams are restored by site signs on twelve variables per site. Every translated $G_x$ therefore has expectation $\mathbb E_\rho G$. The cyclic word in (5) has precisely $h$ multipliers with $h-1$ gaps of length two and one of length $2+r$. This checks the odd-period case without changing the period.

At $z=iy$ each factor has modulus at most $\sqrt{1+y^2}$. Schatten Hölder with $N$ exponents equal to $N$ contributes $\|T'\|_N^N=Z_\eta$, giving (6). At real $|z|\le1/2$, $T'MT'$ is positive. Applying convexity of the $h$th power to each eigenvector of $T'$ with positive eigenvalue $\lambda_i$ yields

$$
 \lambda_i^r\langle\psi_i,(T'MT')^h\psi_i\rangle
 \ge \lambda_i^{2h+r}\langle\psi_i,M\psi_i\rangle^h .
$$

The zero modes drop out even if $r=0$, as $h\ge1$. Logarithmic Jensen in each vector and exponential Jensen in the normalized mixture give the middle inequality of (7). The derivative of $\log(1+t)-t+t^2$ is $t(1+2t)/(1+t)$, giving the last inequality. No joint spacetime probability has entered.

## Interpolation

The rounding term satisfies $D^{-1}\le30bd/V\le30d\beta^{-1/220}$ eventually. The pressure part divided by $D$ is bounded by $(60 C_1/c_1)d\beta^{-1/220}$. This gives (8), including the trivial branch $l\ge D/4$. In the other branch $k>l$ gives

$$
 C_1Vs\le c_1kb/(2\beta),\qquad
 k\log(eDa/k)\le c_1kb/(4\beta).
$$

Thus the entire tail on the unit disk costs at most $1/(e^{c_1b/(4\beta)}-1)\le1$. At $\epsilon=\sqrt{l/D}$ the imaginary interval bound is $e^{l/2}+1$. Chebyshev orthogonality applies to complex coefficients, and the recurrence implies $|T_j(\pm i)|\le3^j$. Evaluating at the two imaginary arguments therefore gives

$$
 |Q(\pm\epsilon)|\le1+(e^{l/2}+1)(3^{l+1}-1)\le e^{4l}.
$$

Choosing the sign in (7) proves $|\mathbb E_\rho G|\le5\sqrt{l/D}$. Taking square roots in (8) yields (1), with the exponential constant allowed to decrease to $c_1/8$.

## Conditional distance and periodic normal

For a fixed transverse configuration the signed difference of the conditional probability and Haar has total mass zero. Complements convert its absolute event supremum to a positive supremum. On the compact metric product group a countable generating algebra approximates every Borel set in the sum of the two probabilities. For any positive tolerance one may select the first algebra element achieving that tolerance. Its index is measurable in the transverse configuration. Integrating this test and taking the tolerance to zero yields the stated equality of joint and mean conditional distances. Successive projections to the surviving directions and adjoining independent Haar variables give the three-term bound (2). Full ordered winds are measurable functions of the tested edges, so pushing forward preserves the upper bound.

With a periodic normal the coherent trace inserts parity $\Pi$, which commutes with all transfer factors. The positive operator $(1-\Pi)(T')^N$ has trace $Z_{\eta'}-Z_1$. Consequently the variation norm between the normalized signed and ordinary restrictions is at most $2(Z_{\eta'}/Z_1-1)$. If $a=|\log(1+m)|-\delta$ in the spin theorem, then $Z_1/Z_4\ge1-CVe^{-aN}$ and $Z_{\eta'}\le Z_4$. This bounds (10) by $2CVe^{-aN}/(1-CVe^{-aN})$, uniformly on the specified range. The event and centered test comparisons require only bounded multipliers.

## Exact replay

The submitted checker passed 52,956 tests. My independent checker passed **6,689** assertions. It enumerates actual incident faces, checks a positive projected transfer with negative three-slice history weights and gauge-dependent multipliers, and detects the error from retaining only one Gauss projection. It also verifies rational enclosures of the Jensen bound, polynomial extrapolation, high coefficients and conditional variation on finite products.

~~~sh
git show 9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d:n1/research/november_majorana_transfer_20261201/check_wilson_slice_haar_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod, comb
from random import Random
import sympy as sp
count=Counter()
def check(tag,condition):
    if not condition:raise AssertionError(tag)
    count[tag]+=1
rng=Random(923040)
# Enumerate incident faces by their direction pair and lower corner.
# Time is handled separately after checking all spatial incidences.
def packing(n,b,mu,edges):
    N=n*b
    a=len(edges)
    d=min(a*a,n**3)
    h=N//2
    def along(v,j,k):
        w=list(v)
        w[j]=(w[j]+k)%N
        return tuple(w)
    shape=[along(tuple(b*x for x in v),mu,j) for v in edges for j in range(b)]
    def faces(u):
        for site in shape:
            x=tuple((s+t)%N for s,t in zip(site,u))
            for nu in range(3):
                if nu!=mu:
                    yield nu,x
                    yield nu,along(x,nu,-1)
    first=set(faces((0,0,0)))
    check('within one list',len(first)==4*a*b)
    used=set()
    p=0
    forbidden=0
    for u in product(range(N),repeat=3):
        if any(t in first for t in faces(u)):forbidden+=1
        if any(t in used for t in faces(u)):continue
        p+=1
        used.update(faces(u))
    check('actual forbidden shifts',forbidden<=10*b*d)
    check('greedy incidence',p*forbidden>=N**3 and len(used)==4*a*b*p)
    # Each selected spatial link is incident to the two temporal faces
    # starting at times t and t-1. A collision there needs equal link origins.
    times=[2*i for i in range(h)]
    known={(t+j)%N for t in times for j in (-1,0)}
    check('temporal faces',len(known)==2*h and N-times[-1]==2+N%2)
    check('packing scale',30*b*d*p*h>=N**4)
vertices=list(product(range(2),repeat=3))
for mask in range(1,256):
    packing(2,2+mask%2,mask%3,[v for i,v in enumerate(vertices) if mask>>i&1])
for n,b,mu in product((3,4,5),(2,3),range(3)):
    vertices=list(product(range(n),repeat=3))
    for a in (1,n-1,n*n+1,n**3):
        packing(n,b,mu,rng.sample(vertices,a))
# Two copies per gauge orbit. K is positive and entrywise positive.
# Two even occupation labels and one odd label give a signed history.
I=sp.eye(18)
R=sp.Rational
kron=sp.kronecker_product
R0=kron(sp.eye(3),sp.Matrix([[0,1],[1,0]]))
P=kron((sp.eye(6)+R0)/2,sp.eye(3))
K0=sp.ones(6)+2*sp.eye(6)
K=kron(K0,sp.eye(3))
S=[sp.diag(sp.eye(2)+2*v*v.T,1) for v in map(sp.Matrix,([1,0],[1,2],[1,-2]))]
Broot=sp.diag(*(S[i//2] for i in range(6)))
B=Broot**2
Pi=kron(sp.eye(6),sp.diag(1,1,-1))
T=Broot*K*P*Broot
check('commutations',K*P==P*K and B*P==P*B and Pi*T==T*Pi)
check('projected transfer',T==T.T and T.rank()==9 and T*P==T)
g=[-1,1,0,1,1,R(1,2)]
f=[1,-1,0,1,1,R(1,2)]
def mult(v):return kron(sp.diag(*v),sp.eye(3))
G,H=map(mult,(g,f))
def M(z):return ((I+z*G)*(I+z*H)).expand()
check('raw links',P*M(R(1,2))!=M(R(1,2))*P and M(1)*B==B*M(1))
# Sum every transition's temporal gauge element independently at N=3.
Kchoices=(K0,K0*R0)
def direct3(parity,z):
    total=0
    neg=False
    for x,y,w in product(range(6),repeat=3):
        spin=(parity*S[x//2]**2*S[y//2]**2*S[w//2]**2).trace()
        if spin<0:neg=True
        gauge=sum(a[x,y]*b[y,w]*c[w,x] for a,b,c in product(Kchoices,repeat=3))/8
        total+=spin*gauge*(1+z*g[x])*(1+z*f[x])
    check('negative history',neg)
    return sp.expand(total)
for parity in (I,Pi):
    for z in (0,R(-1,2),sp.I/2):
        check('Haar on every transition',direct3(parity[:3,:3],z)==
              (parity*T**3*M(z)).trace().expand())
# Odd and even periods, noncommuting unprojected observables.
for N in range(3,14):
    h,r=divmod(N,2)
    D=2*h
    A=T**N
    Z=A.trace()
    Zs=(Pi*A).trace()
    check('parity sign',0<Zs<Z)
    check('translation equality',(A*G).trace()==(A*H).trace())
    EG=(A*G).trace()/Z
    marg=[A[3*i:3*i+3,3*i:3*i+3].trace()/Z for i in range(6)]
    signed=[(Pi*A)[3*i:3*i+3,3*i:3*i+3].trace()/Zs for i in range(6)]
    check('positive marginal',min(marg)>0 and sum(marg)==sum(signed)==1)
    check('variation norm',sum(abs(x-y) for x,y in zip(marg,signed))<=2*(Z/Zs-1))
    for z in (R(-1,2),R(1,4),sp.I/3):
        Y=M(z)
        direct=I
        for k in range(N):
            direct=(direct*(Y if k%2==0 and k<2*h else I)*T).expand()
        Qz=((T**r*(T*Y*T).expand()**h).trace()/Z).expand()
        check('trace order',Qz==(direct.trace()/Z).expand())
        if z.is_real:
            # e^t <= (1-t/k)^(-k) for t<k. Test a rational upper
            # enclosure for the required Jensen lower bound.
            t=D*(z*EG-z*z)
            check('Jensen bound',t<128 and Qz>=(1-t/128)**(-128))
            if N==6:
                unprojected=Broot*K*Broot
                bad=(P*(unprojected*Y*unprojected)**h).trace()/Z
                check('single projection fails',bad!=Qz)
        else:
            check('Schatten bound',(Qz*Qz.conjugate()).expand()<=(1-z*z)**D)
# Interpolation using the exact cosine expansion of monomials.
# T_j(i)=i^j t[j], t[0]=t[1]=1.
t=[1,1]
for j in range(2,85):
    t.append(2*t[-1]+t[-2])
for j in range(85):
    coeff=Counter()
    for k in range(j+1):coeff[abs(j-2*k)]+=comb(j,k)
    check('Chebyshev bound',t[j]<=3**j and sum(coeff.values())==2**j)
    for sign in (-1,1):
        check('extrapolation',sum(c*(sign*sp.I)**q*t[q] for q,c in coeff.items())
               ==2**j*(sign*sp.I)**j)
# Let w=exp(c_1 b/(4 beta)) and w^A=exp(C_1 V s). Replace e by 3.
for D,a,A,w in product((9,28,65,131),(1,3,6),(1,7,25),(16,32,80,256)):
    ell=max(1,(A+1)//2,(3*D*a+w-1)//w)
    if 4*ell>=D:continue
    tail=Q(0)
    for j in range(ell+1,D+1):
        term=Q(comb(D,j)*a**j,w**(4*j-A))
        check('high order',term*w**j<=1)
        tail+=term
    check('whole tail',tail<=1)
# Discrete product Haar tests with an entire transverse argument.
def integrate(table,axis,m):
    averages=Counter()
    for point,v in table.items():
        averages[point[:axis]+point[axis+1:]]+=v/m
    return {key:averages[key[:axis]+key[axis+1:]] for key in table}
for m in range(2,7):
    space=list(product(range(m),repeat=3))
    table={p:Q(rng.randrange(31),30) for p in space}
    F=table.copy()
    out=Counter()
    for j in range(3):
        new=integrate(F,j,m)
        term={p:F[p]-new[p] for p in space}
        check('separate centering',all(v==0 for v in integrate(term,j,m).values()))
        check('oscillation',all(abs(v)<=1 for v in term.values()))
        out.update(term)
        F=new
    check('telescoping',all(out[p]==table[p]-sum(table.values())/m**3 for p in space))
    weights={p:rng.randrange(40) for p in space}
    law={p:Q(v,sum(weights.values())) for p,v in weights.items()}
    tv=lambda x,y:sum(abs(x[p]-y[p]) for p in x)/2
    total=0
    replaced=law
    for j in range(3):
        successor=integrate(law,j,m)
        event=sum(law[p]-successor[p] for p in law if law[p]>successor[p])
        avg=0
        for r in product(range(m),repeat=2):
            row=[law[r[:j]+(i,)+r[j:]] for i in range(m)]
            mass=sum(row)
            if mass:avg+=mass*sum(abs(v/mass-Q(1,m)) for v in row)/2
        check('conditional TV',event==avg==tv(law,successor))
        nextlaw=integrate(replaced,j,m)
        check('contraction',tv(replaced,nextlaw)<=event)
        total+=event
        replaced=nextlaw
    check('joint TV',all(v==Q(1,m**3) for v in replaced.values()) and tv(law,replaced)<=total)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
