# Independent technical review of massless terminal transport

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(8) for the stated thermal family, uniformly for $0\le m\le1$. Vacuum variation is controlled at each origin. A fixed signed source and a separately normalized fixed terminal word have the stated control averaged over the test origin. The full winding-class distribution, the aligned top-weighted test, a uniform upper bound on the physical top ratio and reentry of the complete blocked interaction are unresolved here.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bfdc074abab528b60e4b8c2054aff93025262e40) `bfdc074abab528b60e4b8c2054aff93025262e40` has sole parent `ae0339fd33e568e5265b5793afbb495a1001e06b`. Input main `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. The first two files are the only additions at the submitted revision. I checked that the clipped theorem's blob matches `d60c961bd7e1dedecddad16c665f0a551599f147`. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` |
| `check_massless_terminal_transport_dec12.py` | `32b052950442566f080f4ee3678ad63ddeffe1c5` |
| `directional_haar_concentration_dec12.md` | `e7bd58ee28fb09a1d3b6104161017042353ad860` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` |
| `../joint65_20261211/overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../joint65_20261211/physical_1212/terminal.md` | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |

## Change of law and choice of tests

The cited pressure estimate uses the same $N=32\cdot3^j$, collar, positive exponent, half overlap and actual $Z_m$. The orientation has $\operatorname{Pf}(C)=1$. Continuation to $m=1$ fixes $p_m>0$ for positive mass by the singular lower bound $m$ on this interval. The polynomial limit gives $p_0\ge0$. Positivity of the integral at zero is also implied by the pressure theorem. The clipping bound $0\le p_m\le C_m(u)$ holds on every admitted field, including the kernel strata. The only change in (3) is Cauchy–Schwarz under $\mathbb P_{\rm g}$, with the factor $Z_{\rm g}/Z_m$ retained. No vacuum density is inverted.

With the concentration excess $C'_K\sqrt{d\log(2v)}\,\beta^{-1/440}$, the exponent from the square of that excess is

$$
 \frac{V(C'_K)^2 d\log(2v)\,\beta^{-2/440}}
      {d\beta\log(2v)}
 =(C'_K)^2 V\beta^{-221/220}=(C'_K)^2 Vs .
$$

If the excess exceeds two the event is empty after enlarging $C_K$. Otherwise the logarithm in (3) is bounded above by
$[C-c(C'_K)^2/2]Vs+\tfrac12\log C_{\rm tail}$, with $C_{\rm tail}$ the concentration prefactor. Since $Vs$ diverges, a fixed $C'_K$ gives (4). Also $e^{-KVs}=o(\beta^{-1/440})$, uniformly in the grid.

For probability laws at each origin the Hahn positive set of $\rho_x-A_\mu^*\rho_x$ attains $d_{\rm TV}$ since that signed mass is zero. These finitely many Borel indicators can all be fixed from the laws first. The average of their differences in expectation is at most the expectation of the absolute average, bounded by $C_K\eta+2e^{-KVs}$. Restoring a translated time seam uses scalar signs on the full twelve components at each site. Its determinant is one, as is the determinant of a permutation of the twelve-dimensional site blocks. Both transformations commute with $C$ and intertwine the overlap functional calculus. Hence the Pfaffian, including its zeros, and the gauge integral are translation invariant. The transverse variables undergo an invertible relabeling. This proves (1) at every origin.

## Signed variation and the terminal word

For real $\nu$ choose the Hahn sign at each origin instead. Put $\overline F$ equal to the resulting average from the concentration theorem. The signed variation **mass** in (5) satisfies

$$
 \frac1V\sum_{x\ \mathrm{origins}}\|\nu_x-A_\mu^*\nu_x\|
  =\int\overline F\,d\nu
  \le C_K\eta\|\nu\|+2L e^{-KVs}.
$$

This equality uses one fixed microscopic weight $J$ for all test translations. For complex $J$ the two sign families may have different exceptional sets. Each costs at most $2L e^{-KVs}$, and $\|\Re\nu\|+\|\Im\nu\|\le\sqrt2\|\nu\|$. Enlarging $C_K$ gives (5).

For $2a$ unit rows, the exact undivided maximum $W_a$ deletes the $a$ smallest skew pairs. Multiplying by $u^a$ bounds the result by the clipped product even when zero pairs remain. Hence $L=\beta^a$, with $4L e^{-KVs}\le4e^{-KVs/2}$ in the stated degree range.

The original centered covariance gives $c_b=(1-b^{-1})/2$ and the squared physical mean factor is $1/b$. The skew update thus has coefficient $(bc_b)^{-1}$. Expansion over the $r/2$ orthogonal chiral pairs has nonnegative coefficients by multiaffinity and the accretive continuation. In particular its constant coefficient gives the lower bound. For the upper bound the coefficient of order $a$ is bounded by $\binom{r/2}{a}W_a$, so

$$
 3^{-r/2}p_0\le c_b^{r/2}p_0\le T_b
 \le c_b^{r/2}\left(1+\frac{\beta}{bc_b}\right)^{r/2} C_0(u).
$$

Here $r$ is fixed and $\beta/b$ is bounded on the terminal sequence. The coordinate bound $|I_J|\le2^r3^{r/2}T_b$ keeps the original contacts. For the probability proportional to $T_b$ divide (5) by its mass in vacuum units, at least $3^{-r/2}$, and halve the variation mass. This uses only the lower bound on that mass. The proof permits $p_0=0<T_b$.

## Disintegration and winding variables

For a path the next frame is determined from the current frame and the next rotated edge by a Haar-preserving translation. For a circle this change of variables uses the first $n-1$ rotated edges and the initial frame. The ordered product is conjugated by that frame and the last edge is forced by left division. The same bijection holds for $n=2$. For a fundamental trace $t\in[-2,2]$, a Borel class representative is the diagonal matrix with entries $e^{\pm i\arccos(t/2)}$. Uniform conjugation gives a measurable probability kernel, including the two central classes.

Adding the recorded classes to $(W_x,U_{\ne\mu})$ preserves variation since the projection back is an inverse on the image. The resulting laws on $(W_x,Y)$ have a common $Y$ marginal. The Radon–Nikodym densities with respect to their sum restrict to conditional densities almost everywhere by disintegration on a countable generating algebra. Integrating half their absolute difference gives exactly (2). This is a mean conditional estimate.

In a graph, each other directional list is a function of the transverse links. Projection contracts variation. Telescoping the four independent directional kernels gives (6) even where vertices coincide. The composed kernel reconstructs from $\pi$ alone and preserves those classes. Reconstruction followed by $\pi$ is the identity on class laws. Thus the variation between reconstructed vacuum and Haar laws equals their class variation. The triangle inequality and contraction under $\pi$ give (7) without factorizing the vacuum class law.

For the full graph $v=d=n^4$ in each direction. The square of the last error term is bounded by $C n^4\log(2n)\beta^{-1/220}$. The stated growth condition forces this to zero and $b/[\beta\log(2n)]$ to diverge since $N$ grows exponentially in $\beta$ within the specified bounds. With fixed $v$ use $d\le v^2$ instead.

For product Haar, disjoint straight windings are independent. With $t=2\cos\theta$, the radial measure $2\sin^2\theta\,d\theta/\pi$ pushes forward to $\sqrt{4-t^2}\,dt/(2\pi)$. A nondegenerate rectangle with both sides shorter than the period has no full straight winding. Its product under the comparison law is Haar by conditioning on all but one edge. The chord is $2\sin(\theta/2)$, giving the probability in (8) by integration from zero to $\varphi$, including the endpoints. Nontrivial normalized characters have Haar integral zero and modulus at most one, giving the factor two for the probability convention.

## Exact replay

The submitted checker passed 8,100 tests. My independent checker passed **11,626** assertions. It tests conditional variation with correlated cycles, fixed signed and complex weights, and the separate Hahn signs. A finite skew model tests the contact kernel by direct Grassmann complements with two copies for the charge orientation, including exact kernels and the mass continuation. The model tests the algebraic identities. The physical pressure estimate and continuous disintegration are analytic inputs and arguments above.

~~~sh
git show bfdc074abab528b60e4b8c2054aff93025262e40:n1/research/overlap_adjoint_20261205/check_massless_terminal_transport_dec12.py | python3 -I -B -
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
# Cycles of period two and open paths, including fixed first frame.
from functools import lru_cache
import sympy as sp
def cls(w):return min(prod([inv[g],w,g]) for g in G)
tag=[cls(mul(*w)) for w in H]
fib={y:[i for i,label in enumerate(tag) if label==y] for y in set(tag)}
for i,w in enumerate(H):
    count0=Counter(idx[apply(w,h)] for h in H)
    fiber=fib[tag[i]]
    check('orbit',set(count0)==set(fiber) and set(count0.values())=={size//len(fiber)})
    for g in G:
        z=[apply(w,(g,h)) for h in G]
        check('initial frame',{u for u,v in z}==set(G))
        check('solve final',all(v==prod([inv[u],inv[g],*w,g]) for u,v in z))
for length in (1,2,3):
    w=rng.choices(G,k=length)
    root=rng.choice(G)
    images=set()
    for h in product(G,repeat=length):
        f=(root,)+h
        images.add(tuple(prod([inv[f[j]],w[j],f[j+1]]) for j in range(length)))
    check('open path',len(images)==len(G)**length)
# Two correlated complete circles sharing a vertex. Each directional
# average is computed with integer multiplier size. TV is halved only
# for probabilities. Missing probabilities and zero weights are allowed.
def avg(arr):
    out=[[0]*size for _ in H]
    for row in fib.values():
        for j in range(size):
            m=(size//len(row))*sum(arr[i][j] for i in row)
            for i in row:out[i][j]=m
    return out
def transpose(arr):return [list(z) for z in zip(*arr)]
def other(arr):return transpose(avg(transpose(arr)))
def l1(a,b,sa=1,sb=1):
    return sum(abs(sa*x-sb*y) for u,v in zip(a,b) for x,y in zip(u,v))
for shift in range(6):
    mass=[[int((i+2*j+shift)%5!=0)*((1+int(tag[i]==tag[j]))*rng.randrange(11))
           for j in range(size)] for i in range(size)]
    Z=sum(map(sum,mass))
    H1=avg(mass)
    H2=other(mass)
    both=avg(H2)
    check('independent kernels',both==other(H1))
    cond=0
    for row in fib.values():
        for j in range(size):
            m=sum(mass[i][j] for i in row)
            positive=sum(max(len(row)*mass[i][j]-m,0) for i in row)
            cond+=(size//len(row))*positive
    d1=l1(mass,H1,size)
    d2=l1(mass,H2,size)
    check('conditional TV',2*cond==d1)
    check('telescoping',l1(mass,both,size**2)<=size*(d1+d2))
    Haar=[[Z]*size for _ in H]
    small=0
    for a,b in product(fib.values(),repeat=2):
        bucket=sum(mass[i][j] for i in a for j in b)
        small+=abs(bucket*size**2-Z*len(a)*len(b))
        check('joint classes',all(both[i][j]*len(a)*len(b)==bucket*size**2
                                   for i in a for j in b))
    check('variation equality',small==l1(both,Haar))
    check('winding residual',0<=l1(mass,Haar,size**2)-small<=l1(mass,both,size**2))
# Fixed complex source, varying observations and independent Hahn
# signs for its two real components. Denominator cancels in the tests.
risks=set()
for trial in range(16):
    atoms=range(51)
    norm=[rng.randrange(1,7) for _ in atoms]
    mu=[rng.randrange(1,8) for _ in atoms]
    phase=rng.choices([(3,4),(-3,4),(0,5),(-4,-3),(4,-3),(5,0)],k=len(atoms))
    clip=[5*n+rng.randrange(8) for n in norm]
    J=[[p[c]*n for p,n in zip(phase,norm)] for c in (0,1)]
    origins=[[(rng.randrange(size),rng.randrange(3)) for a in atoms] for _ in range(11)]
    total=sum(5*n*r for n,r in zip(norm,mu))
    components=0
    exceptional=[]
    massL1=0
    for part in J:
        components+=sum(abs(p)*r for p,r in zip(part,mu))
        summed=[0]*len(atoms)
        tv=0
        for maps in origins:
            w=[[0]*3 for _ in H]
            for a,(i,j) in enumerate(maps):w[i][j]+=part[a]*mu[a]
            val=0
            tests=[[0]*3 for _ in H]
            for row in fib.values():
                for j in range(3):
                    x=sum(w[i][j] for i in row)
                    diff={i:len(row)*w[i][j]-x for i in row}
                    sg={i:int(d>0)-int(d<0) for i,d in diff.items()}
                    factor=size//len(row)
                    val+=factor*sum(map(abs,diff.values()))
                    for i in row:tests[i][j]=size*sg[i]-factor*sum(sg.values())
            f=[tests[i][j] for i,j in maps]
            check('Hahn sign',sum(x*p*r for x,p,r in zip(f,part,mu))==val)
            summed=[x+y for x,y in zip(summed,f)]
            tv+=val
        A=len(origins)*size
        risk=sum(clip[a]*mu[a] for a in atoms if 8*abs(summed[a])>13*A)
        risks.add(risk)
        exceptional.append(risk)
        check('clipped second moment',risk**2<=sum(x*x*r for x,r in zip(clip,mu))
               *sum(mu[a] for a in atoms if 8*abs(summed[a])>13*A))
        check('full norm',tv==sum(x*p*r for x,p,r in zip(summed,part,mu)))
        massL1+=tv
    check('complex weights',components**2<=2*total**2)
    check('two exceptional sets',8*massL1<=A*(13*components+32*max(exceptional)))
check('exceptional choices',len(risks)>1)
check('tail exponent',1+Q(2,440)==Q(221,220))
# Two identical copies give both fine and coarse charge Pfaffians +1.
# Work in one copy, with 8 fine and 4 coarse coordinates.
E=sp.Matrix([[0,1],[-1,0]])
C=sp.diag(-E,E)
Cf=sp.diag(C,C)
I=sp.eye(4)
O=sp.zeros(2)
X=sp.Matrix([[O,sp.eye(2)],[-sp.eye(2),O]])
def pf(A):
    @lru_cache(None)
    def p(ids):
        if not ids:return sp.S.One
        i=ids[0]
        return sum(((-1)**(j-1))*A[i,ids[j]]*p(ids[1:j]+ids[j+1:])
                   for j in range(1,len(ids)) if A[i,ids[j]]!=0)
    return p
def value(A):return pf(A)(tuple(range(A.rows)))
check('charge',(value(C),value(Cf))==(-1,1))
R=sp.Rational
unit=[(R(0),R(1)),(R(3,5),R(4,5)),(R(5,13),R(-12,13)),(R(1),R(0))]
for ((a,h),(z,y),(r,s)) in product(unit,repeat=3):
    D=sp.diag(a*a*I-a*h*X,z*z*I-z*y*X)
    Qb=sp.Matrix.hstack(r*I,s*I)
    P=Qb.T*Qb
    check('circle and rank',D.T*D==(D.T+D)/2 and Qb*Qb.T==I)
    p0=value(Cf*D)
    check('vacuum',p0==a*a*z*z)
    for mass in (R(0),R(1,13),R(5,6),R(1)):
        actual=value(Cf*(mass*sp.eye(8)+(1-mass)*D))
        check('positive continuation',actual==(mass**2+(1-mass**2)*a**2)
                                          *(mass**2+(1-mass**2)*z**2))
    def poly(t):return value(Cf*(D+t*P))
    c1=(poly(1)-poly(-1))/2
    c2=poly(1)-c1-p0
    check('pair positivity',p0>=0 and c1>=0 and c2>=0)
    for beta in (2,5,19):
        u=R(1,beta)
        vals=sorted([a]*4+[z]*4)
        clip=sp.prod(max(x,u) for x in vals)
        for j in range(len(vals)+1):
            check('skew-pair maximum',sp.prod(vals[j:])<=beta**j*clip)
        for root in (3,9):
            b=root*root
            c=R(b-1,2*b)
            t=1/(b*c)
            top=c**2*poly(t)
            check('exact tilt',poly(t)==p0+t*c1+t*t*c2)
            check('contact bounds',c**4*p0**2<=top**2<=c**4*(1+beta*t)**4*clip)
            if beta!=5:continue
            # Direct Grassmann complements for a joint contact kernel.
            mix=-Qb.T*C/(c*root)
            whole=sp.Matrix([[Cf*(D+t*P),mix],[-mix.T,C/c]])
            check('full skew',whole==-whole.T)
            coeff=pf(whole)
            check('noise normalization',c**2*coeff(tuple(range(12)))==-p0)
            check('top word',c**2*coeff(tuple(range(8)))==top)
            for mask in range(16):
                ids=tuple(range(8))+tuple(8+j for j in range(4) if not (mask>>j)&1)
                val=c**2*coeff(ids)
                check('coordinate coefficient',abs(val)<=2**4*3**2*top)
            check('kernel detection',(top>0)==(sp.Matrix.vstack(D,Qb).rank()==8))
# Actual signed translation along an antiperiodic cyclic axis.
for n in (2,4,6,8,32):
    shift=sp.zeros(n)
    for i in range(n):shift[i,(i+1)%n]=1 if i<n-1 else -1
    check('antiperiodicity',shift**n==-sp.eye(n))
    for j in range(n):check('spin-color orientation',(shift**j).det()**12==1)
theta=sp.symbols('theta',real=True)
cdf=(theta-sp.sin(2*theta)/2)/sp.pi
check('radial derivative',sp.trigsimp(sp.diff(cdf,theta)-2*sp.sin(theta)**2/sp.pi)==0)
check('radial endpoints',cdf.subs(theta,0)==0 and cdf.subs(theta,sp.pi)==1)
for dim in range(2,36):
    check('character',sp.integrate(sp.sin(theta)*sp.sin(dim*theta),(theta,0,sp.pi))==0)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
