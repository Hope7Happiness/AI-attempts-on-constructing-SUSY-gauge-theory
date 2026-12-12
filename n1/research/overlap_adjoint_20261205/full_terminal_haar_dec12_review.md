# Independent technical review of the full terminal Haar law

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(9). The product Haar result holds at every vacuum origin for the complete terminal graph, including all straight windings, uniformly on $0\le m\le1$. The one-direction result controls the mean conditional distance. The estimates for a fixed terminal insertion average over the test origin. The aligned insertion, a uniform upper bound on the terminal top ratio and full interaction reentry remain open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6e613ac6c16baa59f1fc7128524c65043cb9a33b) `6e613ac6c16baa59f1fc7128524c65043cb9a33b` has sole parent `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933`. Input main `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. Only the first two files were added. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `check_full_terminal_haar_dec12.py` | `e87c7176620a1dc06c89a4bc783ad63df8abd37c` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

## Packing and distinct products

At one origin the positive length-$b$ segments are disjoint even on a period-two coarse circle. Their transverse displacements are multiples of $b\ge2$, excluding a shared plaquette. Between two lists the initial vertex differences give at most $d=\min(a^2,n^4)$ possibilities. The longitudinal offsets and transverse incidence allow at most $7(2b-1)d$ forbidden origins per selected list. Thus a maximal packing has $p\ge V/[7(2b-1)d]$.

After integrating the first $j-1$ arguments of $f_x$, subtract the result of integrating one more argument. Both functions take values in $[0,1]$. The difference has modulus at most one and zero Haar integral in argument $j$ at fixed remaining arguments. Summing these differences gives $G_x$. In a term of the product at $k$ distinct origins, each designated word uses precisely $b$ selected links. Every other argument of every test uses only the common complement. Thus the product is separately centered in all $k$ words, and all $a^k$ terms satisfy the many-line hypotheses. No independence of the physical words is required.

For the normalized top, changing its denominator from $Z_0$ to its own integral costs at most $3^{r/2}$ because $c_b\ge1/3$ at the physical terminal spacing and the constant term of the tilted Pfaffian is $p_0$. This fixed factor is absorbed by increasing $C_1$ since $Vs$ diverges. This proves (4) under both positive probabilities.

## Even powers from distinct origins

Conditionally on the field the sign at $x$ has mean $G_x$. The generating product in §2 has logarithmic derivative $(X-pz)/(1-z^2)$. Comparing coefficients gives

$$
 H_{j+1}-j(j-1)H_{j-1}=X H_j-pj H_{j-1}.
$$

The monic continuants for the symmetric matrix in the proof obey precisely this recurrence with $H_0=1,H_1=X$. Every root lies in $[-2\sqrt{kp},2\sqrt{kp}]$ by the absolute row sums. For even $k$ and $|X|\ge4\sqrt{kp}$ each factor has modulus at least $|X|/2$ and their product is positive. A negative product requires $|X|<2\sqrt{kp}$, in which case

$$
 |X|^k-2^kH_k(X)
 \le(2\sqrt{kp})^k+(8\sqrt{kp})^k\le(10\sqrt{kp})^k.
$$

When $H_k\ge0$ and $|X|\le4\sqrt{kp}$ the additive allowance alone suffices. This proves (5).

The conditional expectation of $H_k$ is $k!$ times the elementary symmetric polynomial of degree $k$ in the $G_x$. There are $\binom pk$ subsets. Applying (4) after integration thus costs the falling factorial $p!/(p-k)!\le p^k$. Conditional Jensen for $X$ and (5) give

$$
 \mathbb E\left|p^{-1}\sum_{x\in\mathcal P\ \mathrm{origins}}G_x\right|^k
 \le (10\sqrt{k/p})^k+(2a)^k e^{C_1Vs-c_1kb/\beta}.
$$

This argument uses a bound on the absolute value of the expectation of $H_k$, retaining its sign inside the expectation. Taking the root gives (6).

For $k$ rounded upward to even as stated, the unrounded value diverges uniformly since $b\le N$ and $\beta$ is bounded by a constant times $\log N$. Hence

$$
 \frac{k}{p}\le28 C_2 d\beta^{-1/220},\qquad
 \frac{C_1Vs}{k}\le\frac{C_1 b}{C_2\beta}\le\frac{c_1 b}{2\beta}.
$$

When $k>p$, the first inequality forces $\sqrt d\,\beta^{-1/440}>(28C_2)^{-1/2}$, so the trivial unit bound proves (3). For $k\le p$ use (6). Averaging all translates of the packing counts each origin $p$ times. Jensen gives the same moment bound for the full average, even with distinct fixed tests at each origin.

## Variation, all four axes and insertions

For probabilities the maximizing set is the Hahn positive set of the difference between the joint law and the Haar product with its transverse marginal. The expectation of $G_x$ for this indicator equals the positive mass, which is half the variation norm. By (3) the expectation of the full average is at most $C\delta$, proving (7). Disintegration over the common transverse marginal integrates exactly the conditional distances by taking densities relative to the sum of the two laws. In the vacuum, moving the thermal seam multiplies entire twelve-component site blocks by signs of determinant one. Permutations of these even blocks have determinant one as well. Translation preserves the positive-exponent Pfaffian and relabels the transverse coordinates bijectively, so every summand has the same value. This proves (2).

For direction $\mu$ all other straight lists are functions of the retained transverse fine links. Projecting to those lists contracts variation. Let $R_\mu$ replace just the $\mu$ list by independent product Haar. Each $R_\mu$ contracts variation, and the four replacements together send any measure to its total mass times $dW$. The telescoping differences are obtained by applying the preceding contractions to each original difference with its own replacement. Their norms therefore add to at most the sum of the four directional bounds. At $n=32$, $d=n^4$ and $a=n^4$, this proves (1). The $4\cdot32^3$ chosen full products use disjoint edge sets under $dW$. Each has normalized Haar law, proving their joint comparison by pushforward. For growing $n$, $n^4=o(\beta^{1/220})$ forces $n^2\beta^{-1/440}\to0$ and $b/\beta=N/(n\beta)$ grows faster than $\log n$.

For a fixed complex density $J$, choose the signs of the real and imaginary discrepancies separately. Each centered sign is twice a centered $[0,1]$ test. The same $J$ multiplies the whole average, so Hölder gives at most $2C\delta\|J\|_{k/(k-1)}$ for each part. Summing proves (8). For an event $B$ of positive probability, dividing its indicator estimate by $\mathbb P(B)$ costs $\mathbb P(B)^{-1/k}\le e$ when $\mathbb P(B)\ge e^{-k}$. Origin averaging persists unless the conditioned law is translation invariant.

For (9), the contact bound forces $I=0$ on the zero set of the top. The ratio $I/(2^r3^{r/2}T_{N/32})$, extended by zero, is an admissible bounded density under the normalized top. Applying (8), projecting and telescoping as before leaves only the factor $2^r3^{r/2}\int T_{N/32}\,d\mu_\beta/Z_0$ in the original units. The final comparison has mass $\sigma(1)$ even for complex coefficients. The proof takes no upper bound on the top ratio.

## Exact replay

The submitted checker passed 77,492 tests. My independent checker passed **74,263** assertions. It compares the generating product with integer tridiagonal characteristic polynomials, includes negative lobes and the exterior root range, and sums over the auxiliary signs under correlated fields. It checks packing and the $k>p$ case, edge centering and distinct-origin products. Finite laws retaining all three transverse coordinates test conditional TV, Hahn signs, fourth-power Hölder and all four replacements for positive and signed components. The uniform estimates follow from the analytic arguments above.

~~~sh
git show 6e613ac6c16baa59f1fc7128524c65043cb9a33b:n1/research/overlap_adjoint_20261205/check_full_terminal_haar_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product,combinations
from math import comb,factorial,prod
from random import Random
import sympy as sp
rng=Random(305214)
cnt=Counter()
def check(tag,ok):
    assert ok,tag
    cnt[tag]+=1
# Compute independently by multiplying the individual linear factors.
def elementary(seq):
    out=[1]
    for e in seq:
        out=[1]+[x+e*y for x,y in zip(out[1:]+[0],out)]
    return out
for p in (2,3,4,5,6,8,9,13,21,32,65,96,128):
    polys={}
    for k in range(2,min(p,12)+1,2):
        # Integer matrix diagonally similar to the Jacobi matrix.
        J=sp.zeros(k)
        for j in range(1,k):
            J[j-1,j]=j
            J[j,j-1]=p-j+1
        polys[k]=[int(v) for v in J.charpoly().all_coeffs()]
    for plus in range(p+1):
        x=2*plus-p
        e=elementary([1]*plus+[-1]*(p-plus))
        for j in range(1,p):
            check('recurrence',(j+1)*e[j+1]==x*e[j]-(p-j+1)*e[j-1])
        for k in range(2,p+1,2):
            H=factorial(k)*e[k]
            if k in polys:
                v=0
                for t in polys[k]:v=x*v+t
                check('Jacobi determinant',v==H)
            if H<0:
                check('negative lobe',x*x<4*k*p and abs(H)<=(16*k*p)**(k//2))
            if x*x>16*k*p:check('outside',2**k*H>=x**k)
            check('even domination',x**k-2**k*H<=(100*k*p)**(k//2))
            check('factorial',factorial(k)*comb(p,k)==prod(range(p-k+1,p+1))<=p**k)
# Correlated deterministic fields and independent signs conditional on them.
for p in range(2,10):
    fields=[(r+1,rng.choices(range(-9,10),k=p)) for r in range(6)]
    Z=sum(r for r,g in fields)
    support=Counter()
    for r,g in fields:
        for signs in product((-1,1),repeat=p):
            support[sum(signs)]+=r*prod(9+x*y for x,y in zip(signs,g))
    check('sign normalization',sum(support.values())==Z*18**p)
    for k in range(2,p+1,2):
        m=[sum(r*prod(g[j] for j in S) for r,g in fields)
           for S in combinations(range(p),k)]
        ex=sum(w*factorial(k)*elementary([1]*((p+x)//2)+[-1]*((p-x)//2))[k]
               for x,w in support.items())
        check('distinct origin terms',ex*9**k==18**p*factorial(k)*sum(m))
        Xk=sum(w*x**k for x,w in support.items())
        check('conditional Jensen',18**p*sum(r*sum(g)**k for r,g in fields)<=Xk*9**k)
        check('mixed moment',Xk<=2**k*ex+(100*k*p)**(k//2)*Z*18**p)
        check('descending estimate',Xk*9**k<=18**p*((2*p)**k*max(map(abs,m))
                                      +9**k*Z*(100*k*p)**(k//2)))
# One edge per designated term, even when choices differ by origin.
def swap(y,j,x):return y[:j]+(x,)+y[j+1:]
for a in (1,2,3):
    edges=list(product(range(3),repeat=a))
    terms=[]
    centered=[]
    for _ in range(3):
        raw={y:rng.randrange(8)*3**a for y in edges}
        f=raw
        pieces=[]
        for j in range(a):
            new={y:sum(f[swap(y,j,x)] for x in range(3))//3 for y in edges}
            d={y:f[y]-new[y] for y in edges}
            for y in edges:
                check('edge centering',sum(d[swap(y,j,x)] for x in range(3))==0)
            check('unit bound',max(map(abs,d.values()))<=7*3**a)
            pieces.append(d)
            f=new
        terms.append(pieces)
        centered.append({y:raw[y]-sum(raw.values())//3**a for y in edges})
    for obs in rng.choices(list(product(edges,repeat=3)),k=50):
        total=0
        for labels in product(range(a),repeat=3):
            total+=prod(terms[i][labels[i]][obs[i]] for i in range(3))
        check('product expansion',total==prod(centered[i][obs[i]] for i in range(3)))
# Pack by actual fine plaquette incidence, using initial vertices only.
for n,b,axis in ((2,2,0),(3,2,1),(2,3,2),(2,2,3)):
    N=n*b
    lattice=list(product(range(N),repeat=4))
    coarse=list(product(range(n),repeat=4))
    V=N**4
    def add(x,y):return tuple((i+j)%N for i,j in zip(x,y))
    def step(x,j,h):return swap(x,j,(x[j]+h)%N)
    values={x:rng.randrange(-25,26) for x in lattice}
    for starts in ([coarse[-1]],rng.sample(coarse,3),coarse):
        a=len(starts)
        d=min(a*a,n**4)
        segments=[step(tuple(b*i for i in x),axis,t) for x in starts for t in range(b)]
        chosen=set()
        pack=[]
        for x in lattice:
            faces={(j,step(add(x,y),j,h)) for y in segments for j in range(4)
                   if j!=axis for h in (-1,0)}
            if chosen.isdisjoint(faces):
                chosen.update(faces)
                pack.append(x)
        p=len(pack)
        check('actual faces',len(chosen)==6*p*a*b)
        check('pack lower',7*(2*b-1)*d*p>=V)
        sums=[sum(values[add(x,y)] for y in pack) for x in lattice]
        check('translations',sum(sums)==p*sum(values.values()))
        for k in (2,4,6):
            check('translation Jensen',sum(values.values())**k*p**k<=
                                        V**(k-1)*sum(t**k for t in sums))
        # Here h stands for beta^(-1/220) in the rounding algebra.
        for h in (F(1,2),F(1,16),F(1,64),F(1,128)):
            target=4*V*h/b
            if target<2:continue
            k=2*((target.numerator+2*target.denominator-1)//(2*target.denominator))
            check('even cutoff',target<=k<target+2 and k%2==0)
            check('rounded bound',F(k,p)<=28*4*d*h)
            if k>p:check('trivial case',28*4*d*h>1)
# Four directions. At each translated origin retain all three
# transverse fine variables before projecting those to their words.
atoms=list(product(range(6),repeat=4))
graph=list(product(range(3),repeat=4))
poses=list(range(6))
mass=[rng.randrange(18) for _ in atoms]
amplitudes=[rng.randrange(4) for _ in atoms]
phase=rng.choices(((3,4),(-4,3),(0,-5),(5,0),(-3,-4)),k=len(atoms))
amps=[[1]*len(atoms)]+[[v**3*z[k] for v,z in zip(amplitudes,phase)] for k in (0,1)]
def project(row,j):
    return {w:sum(row[swap(w,j,x)] for x in range(3)) for w in graph}
for part,J in enumerate(amps):
    score=[[0]*len(atoms) for j in range(4)]
    signed=[m*z for m,z in zip(mass,J)]
    tot=sum(signed)
    delta=[0]*4
    for pose in poses:
        obs=[tuple(((x+pose*(2*j+1))%6)//2 for j,x in enumerate(y)) for y in atoms]
        full=Counter()
        for w,r in zip(obs,signed):full[w]+=r
        old=full
        costs=[]
        for j in range(4):
            law=defaultdict(lambda:[0]*3)
            labels=[]
            for x,w,r in zip(atoms,obs,signed):
                key=x[:j]+x[j+1:]
                law[key][w[j]]+=r
                labels.append((key,w[j]))
            tests={}
            positive=0
            norm=0
            for key,row in law.items():
                diff=[3*z-sum(row) for z in row]
                norm+=sum(map(abs,diff))
                positive+=sum(max(0,z) for z in diff)
                sg=[(z>0)-(z<0) for z in diff]
                for i in range(3):tests[key,i]=3*sg[i]-sum(sg)
            check('variational convention',2*positive==norm)
            if part==0:
                # Conditional TV at each transverse value, then average.
                direct=sum(sum(max(F(0),F(z,sum(r))-F(1,3)) for z in r)*sum(r)
                           for r in law.values() if sum(r))
                check('mean conditional TV',6*direct==norm)
            delta[j]+=norm
            f=[tests[q] for q in labels]
            check('Hahn pairing',sum(a*b for a,b in zip(f,signed))==norm)
            score[j]=[a+b for a,b in zip(score[j],f)]
            replaced=project(full,j)
            lost=sum(abs(3*full[w]-replaced[w]) for w in graph)
            check('transverse contraction',lost<=norm)
            costs.append(lost)
            new=project(old,j)
            check('successive contraction',sum(abs(3*old[w]-new[w]) for w in graph)
                                          <=3**j*lost)
            old=new
        check('full Haar',set(old.values())=={tot})
        check('graph triangle',sum(abs(81*full[w]-tot) for w in graph)<=27*sum(costs))
    for j in range(4):
        bound=sum(m*x**4 for m,x in zip(mass,score[j]))
        jf=sum(m*v**4 for m,v in zip(mass,amplitudes)) if part else sum(mass)
        check('fixed density',sum(a*b for a,b in zip(signed,score[j]))==delta[j])
        check('Holder fourth power',delta[j]**4<=(5 if part else 1)**4*jf**3*bound)
for r in (4,8,12,20):
    for b in (3,9,27,81):
        cb=F(b-1,2*b)
        check('positive top',cb**(r//2)>=F(1,3**(r//2)))
        for k in range(0,r+1,2):
            check('top domination',2**k*cb**((k-r)//2)<=2**r*3**(r//2))
for prob in (F(1),F(2,3),F(1,64)):
    for k in (2,4,8,64):
        check('event cost',prob**(k-1)/prob**k==1/prob)
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
