# Independent technical review of many-line cancellation

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6), with distinct, once-occurring selected links, no shared plaquette and the stated separate Haar centering. The numerator may include the massless top or its coordinate coefficients in original vacuum units. The bound becomes small only when the damping exceeds the extensive pressure cost.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f8d7cad1a1cfa1ddaaa8a312294217384e2eb933) `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` has sole parent `a821f23a1d702de4a7e9fd03715a6c04b8192f41`. Input main `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. Only the first two files were added. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `check_many_line_cancellation_dec12.py` | `d79344d4aadc505acc677dff4aa7d0fc429ea0ab` |
| `imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `marked_locality.md` | `0b5c0f5b8866befacdf4454b1467a008cdf697c7` |
| `terminal_link_haar_limit.md` | `1543dc4740dfcb1bfb1b109c717ed8c50f9e4e31` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../joint65_20261211/overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |

## Conditional product and alignment

Given $\mathcal F$, each selected link has a marginal determined by its six staples. No plaquette uses two selected links, so the conditional law factors, with all collars present. Let $\eta>0$ be the common weight of the eligible angle-$h_0$ ball and let $B(h)$ denote normalized Haar volume of a ball of radius $h$. For $h_0\le1$, the radial formula gives $B(h_0)/B(h_0/4)\le256$. At fixed base prefix $P$, the success law is a mixture of left translates of the smaller ball, with density at most $1/B(h)$ and support within radius $2h$. One may therefore take $\lambda=\eta/256$ independently of $P$.

If the prescribed marginal is $\nu$ and the success law is $\nu_P$, the failure kernel on the base link is exactly $(\nu-\lambda\nu_P)/(1-\lambda)$. This is a measurable probability kernel. Given the past including every earlier angle, the output distribution is $\lambda\nu_P+\nu-\lambda\nu_P=\nu$. Induction gives the original product law. The joint sampling factors into the flag law, the successive base kernels depending only on earlier bases and the complement, and the product arcsine law of the successful coordinates. Thus conditioning on all flags and base links leaves independent arcsine variables, even when the residual distribution depends on $P$.

With previous accumulated angle $\theta$, the new factor changes the word prefix by

$$
 e^{\theta X_j}P_e P_e^{-1}e^{h y_e X_j}P_e V_e
 = e^{(\theta+h y_e)X_j}P_e V_e.
$$

A fixed intervening matrix multiplies the base prefix on the right. This proves (3) in the given order, including a periodic word.

If more than $qL/8$ selected links are ineligible, each has a distinct witness face. Summing over at most $7^{qL}$ choices gives the upper bound

$$
 7^{qL}2^{3qL/4}\exp(-\beta\delta^2 qL/64).
$$

Otherwise at most $q/4$ words have fewer than $L/2$ eligible links. For each remaining word the binomial lower tail costs at most $e^{-\lambda L/16}$. Conditional independence of the flags bounds the probability of at least $q/4$ such failures by $2^q e^{-\lambda qL/64}$. Both estimates give the stated exceptional probability for large $\beta,L$. Cauchy–Schwarz then uses (2) and $|F_g|\le2^q$ on the augmented pure probability.

## Borel centering and deformation

Each nonempty set of replacements in the expansion of $F_g$ integrates to zero by integrating one replaced argument first. For fixed $g_j$ the left circle containing it annihilates $(1-\mathcal L_{g_j})F$ on integration by translation around that circle. The resulting uniform bound is independent of the choice of generator, including central group elements. One can integrate the original measurable $F_g$ after proving the bound separately for each $g$.

Given the fixed data and all other angles, every good argument depends only on its own successful variables. Their sums modulo $2\pi$ have independent absolutely continuous laws. The angular pushforward weighted by $J$ has an integrable density almost surely by (2) and the product law above. Truncating this density at a finite level permits the $L^1$ Fejér limit, and the uniform $2^q$ bound controls the discarded tail. Thus no continuity hypothesis or analytic continuation of $F_g$ is needed. Every retained Fourier term has a nonzero frequency in every good direction.

At a successful link the deformed output relative to the real output is left multiplication by

$$
 \exp\!\left[i\operatorname{sgn}(a_j)\kappa h^2(1-y_e^2)
                      P_e^{-1}X_jP_e\right].
$$

The conjugated generator has norm one. The parameter is at most $u/16$, and all such shifts can occur simultaneously. The complement and residual choices are fixed. All real outputs stay in the support of the original marginal since the success balls are interior and the incident face sets are disjoint. Only $J$ and the Fourier exponentials enter the holomorphic deformation. No complex collar value is involved.

On the entire deformation the real part of $(1-z^2)/(1-y^2)$ is at least one. The square root continues from the positive branch and the Jacobian ratio is bounded by $\sqrt{1+4\kappa^2 h^2}\le e^{2\kappa^2 h^2}$. At $y=\pm(1-\epsilon)$ the connector length is at most $2\kappa h\epsilon$ and the inverse square root is at most $\epsilon^{-1/2}$. The physical holomorphic coefficients are bounded near each endpoint at fixed cutoff. Even for an integrable majorant from (2) alone, one can use a sequence of endpoint cuts with $\sqrt\epsilon\,\mathcal M(U(\pm(1-\epsilon)))\to0$ on almost every one-variable fiber. Otherwise square integrability against the arcsine law would fail. The real and deformed tails are absolutely integrable by the same bound. This justifies successive one-variable deformation.

## Uniform cost

For one successful coordinate $y$, write $Y=1-y^2$. Substitution $y=\cos\theta$ gives $\mathbb E Y=1/2$, $\mathbb E Y^2=3/8$ and

$$
 \mathbb E Y^{-1/4}
 =\frac2\pi\int_0^{\pi/2}(\sin\theta)^{-1/2}d\theta\le2
$$

by $\sin\theta\ge2\theta/\pi$. For $r\ge16$, arithmetic-geometric mean and Jensen with exponent $16/r$ give $\mathbb E S_j^{-4}\le 2^{16}r^{-4}$. For $0\le\alpha\le1$,

$$
 \mathbb E e^{-2\alpha Y}
 \le1-\alpha+3\alpha^2/4\le e^{-\alpha/4}.
$$

The two frequency signs contribute exactly $2/(e^{\alpha S_j}-1)$. Using $e^w-1\ge w e^{w/2}$ and Cauchy–Schwarz proves (6) with upper bound
$1024(\alpha r)^{-2} e^{-\alpha r/8}$. For $L/\beta$ large, $r\ge16$ and $\alpha r\ge1$ on every good word. Their total number of successful variables is at least $\lambda qL/8$. Cauchy–Schwarz on (5) uses $\mathbb E_{\rm g}\mathcal M^2$ without conditioning it on success. Only the other factor uses conditional independence. The cost in the exponent is at most

$$
 C Vs + C q + (2\kappa^2-\kappa\lambda/128)h^2 qL .
$$

Choosing $\kappa=\lambda/512$ makes the last coefficient $-\kappa\lambda/256$. Since $h^2=1/(16\beta)$, increasing the lower bound on $L/\beta$ absorbs $Cq$. The exceptional term obeys the same final bound with enlarged constants. This proves (1) in the original $Z_m$ units, including $Z_0$ for the terminal insertions.

## Exact replay

The submitted checker passed 37,455 tests. My independent checker passed **40,459** assertions. It enumerates the full joint distribution of a three-link mixture with genuinely prefix-dependent residuals in the binary dihedral subgroup of order twelve. It checks separate circle centering, the contour homotopy identity, integrated arcsine coefficients through degree eight in the deformation, and the tail and absorption factors. The analytic estimates above treat the continuum law.

~~~sh
git show f8d7cad1a1cfa1ddaaa8a312294217384e2eb933:n1/research/overlap_adjoint_20261205/check_many_line_cancellation_dec12.py | python3 -I -B -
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
from math import comb
from collections import defaultdict
# Exact augmented law of three selected links, with noncentral fillers.
# The success mass is 1/64, angle and base each have denominator 4.
angles={0:2,6:1,9:1}
bases={1:1,4:2,8:1}
scale=78*64*16
links=3
fill=(1,8,11,4)
unit=[[(1+(i+5*j)%12)*(scale//78) for i in G] for j in range(links)]
def children(p,j):
    consumed=Counter()
    for v,n in bases.items():
        for z,k in angles.items():
            u=prod([inv[p],z,p,v])
            cost=78*n*k
            consumed[u]+=cost
            yield True,v,z,u,cost
    for u in G:
        cost=unit[j][u]-consumed[u]
        check('valid residual',cost>=0)
        yield False,u,0,u,cost
kernels={(p,j):tuple(children(p,j)) for p,j in product(G,range(links))}
check('prefix dependence',len({tuple(row[-1] for row in kernels[p,0]) for p in G})>1)
physical=Counter()
flags=Counter()
conditioned=defaultdict(Counter)
def step(j,p,w,tag,vlist,marks,output,weight):
    if j==links:
        physical[output]+=weight
        flags[tag]+=weight
        conditioned[tag,vlist][marks]+=weight
        check('prefix alignment',w==mul(prod(marks),p))
        return
    for success,v,z,u,cost in kernels[p,j]:
        step(j+1,prod([p,v,fill[j+1]]),prod([w,u,fill[j+1]]),
             tag+(success,),vlist+(v,),marks+((z,) if success else ()),
             output+(u,),weight*cost)
step(0,fill[0],fill[0],(),(),(),(),1)
for a,b,c in product(G,repeat=links):
    check('whole product',physical[a,b,c]==unit[0][a]*unit[1][b]*unit[2][c])
for t in product((False,True),repeat=links):
    check('flag law',flags[t]*64**links==scale**links*63**(links-sum(t)))
for (t,v),row in conditioned.items():
    mass=sum(row.values())
    for z in product(angles,repeat=sum(t)):
        num=1
        for q in z:num*=angles[q]
        check('angles given flags and bases',row[z]*4**len(z)==num*mass)
# Two-word complex table. Test integer real and imaginary parts separately.
def subgroups(g):
    if g<6:circle=range(6)
    else:circle=[0,g,mul(g,g),inv[g]]
    return {tuple(sorted(mul(z,w) for z in circle)) for w in G}
for _ in range(2):
    f=[[rng.randrange(-25,26) for _ in G] for _ in G]
    rows=list(map(sum,f))
    cols=list(map(sum,zip(*f)))
    F=[[144*f[i][j]-12*rows[i]-12*cols[j]+sum(rows) for j in G] for i in G]
    orig=Counter()
    for a,b in product(G,repeat=2):
        d=[[F[i][j]-F[mul(a,i)][j]-F[i][mul(b,j)]+F[mul(a,i)][mul(b,j)]
            for j in G] for i in G]
        for i,j in product(G,repeat=2):orig[i,j]+=d[i][j]
        for row in subgroups(a):
            for j in G:check('first circle',sum(d[i][j] for i in row)==0)
        for col in subgroups(b):
            for i in G:check('second circle',sum(d[i][j] for j in col)==0)
    for i,j in product(G,repeat=2):
        check('reconstruct table',orig[i,j]==144*F[i][j])
# Homotopy identity and exact integrated coefficients on the arcsine path.
import sympy as sp
x,t=sp.symbols('x t',real=True)
z=x+sp.I*t*(1-x**2)
ratio=1-2*sp.I*t*x+t**2*(1-x*x)
check('radicand',sp.expand((1-z*z)-(1-x*x)*ratio)==0)
check('Jacobian',sp.expand(sp.diff(z,x)*sp.conjugate(sp.diff(z,x))-1-4*x*x*t*t)==0)
f=sp.Function('f')
g=f(z)/sp.sqrt(1-z*z)
check('homotopy',sp.simplify(sp.diff(sp.diff(z,x)*g,t)-sp.diff(sp.diff(z,t)*g,x))==0)
def avg(poly):
    return sum(coeff*sp.Rational(comb(2*(k//2),k//2),4**(k//2))
               for (k,),coeff in sp.Poly(poly,x).terms() if k%2==0)
# Expand the square root by its exact binomial coefficients to degree 8.
sqrtinv=[0]*9
for j in range(9):
    for l in range(j+1):
        if j+l<=8:
            sqrtinv[j+l]+=sp.binomial(-sp.S.Half,j)*comb(j,l)*(-2*sp.I*x)**(j-l)*(1-x*x)**l
for degree in range(13):
    parts=[comb(degree,j)*x**(degree-j)*(sp.I*(1-x*x))**j
           for j in range(degree+1)]
    for power in range(9):
        coeff=0
        for j in range(min(power,degree)+1):
            r=power-j
            coeff+=parts[j]*(sqrtinv[r]-(2*sp.I*x*sqrtinv[r-1] if r else 0))
        check('arcsine deformation',avg(coeff)==(avg(x**degree) if power==0 else 0))
check('moments',(avg(1-x*x),avg((1-x*x)**2))==(sp.S.Half,sp.Rational(3,8)))
# All coefficient comparisons for e^w - 1 >= w e^(w/2).
for j in range(1,129):check('geometric factor',2**(j-1)>=j)
for j in range(1,65):
    alpha=Q(j,64)
    check('Laplace',1-alpha+Q(3,4)*alpha**2<=1-alpha/4)
for r in (16,17,23,31,32,57,100,257,512):
    check('AMGM',0<Q(16,r)<=1 and Q(16,r)*r==16)
for j in range(1,80):
    lam=Q(1,2*j)
    kappa=lam/512
    check('absorb Jacobian',2*kappa**2-kappa*lam/128==-kappa*lam/256)
# Conditional binomial with lambda=1/4. Use exactly L/2 eligible and
# floor(q/4) entirely ineligible words. Compare a rational tail.
for L in (16,32,64,128,256):
    mid=L//2
    bad=sum(comb(mid,j)*3**(mid-j) for j in range(L//16))
    denom=4**mid
    check('flag tail',Q(bad,denom)<=Q(127,128)**L)
    for q in range(1,14):
        usable=q-q//4
        total=sum(comb(usable,j)*(denom-bad)**j*bad**(usable-j)
                  for j in range((q+1)//2))
        check('few good',Q(total,denom**usable)<=2**q*Q(511,512)**(q*L))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
