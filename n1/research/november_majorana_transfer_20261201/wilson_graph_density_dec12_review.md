# Independent technical review of Wilson graph densities

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18, D01 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(4) in $Z_4$ units and the stated changes to the original denominator. The fixed values $m=\pm1/2592$ are both covered. This gives no comparison at the separately specified growing positive search endpoint or in an unrestricted shrinking neighborhood of the negative pole.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bb9266f8fd9d0840944d2f87ed7c26437f685107) `bb9266f8fd9d0840944d2f87ed7c26437f685107` adds only the first two files to sole parent `cbcf381f653983200e1e6cbaad3e290ab7fb3751`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The straight, angular, spin and all-period proofs match `8b404a343d266089f6e4c6ea94e46aa2565d848e`, `022b584bda8c01afe9a41f028151e2496a562d4b`, `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4` and `1a46a3cc578d25f6d10469351ebf4d58108e17f5` respectively. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_graph_density_dec12.md` | `66b8900755fb43a4064e431083dc75be2421767d` |
| `check_wilson_graph_density_dec12.py` | `1cc491c424150f2b0d811449a186c5bbea79c228` |
| `wilson_exterior_haar_dec12.md` | `34e284740cdd87621dc10e2e04387316e662fa4b` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `wilson_polynomial_inverse_dec12.md` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `wilson_subpole_every_period_dec12.md` | `e0e8de1200d4d29ab6c524701ae97ccd132639bb` |
| `../../milestones/catalog.md` | `57c580e479e62a9235b868647ffd717fdeb971fd` |

## One designated bond

The length condition in the angular theorem is used only to absorb the dimension after the contour change. The coherent projector identity and the triangular shift are exact for one bond. The proof before that absorption gives, for spin label $l\ge1$,

$$
 \log(l+1)+(6C\kappa^2-\kappa l)/\beta
 \le\log(l+1)-3\kappa l/(4\beta)
$$

if $6C\kappa\le1/4$. One cannot simply omit $\log(l+1)$ here. It is paid once per surviving protected copy. The contour uses the clipped second moment from the many-line proof, which has no lower length requirement. The unit bond can have scalar endpoint columns because the original joining indices have already been fixed.

In the heaviest axis each protected copy has conditional mean one descendant when missed and zero on a hit. The three transverse and one longitudinal runs of $\lfloor N/D_0\rfloor$ cuts therefore leave mean label sum at least $(1-10/D_0)B/4\ge B/8$. Each initial designated entry contributes at most its own $\log d_j$ in expected resolution cost. The probability of any survival uses the original endpoints, at most $2a_{\rm des}$, hence is bounded by $C a_{\rm des}/V$. The volume error on success costs $C_J s a_{\rm des}\le C_J s\Lambda$ in expectation. On failure the unprotected reflection estimate applies to the full current list. Its row and length costs are bounded by the corresponding unconditional means. With the additional joining index for a split entry this proves (2), for example with $c_0=3\kappa/32$.

All subsegments have positive length. They use disjoint bonds also when the original length is $N$ or the orientation is reversed. An original closed winding in the Fourier calculation is still a matrix entry. The only trace dimensions needed after the cuts count the final closed paths. Their number in each sector is at most the final length divided by $N$, and mean lengths are conserved.

## Long pieces and combination

Integer $L_j\ge A\beta$ implies $L_j\ge p=\lceil A\beta\rceil$. With $q_j=\lfloor L_j/p\rfloor$ one has $1\le q_j$, $p q_j\ge L_j/2$ and at most $q_j$ joining indices. The final-length charge retains the entire remainder. Since $L_j\le N$,

$$
 (q_j+L_j/N)\log d_j-c_2pq_jl_j/\beta
 \le (2-c_2 p/\beta)q_j l_j
 \le-c_2 L_jl_j/(4\beta)
$$

for $A\ge4/c_2$ and above the straight theorem's threshold. This proves (3). If either designation is empty, the unprotected bound is sufficient for that calculation.

The two upper bounds apply to the same integrated coefficient, so their geometric mean is valid regardless of how the two splitting sums were bounded. For a long entry the positive log costs relative to $L_jl_j/\beta$ are bounded by $C_J\beta s+\beta/N$, tending to zero. A short entry contributes a power of $d_j$ at most $L_j/N+1\le2$ and a bounded scalar since $s L_j\le A\beta s$. This gives (4) with fixed constants, before the sum over labels.

## Fourier inversion and spin normalization

The dimension from orthogonality and the two entry indices add three powers. With $x=e^{-c/\beta}$ the sum of the fifth powers including label zero is

$$
 \sum_{l\ge0\ \mathrm{spin\ labels}}(l+1)^5x^l
 =\frac{1+26x+66x^2+26x^3+x^4}{(1-x)^6}
 \le120(1+\beta/c)^6.
$$

The long-entry sum has only the cubic power and $e^{-cL_j/\beta}\le e^{-cA}<1$. Removing exactly the all-trivial multi-index gives (1). The zero coefficient is bounded independently by the row-only case of the straight estimate. Uniform convergence yields a continuous density, also obtained by solving for a single Haar bond of each segment.

The spin theorem gives $Z_\eta/Z_4\ge1-CV e^{-aN}$ uniformly on the stated two closed mass intervals away from zero. At the cap endpoints $\log(1+1/2592)\ge1/2593$ and $-\log(1-1/2592)\ge1/2592$, so a common strictly positive exponent exists. The all-period theorem gives the second ratio estimate on the fixed strict subpole band including zero. In both cases $Z_4/Z_\eta\le2$ eventually. I checked [the catalog at input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d65fb0c241e1230ee64617846ee531ca4fd7ebfd/n1/milestones/catalog.md#L3090-L3094). Its growing auxiliary search value is distinct from the fixed residual cap. The positivity conclusion when the bound is below one concerns the normalized raw grid marginal only.

## Exact replay

The submitted checker passed 113,592 assertions. My independent checker passed **10,418** assertions. It enumerates conditional unit-bond protection and the actual fold preimages, tests the unabsorbed small shift, periodic graphs of mixed orientations, splitting at nonintegral thresholds, both power sums in the binomial basis and the all-zero exclusion.

~~~sh
git show bb9266f8fd9d0840944d2f87ed7c26437f685107:n1/research/november_majorana_transfer_20261201/check_wilson_graph_density_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb,prod,ceil
import sympy as sp
count=Counter()
def check(tag,test):
    if not test:raise AssertionError(tag)
    count[tag]+=1
# Preserve actual sets of retained points and oriented unit bonds.
# Track both the surviving endpoint and the unrestricted fold image.
def law(N,width,steps):
    hist=Counter({(frozenset((0,)),frozenset((0,))):1})
    for t in range(steps):
        out=Counter()
        for (active,cover),mult in hist.items():
            total=0
            for c,keep in product(range(1,2*N,2),(1,-1)):
                born=set()
                ancestor=set()
                for x in active:
                    if all(0<((2*x+j-c)*keep)%(2*N)<N for j in range(2*width+1)):
                        born.update((x,(c-x-width)%N))
                for x in cover:
                    if 0<=((2*x-c)*keep)%(2*N)<=N:
                        ancestor.update((x,(c-x)%N))
                if not all(x in ancestor or (x+width)%N in ancestor for x in born):
                    raise ArithmeticError
                total+=len(born)
                out[frozenset(born),frozenset(ancestor)]+=mult
            check('copy upper',total<=2*N*len(active))
            check('copy lower',total>=2*(N-2*(width+1))*len(active))
        hist=out
    check('history mass',sum(hist.values())==(2*N)**steps)
    moment=lambda f:Q(sum(v*f(a,b) for (a,b),v in hist.items()),sum(hist.values()))
    prob=moment(lambda a,b:int(bool(a)))
    check('survival image',prob<=moment(lambda a,b:int(bool(b))))
    return moment(lambda a,b:len(a)),prob
for N in (40,41,79,80,81):
    t=N//40
    mean0,p0=law(N,0,t)
    mean1,p1=law(N,1,t)
    check('spin retention',Q(1,8)<=mean0**3*mean1/4<=Q(1,4))
    check('one-bond footprint',p0**3*p1<=Q((9+64*40)**4,N**4))
# Certified short shifts. If r=exp(-tau), then 1-r<=tau<=(1-r)/r.
for beta in (Q(1),Q(13,3),Q(256),Q(10000)):
    r=1-1/(8192*beta)
    for spin in (1,2,9,81,2**32):
        check('unabsorbed spin cost',6*162*beta*((1-r)/r)**2-spin*(1-r)<=
              -Q(3,4)*spin*(1-r))
# Full periodic grids with mixed directions, both orientations and windings.
for b,n in product((1,2,3,5),(1,2,3)):
    N=b*n
    used=set()
    for origin in product(range(n),repeat=4):
        for j in range(4):
            forward=[tuple((b*x+(i if j==k else 0)+1)%N for k,x in enumerate(origin))
                     for i in range(b)]
            if (j+sum(origin))%2:forward.reverse()
            bonds={(j,x) for x in forward}
            check('disjoint graph',len(bonds)==b and not bonds & used)
            used.update(bonds)
    check('grid count',len(used)==4*n**4*b)
# Take the actual endpoint charge and a worst admissible abstract c2.
for beta,A in product((Q(3,2),Q(81,7),Q(33,10)),(3,7,20)):
    p=ceil(A*beta)
    c2=Q(4,A)
    for N in (p,p+1,3*p-1,5*p+1):
        for L in range(1,N+1):
            pieces,rem=divmod(L,p)
            if L>=A*beta:
                cost=pieces-1+int(rem>0)+Q(L,N)
                check('long negative',cost-c2*p*pieces/beta<=-c2*L/(4*beta))
                check('discard no remainder',pieces*p+rem==L and pieces*p*2>=L)
            else:
                split=int(L>1)
                check('short exponent',3+Q(L,N)+Q(split+1,2)<=5)
# Independently sum powers using ordinary generating functions in the
# binomial basis, including the all-zero subtraction exactly once.
x=sp.Symbol('x')
for k in (3,5):
    seq=[(j+1)**k for j in range(k+1)]
    coef=[]
    while seq:
        coef.append(seq[0])
        seq=[b-a for a,b in zip(seq,seq[1:])]
    expr=sum(a*x**j/(1-x)**(j+1) for j,a in enumerate(coef))
    num=sp.cancel(expr*(1-x)**(k+1))
    check('numerator positivity',all(v>=0 for v in sp.Poly(num,x).all_coeffs()))
    check('numerator endpoint',num.subs(x,1)==(6 if k==3 else 120))
    for m in range(1,30):
        check('dimension coefficients',sum(a*comb(m,j) for j,a in enumerate(coef))==(m+1)**k)
for labels in product((1,2,3,4),repeat=4):
    factors=[Q((m+1)**(3+2*(i%2)),m+3) for i,m in enumerate(labels)]
    cost=sum(prod(f for i,f in enumerate(factors) if mask>>i&1) for mask in range(1,16))
    check('zero coefficient removed',cost==prod(1+f for f in factors)-1)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
