# Independent technical review of the projective overlap sources

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15, D01 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6) for $Nm\to\mu\in(0,\infty)$. The extracted field is stationary as a random square-integrable function modulo null sets. A given limiting hierarchy determines its law. Uniqueness across different subsequences remains open. The moving-period conclusion uses $n\to\infty$ within the stated hierarchy and $n\le t$.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1ff26e5b21197499913ac969aeee2fba7d334e4d) `1ff26e5b21197499913ac969aeee2fba7d334e4d` has sole parent `ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1`. Input main `a12e81edfbcd431d654f358c5e98c66e9dcae058`. Only the first two files were added. The cell theorem matches the parent and the aligned estimate matches `1f16729e649c301c792d1d18f56cf4205ca50539`. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `overlap_projective_sources_dec12.md` | `48178991b0362a71398f6f924e93c0cb01e5c857` |
| `check_overlap_projective_sources_dec12.py` | `d86165a1d02f44ca86072254692cd0fb64d63629` |
| `overlap_cell_covariances_dec12.md` | `2c920e6a003d6610950c14e98af1182521cee77f` |
| `aligned_terminal_sources_dec12.md` | `53862f8fbdf030ed1c15edc498af6c62cd93eeda` |
| `overlap_arbitrary_rows_dec12.md` | `aef30e8778451c3777519b40004ed4cee4d90f24` |
| `overlap_source_signs_dec12.md` | `47a8dc5385bcc85e35d34b62880f32ca896d5eb1` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `sources20_temporal_forms.md` | `b556461134bc79ebd40b319440b0d72159e09b34` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |

## Joint extraction and reconstruction

For the single intermediate period $n_*=32\cdot3^{\lfloor\sqrt t\rfloor}$, the relation $t=\log\log\log\beta$ gives $\log\log\beta=e^t$. Thus $n_*$ divides $N$ eventually and, for every fixed admissible $n$, the ratio $k=n_*/n$ is eventually a power of three with $k\to\infty$ and $k\le e^t$. Integrating the same step function on all cells yields (3) exactly. Its averages agree with the preceding cell theorem when $n\mid n_*$. Every such average obeys the contraction and reality constraints. In the disk inequality the finite-mass right side gives, for any averaged spin matrix $H_X^{(N)}$,

$$
 \operatorname{Re}H_X^{(N)}-(H_X^{(N)})^\dagger H_X^{(N)}
 \ \ge\ m\big(1-\operatorname{Re}H_X^{(N)}\big)\ge0.
$$

So all required constraints are closed already at the array level.

The product of the compact finite-dimensional matrix balls over the countable cell list is compact metrizable. Finite-coordinate real and imaginary polynomials separate points, contain constants and are dense in the continuous functions. The countable approximation and diagonal extraction therefore yield one limiting law for all coordinates. The consistent arrays satisfying the closed constraints have full measure by countability.

For any such array the step function at each level is the orthogonal projection of every finer step function onto that level. Squared norms are increasing and bounded by four, since a four-spin contraction has squared Hilbert–Schmidt norm at most four and the torus has volume one. The squared distance of two levels is the difference of the squared norms. This proves convergence in the spatial square-integral norm on each consistent array and in the joint square-integral norm by bounded convergence. The limit map to the separable Hilbert space is measurable as the limit of finite-coordinate maps. A jointly almost-everywhere converging subsequence supplies a measurable representative satisfying (1). Continuity of each fixed cell projection recovers every prescribed average. Density of the cell step functions gives uniqueness modulo sets of zero volume.

## Stationarity

A shift by whole intermediate cells permutes the cells. For a temporal shift of $d$ such cells, a fine point at coordinate $y\ell+s$, $0\le s<\ell$, acquires the sign

$$
 (-1)^{\lfloor((y+d)\ell+s)/N\rfloor}
   =(-1)^{\lfloor(y+d)/n_*\rfloor}.
$$

It is constant throughout the translated child. The two signs in each diagonal compression cancel and its internal paths translate together. The twelve-coordinate site sign has determinant one. This proves equality of the finite laws under each fixed grid translation once the grid divides $n_*$. For a finite set of cells and a grid translation, all can be expressed on one sufficiently fine fixed grid where that translation permutes the cells. The equality thus passes to all finite-dimensional limiting distributions. These translations form a dense subgroup of the torus. Strong continuity of translation on the spatial square-integral space and bounded convergence for bounded continuous tests give full stationarity.

## Fixed grids and exact cross-level contacts

For fixed $n,h$ the error of the preceding cell theorem vanishes because $k^{-2}\to0$ and

$$
 \log\left(k^{2h+4} e^{-t/2}\right)
 \le (2h+4)\log n_*-t/2\longrightarrow-\infty.
$$

The other factors stay bounded and $c_b\to1/2$, $(bm)^{-1}\to n/\mu$. Joint weak convergence therefore gives expectation convergence of the finite Pfaffian. Combining it with the variation bound proves (2) on this one subsequence.

In a ternary parent the 81 child contributions carry squared weight $1/81$ and a further covariance factor $1/3$. At fixed $H$ the color rotations cancel within a child because the site covariance is scalar in color. Different parents have disjoint supports. The contact and mean parts therefore transform by

$$
 \frac13+\frac{1}{3\cdot81}\,81\cdot\frac12=\frac12,
 \qquad
 \frac{1}{3\cdot81}\sum_{Y\subset X\ \mathrm{children}}
           \frac{3n}\mu H_Y=\frac n\mu H_X .
$$

The positive-exponent minus sign multiplying $C^{-1}$ is common to both. For a parent-child pair only the parent slot acquires $Q/\sqrt3$. The independent parent noise has no such contraction. Resampling the child field would incorrectly remove this term. The disjoint parent products of three fundamental Haar links preserve product Haar. For any finite selection of grids the normalized kernels give a finite linear expansion into finest-level coefficients with bounded link multipliers. Multiplication by these bounded functions and measurable pushforward preserve convergence in variation. This establishes the mixed-grid assertion with one shared hierarchy.

## Determination from the hierarchy

A fixed-color pair reads an entry of the skew spin block. Multiplying by $C$ on the right and including the empty reading recovers each entry of $H_X$ in the sense of the affine identity in §3. The quaternionic relation gives $\overline{H_X}=\mathrm{spinJ}^{-1}H_X\mathrm{spinJ}$. A product of entry tests on distinct sites is thus an explicit linear combination of word readings. Keeping each pair adjacent avoids a permutation sign. Conditional on the common field, the direct sum covariance gives the product of these pair readings.

For degree $q$, expand each prescribed cell average into uniform choices of descendants on the same finer period $n'$. Choices are independent in this expansion of a product of sums. They refer to the same random field. For two nested sets of descendants the equality probability is the reciprocal of the larger set's size, bounded by $(n_{\max}/n')^4$. For disjoint sets it is zero. Omitting colliding choices therefore costs at most $\binom q2(n_{\max}/n')^4$ since each entry has modulus at most one. This proves recovery of every joint moment, including conjugation and repeated factors. The limit $n'\to\infty$ is taken within the already extracted hierarchy. Polynomial density determines the compact array law and the measurable reconstruction then determines the field law.

## Physical counting rows and a moving period

Equation (6b) of the counting source input gives the row weight $n^{-5/2}$. The two row weights and the direct sum over sites give the measure factor $n^{-4}$ after retaining one $n^{-1}$ in each covariance bracket. At finite cutoff the bracket is exactly $c_b/n+H_X^{(N)}/(Nm)$, with the first term multiplying the identity. The fixed-grid limit has $1/(2n)$ for that term. Both vanish only with the physical smearing limit.

For any allowed growing $n\le t$, eventually $n\mid n_*$, $k=n_*/n\le e^t$ and $k\to\infty$. The common intermediate selection has the same $p=(\ell/3)^3$ and $L$ for all these tests. Its pressure margin grows as $\beta^{1/880}/n_*^4$, which diverges since $\log\beta=e^{e^t}$. Also $\ell\beta^{-1-3/880}\to\infty$. The only observation-grid count in the preceding proof is $4(nk)^4$, and the rotation error uses only the fixed slots. Thus $C_h n^4$ suffices for the constant outside the parenthesis. Each physical row has absolute coordinate sum at most $\sqrt{12}\,n^{3/2}\|f_i\|_\infty$. The mass factor costs at most $C_{h,\mu}n^{h/2}$. The two growth terms in (6) reduce to

$$
 \frac{n^{2h+6}}{n_*^2}\le \frac{t^{2h+6}}{n_*^2}\longrightarrow0,
 \qquad n_*^{2h+4}e^{-t/2}\longrightarrow0 .
$$

Uniform continuity on the fundamental cube bounds the sampling error against any of the contraction-valued step fields. Approximating the tests on a fixed grid then uses only finitely many averages of $H^{(N)}$ with joint convergence in law. The smeared entries stay bounded, so the Pfaffian expectation converges by uniform approximation. This proves (5) with the same subsequence for each continuous test and every admissible moving period. A disjoint-support pair has zero integrand. This gives no independence of separated even composites.

## Exact replay

The submitted checker passed 58,909 tests. My independent checker passed **39,248** assertions. It verifies the Gram decomposition on two full ternary levels, collision loss for complex mixed moments with repeated and nested cells, thermal seam signs, fixed-color extraction, the propagated contact and a surviving mixed contraction. It checks an inhomogeneous complex profile with a nonconstant thermal test and the moving-period error exponents.

~~~sh
git show 1ff26e5b21197499913ac969aeee2fba7d334e4d:n1/research/overlap_adjoint_20261205/check_overlap_projective_sources_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,prod
from random import Random
import sympy as sp
rng=Random(260214)
count=Counter()
def check(name,ok):
    if not ok:raise AssertionError(name)
    count[name]+=1
# 9^4 descendants grouped by actual four-component ternary digits.
sites=list(product(range(9),repeat=4))
parent=[sum(3**i*(c//3) for i,c in enumerate(y)) for y in sites]
data=[tuple(rng.randrange(-7,8) for d in range(4)) for _ in sites]
groups=[[] for _ in range(81)]
for c,y in zip(parent,data):groups[c].append(y)
check('ternary geometry',all(len(g)==81 for g in groups))
def sums(rows):return tuple(map(sum,zip(*rows)))
means=list(map(sums,groups))
root=sums(means)
check('consistent means',root==sums(data))
for i,j in product(range(4),repeat=2):
    x=sum((81*row[i]-means[k][i])*(81*means[k][j]-root[j])
          for k,row in zip(parent,data))
    check('orthogonal details',x==0)
    total=81**4*sum(r[i]*r[j] for r in data)
    low=81**2*root[i]*root[j]
    middle=81*sum((81*m[i]-root[i])*(81*m[j]-root[j]) for m in means)
    high=81**2*sum((81*y[i]-means[k][i])*(81*y[j]-means[k][j])
                     for k,y in zip(parent,data))
    check('full Gram decomposition',total==low+middle+high)
# The entries encode off-diagonal quaternionic spin components /64.
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def entry(y,s):
    a,b,c,d=y
    return ((a,b),(a,-b),(c,d),(c,-d),(-c,d))[s]
# Descendant sums for complex mixed moments. The dynamic program
# uses each site at most once and keeps repeated parent factors.
for cells in ((None,None),(None,7,7),(None,None,7,11),(None,None,7,7,29),(2,2,2,2,2)):
    q=len(cells)
    nchoices=prod(81**2 if t is None else 81 for t in cells)
    target=(1,0)
    for s,t in enumerate(cells):target=mul(target,entry(root if t is None else means[t],s))
    coeff=[(0,0)]*(1<<q);coeff[0]=(1,0)
    ways=[0]*(1<<q);ways[0]=1
    for k,y in zip(parent,data):
        choices=[(1<<j,entry(y,j)) for j,t in enumerate(cells) if t in (None,k)]
        if not choices:continue
        for m in reversed(range(1<<q)):
            if not ways[m]:continue
            for bit,z in choices:
                if not m&bit:
                    ways[m|bit]+=ways[m]
                    coeff[m|bit]=add(coeff[m|bit],mul(coeff[m],z))
    lost=nchoices-ways[-1]
    check('collision probability',0<=81*lost<=comb(q,2)*nchoices)
    diff=[x-y for x,y in zip(target,coeff[-1])]
    check('discarded mixed moment',sum(x*x for x in diff)<=(lost*64**q)**2)
# A thermal translation on hopping links and whole intermediate cells.
def s(x,N):return (-1 if x//N%2 else 1)
for n in (32,96,288):
    for w in (1,3,9):
        N=n*w
        for shift in (-n-1,-2,-1,0,1,7,n+2):
            a=w*shift
            for x in range(N):
                y=(x+a)%N
                check('cell signs',s(x+a,N)==s((x//w)*w+a,N))
                if any(s(y+d,N)!=s(x+d,N)*s(x+a,N)*s((x+d)%N+a,N) for d in (-1,1)):
                    raise ArithmeticError
                if y//w!=(x//w+shift)%n:raise ArithmeticError
# Recover a nonconstant quaternionic spin field and retain the parent-child contraction.
I=sp.I
E=sp.Matrix([[0,1],[-1,0]])
J=sp.diag(E,E)
chi=sp.diag(1,1,-1,-1)
C=-J*chi
R=sp.Rational
kron=sp.kronecker_product
def spin(t,den):
    a,b,c,d=t
    U=sp.Matrix([[a+I*b,c+I*d],[-c+I*d,a-I*b]])/(64*den)
    return sp.eye(4)/2+sp.Matrix([[sp.zeros(2),U],[-U.H,sp.zeros(2)]])
def covariance(H,n,mu):return (-(sp.eye(4)/2+n*H/mu)*C.inv()).expand()
mu=R(13,7)
n=32
HX=spin(root,81**2)
Hchild=[spin(x,81) for x in means]
check('quaternionic average',sum(Hchild,sp.zeros(4))==81*HX)
KX=kron(covariance(HX,n,mu),sp.eye(3))
Kp=-kron(C.inv(),sp.eye(3))/3
pair=None
for j,Y in enumerate(Hchild):
    check('quaternionic reality',Y*J==J*Y.conjugate() and Y.H==chi*Y*chi)
    diag=((Y+Y.H)/2-Y.H*Y).expand()
    check('disk',diag==diag[0,0]*sp.eye(4) and diag[0,0]>0)
    k=covariance(Y,3*n,mu)
    check('recover entries',k.T==-k and (-mu*(k*C+sp.eye(4)/2)/(3*n)).expand()==Y)
    KY=kron(k,sp.eye(3))
    for color in range(3):
        ids=[3*i+color for i in range(4)]
        check('fixed color',KY.extract(ids,ids)==k)
    U=sp.eye(3) if not j else sp.Matrix([[3,-4,0],[4,3,0],[0,0,5]])/5
    Q=kron(sp.eye(4),U)/9
    Kp+=Q*KY*Q.T/3
    if j==0:
        pair=Q*KY/sp.sqrt(3)
        check('mixed transpose',(-pair.T-KY*Q.T/sp.sqrt(3)).expand()==sp.zeros(12))
        check('mixed source survives',pair[0,3]!=0)
check('exact parent',Kp.expand()==KX)
check('independent sampling fails',sp.expand(pair[0,3]-kron(covariance(Hchild[0],3*n,mu),sp.eye(3))[0,3]/(9*sp.sqrt(3)))==0)
# Probe every pair and compare the spin extraction after reversing their order.
for u,v in product(range(12),repeat=2):
    check('word order',KX[u,v]==-KX[v,u])
# Finite contact propagated before taking limits at a common fine cutoff.
for n in (32,96,288):
    for b in (3,9,81):
        m=mu/(n*b)
        child_c=(1-R(3,b))/2
        parent_c=(1-R(1,b))/2
        check('finite noise',R(1,3)+child_c/3==parent_c)
        check('finite mean',(1/(m*R(b,3)))/3==1/(m*b))
# Thermal test 1-2s times a spatial factor 6x(1-x), paired with 1-2s.
# A piecewise constant complex spin matrix is sampled on a 32-cell partition.
profile=[spin(means[j],81) for j in range(32)]
def integ(t):return t-2*t**2+R(4,3)*t**3
exact=sp.zeros(4)
for j,Y in enumerate(profile):
    exact-=Y*C.inv()*(integ(R(j+1,32))-integ(R(j,32)))/mu
check('nonzero smearing',exact[0,1]==-1/(6*mu) and exact[0,2]!=0)
for n in (32,96,288,864):
    w=n//32
    timeweights=[sum((1-R(2*k,n))**2 for k in range(w*j,w*(j+1)))/n for j in range(32)]
    space=sum(6*R(x,n)*(1-R(x,n)) for x in range(n))/n
    check('thermal sum',sum(timeweights)==R(1,3)+R(2,3*n*n))
    check('spatial sum',space==1-R(1,n*n))
    for b in (3,27,243):
        m=mu/(n*b)
        c=(1-R(1,b))/2
        sampled=sp.zeros(4)
        direct=sp.zeros(4)
        for j,Y in enumerate(profile):
            sampled-=space*timeweights[j]*(c*sp.eye(4)/n+Y/mu)*C.inv()
            direct-=space*n**4*timeweights[j]*(c*sp.eye(4)+Y/(b*m))*C.inv()/n**5
        check('physical counting rows',(direct-sampled).expand()==sp.zeros(4))
        gap=(sampled-exact).expand()
        check('uniform test error',sum((x*x.conjugate()).expand() for x in gap)<=R(100,n*n))
        check('contact price',sampled[0,1]==-space*sum(timeweights)*(c/n+1/(2*mu)))
# A rational majorant of the moving-grid estimate, t=u^2 and e^(-t/2)<=2^(-t/2).
for h in (0,2,4,8,12):
    for u in (32,64,128,256,512):
        t=u*u
        star=32*3**u
        n=32
        while n<=t:
            k=star//n
            check('nested',k*n==star and 1<=k<=2**t)
            check('radius powers',n**(2*h+4)*F(1,k*k)==F(n**(2*h+6),star*star))
            check('expanded price',n**(2*h+4)*k**(2*h+4)==star**(2*h+4))
            check('row factors',n**(3*h//2)*n**(h//2)==n**(2*h))
            n*=3
        if u>=256:
            check('contact and rotation margin',t**(2*h+6)*t<star**2)
            check('intermediate margin',star**(2*h+4)*t<2**(t//2))
            check('pressure margin',880*4*star.bit_length()<2**t)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
