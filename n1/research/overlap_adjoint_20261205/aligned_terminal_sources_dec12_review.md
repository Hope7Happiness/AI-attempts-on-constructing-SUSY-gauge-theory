# Independent technical review of aligned terminal overlap sources

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(9) at the stated fixed terminal resolution, including the same-origin top in its own units for $m=\mu/N$ with fixed $\mu>0$. The varying-width version (2) retains $\mathcal A$. The coefficient estimate (1) requires $Nm\ge\mu_0>0$. Neither a massless ratio nor a uniform bound as the terminal rank increases follows.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1f16729e649c301c792d1d18f56cf4205ca50539) `1f16729e649c301c792d1d18f56cf4205ca50539` has sole parent `58aa2ee6366091a50d1654a9fca5940d8cb8df5f`. Input main `a12e81edfbcd431d654f358c5e98c66e9dcae058`. Only the first two files were added. The arbitrary-row theorem matches the parent and the vacuum theorem matches `6e613ac6c16baa59f1fc7128524c65043cb9a33b`. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `aligned_terminal_sources_dec12.md` | `53862f8fbdf030ed1c15edc498af6c62cd93eeda` |
| `check_aligned_terminal_sources_dec12.py` | `3447a93f2f02565df5dce5f44bf8437278160360` |
| `overlap_arbitrary_rows_dec12.md` | `aef30e8778451c3777519b40004ed4cee4d90f24` |
| `overlap_source_signs_dec12.md` | `47a8dc5385bcc85e35d34b62880f32ca896d5eb1` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `terminal_link_vanishing_mass.md` | `42ac64bb7f334022a2483bfa0c0718c13972389f` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` |

## Ordered mixed-resolution reading

The physical one-step kernel has precision $3C$ with positive exponent, so its centered contraction is $-C^{-1}/3$. Composition multiplies the previous covariance by $1/3$ and adds the new one, giving $c_b=(1-b^{-1})/2$. When $b_i\le b_j$ the successive coisometry from level $i$ to level $j$ is $Q_{b_j}Q_{b_i}^T$. The earlier noise propagates into the later row with dilation $\sqrt{b_i/b_j}$. All subsequent independent noises have zero cross contraction with it. Thus the cross term is

$$
 -c_{b_i}\sqrt{b_i/b_j}\,
 f_i C_i^{-1} Q_{b_i} Q_{b_j}^T f_j^T
 =-c_{b_i}\sqrt{b_i/b_j}\,q_i C^{-1} q_j^T,
$$

where $C_i$ denotes the charge on level $i$. Skew transposition gives the other order. For $b_i=1$ the contact vanishes. The formula uses the actual composed tree and the transpose on the second row even for complex coefficients.

Odd readings vanish. Each even assignment is the product of the mean and noise Pfaffians with the sign of the permutation placing the mean rows first in relative order. With $2l$ mean rows the fine factors $b_i^{-1/2}$ give exactly the prefactor of (4) after extracting $m^l$. The norm of the scaled covariance $-m(CD_m)^{-1}$ is at most one, and each noise coefficient has magnitude at most $1/2$. The number of assignments and pairings depends only on $h$. Since every term is linear in each row, telescoping the row replacements yields (5) with the same product $\mathcal A$. No new coisometry of the truncated rows is needed.

## One deterministic interval

The powers of three defining $a$ satisfy

$$
 a^{2h+2}\le\beta^{1/440}<(3a)^{2h+2}.
$$

In particular $a$ grows as a positive power bounded below by $\beta^{1/(440(2h+2))}/3$. For fixed $h$ the largest divisor needed is $a^{2h+1}\le \beta^{1/440}\le b$ eventually. Consecutive open intervals meet only at an excluded common endpoint of their closures. Among $h+1$ intervals one avoids all $h$ widths, so $L\ge b/a^{2h+1}\ge b\beta^{-1/440}$. An endpoint width belongs to one of the two allowed ranges in (6).

Within any width-$b_i$ subcell the site weights squared are all $b_i^{-4}$ times the squared norm of that cell's row. For $b_i\ge aD_*$ the last $D_*$ longitudinal positions intersect only the final subcell in the longitudinal direction, costing at most $D_*/b_i\le1/a$ of its squared weight. A surviving path is monotone and ends before those positions. For $b_i\le L$, both the interval boundaries and every translated cell boundary lie on the width-$b_i$ grid in the longitudinal direction. Removing those endpoints removes whole subcells. All retained paths avoid the selected link starts.

The small-width deleted squared weights sum to at most one per row over the $a$ disjoint candidate intervals. Minimizing their expected sum fixes a single interval before any sign sampling. Including the large widths, the expected sum of squared losses is at most $2h/a$, so the expected sum of losses of norms is at most $\sqrt2 h/\sqrt a$. This proves (7) and its absorption in the stated rate. The proof uses a separate deterministic choice for each fixed test and law, with uniform bounds.

## Common exterior and translated tests

Each translated observable includes the source and its same-origin gauge products. Transverse translation preserves the longitudinal partition. The compensating site signs for a thermal seam act on twelve coordinates apiece with unit Jacobian, preserving the row norms and all contact terms. Hence the original expectations agree and the same deterministic interval achieves the same deletion bound on each translate.

The $p=(b/3)^3$ transverse offsets are distinct modulo $b$. Distinct offsets are separated by at least three in some transverse coordinate modulo $b$, also for different coarse starts and wraps. Along a single chosen line consecutive collinear links share no plaquette. Other parallel products use disjoint positive links, and all other directions of fine links belong to the exterior. Since the deletion excludes every longitudinal start in the common interval, the retained rows and noise pairings are functions of this common exterior even across the translated tests.

The Haar telescoping difference for each designated terminal word has modulus at most two. Its product with a fixed retained noise pairing, divided by two, is bounded by one and centered in that word. Both real and imaginary parts satisfy the arbitrary-row hypotheses. With the previous cutoff $k_0=\lceil p\beta^{-1/880}\rceil$,

$$
 p=\frac{V}{27\cdot32^4 b},\qquad
 \frac{k_0 L}{\beta}\ge\frac{V\beta^{-1-3/880}}{27\cdot32^4},\qquad
 \frac{k_0 L}{\beta p}\ge b\beta^{-1-3/880}.
$$

The first lower bound dominates the pressure exponent $V\beta^{-1-4/880}$ and the second diverges. Also $p\ge\beta$ and $L/\beta$ dominates $\log(4\beta)$ eventually. Thus the sign-comparison hypotheses hold for every fixed mean degree. Taking the expectation of the absolute translated average bounds the absolute value of its expectation. Reinstating (5)–(7) and summing over the fixed pairing and word lists proves (2).

For deterministic source rows the transverse arguments may include every other terminal direction. Four successive Haar averages preserve the test norm. At $b_i=b$ and $Nm\ge\mu_0$, $\mathcal A\le(1+\sqrt{32/\mu_0})^h$. Taking the maximum over $h\le r$ and ordered coordinate subsets is legitimate at fixed $r=12\cdot32^4$, proving (1) for the variation mass.

## Oriented top and variation

The ordered top extracts the constant coefficient of the full kernel in its retained variables. This gives the factor $c_b^{r/2}$ and the shift $(bc_b)^{-1}Q_b^TQ_b$. The shift is real, spin trivial and positive semidefinite. Since $\operatorname{Re}D_m\ge m1$, continuation in its strength preserves invertibility and the real positive Pfaffian. The square of the Pfaffian ratio followed by the rectangular determinant identity gives precisely the determinant in (8).

For the half-overlap, an operator calculation yields

$$
 \operatorname{Re}D_m-D_m^\dagger D_m
 =m(1-m)(1-D^\dagger D)
 =m(1-m)(1-D)^\dagger(1-D)\ge0 .
$$

Conjugating by $D_m^{-1}$ gives $\operatorname{Re}D_m^{-1}\ge1$. Coisometry therefore bounds the least singular value of the terminal matrix in (8) below by $c_b+1/b$, and its norm is at most $c_b+1/(bm)$. Since $c_b+1/b=(1+b^{-1})/2$, the normalized top has integral at least $2^{-r/2}$ in vacuum units. Dividing (1) by this lower bound gives the top result in its own units.

At positive mass the fixed-field reading is integrable, so its pushforward is absolutely continuous with respect to the terminal vacuum pushforward. The mass norm of the difference from $\nu_J(1)$ times that vacuum is bounded by (1) plus $|\nu_J(1)|$ times the vacuum variation mass. The latter is twice the event distance in the cited vacuum theorem. The uniform word bound controls the scalar $|\nu_J(1)|$. This proves (9) without any fiberwise lower estimate, and uses the lower physical mass bound exactly where required.

## Exact replay

The submitted checker passed 85,419 tests. My independent checker passed **44,946** assertions. It compares noncommuting transports on all $9^4$ endpoints with the actual nested route, tests interval and wrap geometry, evaluates a direct three-level Berezin integral with complex rows for all even subwords of six slots, and verifies the top identity and determinant bounds for a noncommuting projection. The finite examples check algebra and geometry separately. The rate follows from the analytic estimates.

~~~sh
git show 1f16729e649c301c792d1d18f56cf4205ca50539:n1/research/overlap_adjoint_20261205/check_aligned_terminal_sources_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
from math import prod,comb,factorial
from random import Random
import sympy as sp
count=Counter()
def check(name,ok):
    if not ok:raise AssertionError(name)
    count[name]+=1
i=sp.I
E=sp.Matrix([[0,1],[-1,0]])
J=sp.diag(E,E,E,E)
chir=sp.diag(1,1,-1,-1,1,1,-1,-1)
C=-J*chir
U=sp.Matrix([[3,4*i],[4*i,3]])/5
K=sp.Matrix([[sp.zeros(2),U],[-U.H,sp.zeros(2)]])
D=sp.diag(0,0,1,1,(sp.eye(4)+K)/2)
check('half circle',D.H*D==(D+D.H)/2)
check('reality',D*J==J*D.conjugate() and D.T*C==C*D)
check('orientation',J.det()==1 and J**2==-sp.eye(8))
check('chiral kernel',D.nullspace()==[sp.eye(8)[:,0],sp.eye(8)[:,1]])
rng=Random(99050)
# Proper signed permutations act as three-color adjoint transports.
unit=(1,2,3)
rotations=(unit,(2,-1,3),(1,3,-2),(-3,2,1),(2,3,1))
def mul(P,Q):return tuple((1 if i>0 else -1)*P[abs(i)-1] for i in Q)
check('noncommuting',mul(rotations[1],rotations[2])!=mul(rotations[2],rotations[1]))
def step(x,d,w=1):
    return tuple(y+w*int(j==d) for j,y in enumerate(x))
def fine(x,d):
    return rotations[(sum((j+2)*u*u for j,u in enumerate(x))+d+1)%len(rotations)]
def coarse(x,d):return mul(mul(fine(x,d),fine(step(x,d),d)),fine(step(x,d,2),d))
def level(root,target,w,g):
    P=unit
    x=root
    for d in range(4):
        while x[d]<target[d]:
            P=mul(P,g(x,d))
            x=step(x,d,w)
    if x!=target:raise ValueError
    return P
# Recursive path, independent of the three-link coarse product routine.
def direct(y,w,root):
    x=root
    P=unit
    while w>1:
        w//=3
        for d in range(4):
            l=(y[d]-root[d])//w%3
            for _ in range(l*w):
                P=mul(P,fine(x,d))
                x=step(x,d)
    return x,P
changed=0
root=(0,0,0,0)
for y in product(range(9),repeat=4):
    z=tuple(x//3*3 for x in y)
    nested=mul(level(root,z,3,coarse),level(z,y,1,fine))
    end,P=direct(y,9,root)
    check('all nested paths',end==y and P==nested)
    if P!=level(root,y,1,fine):changed+=1
check('axial path differs',changed>0)
# All endpoint widths in small aligned ternary examples.
a=3
for h in range(1,5):
    b=3**(2*h+2)
    for exps in product(range(2*h+3),repeat=h):
        widths=[3**n for n in exps]
        levels=[b//a**(2*j) for j in range(h+1)]
        allowed=[d for d in levels if all(w<=d//a or w>=a*d for w in widths)]
        check('common interval',len(allowed)>0)
        check('scale',min(allowed)*a**(2*h)>=b)
# Exhaust all longitudinal positions, simultaneously for three widths.
b=3**8
widths=(3,3**6,b)
Dstar=b//3**4
length=Dstar//a
costs=[0]*a
for w in widths:
    for k in range(a):
        left=b-Dstar+k*length
        for x in range(b):
            lo=x//w*w
            discard=(x>=b-Dstar if w>=a*Dstar else left<=x<left+length)
            # The positive mu-link starts along a monotone path fill [lo,x).
            hit=max(lo,left)<min(x,left+length)
            if hit and not discard:raise ArithmeticError
        for lo in range(0,b,w):
            if w>=a*Dstar:
                lost=max(0,lo+w-max(lo,b-Dstar))
                if a*lost>w:raise ArithmeticError
            else:
                lost=max(0,min(lo+w,left+length)-max(lo,left))
                if lost not in (0,w):raise ArithmeticError
        check('retained paths',w<=length and length%w==0 or w>=a*Dstar)
    if w<=length:
        weights=[rng.randrange(1,101) for _ in range(b//w)]
        for k in range(a):
            left=b-Dstar+k*length
            costs[k]+=Q(sum(weights[left//w:(left+length)//w]),sum(weights))
check('minimum loss',a*min(costs)<=len(widths))
for b in (9,27,81,243):
    N=32*b
    for x,y in product(range(0,b,3),repeat=2):
        z=(x-y)%b
        check('wrap spacing',x==y or min(z,b-z)>=3)
    check('number of translates',27*32**4*b*(b//3)**3==N**4)
check('comparison exponents',Q(1,880)+Q(1,440)<Q(1,220))
check('terminal size',12*32**4==12582912)
def pf(A):
    @lru_cache(None)
    def rec(ids):
        if not ids:return sp.S.One
        r=A[ids[0],:]
        return sp.expand(sum((-1)**(j-1)*r[ids[j]]*rec(ids[1:j]+ids[j+1:])
                    for j in range(1,len(ids)) if r[ids[j]]!=0))
    return rec(tuple(range(A.rows)))
# A direct three-level Berezin integral with positive exponent.
# The two coisometries have orthogonal nontrivial mixing and preserve charge.
R=sp.Rational
kron=sp.kronecker_product
C0,C1,C2=[kron(sp.eye(n),E) for n in (4,2,1)]
Q3=kron(sp.Matrix([[3,4,0,0],[0,0,4,3]])/5,sp.eye(2))
Qnext=kron(sp.Matrix([[3,4]])/5,sp.eye(2))
Q9=Qnext*Q3
for Qb,Cb in ((Q3,C1),(Q9,C2)):
    check('coisometry',Qb*Qb.T==sp.eye(Cb.rows))
    check('charge compatibility',Qb*C0.inv()*Qb.T==Cb.inv())
levels=(1,3,9)
maps=(sp.eye(8),Q3,Q9)
S=sp.eye(14)
S[8:12,:8]=-Q3/sp.sqrt(3)
S[12:14,8:12]=-Qnext/sp.sqrt(3)
for m in (R(1,17),1):
    A=C0*sp.diag(m,m,1,1,m,m,1,1)
    G=(S.T*sp.diag(A,3*C1,3*C2)*S).expand()
    Z=pf(G)
    check('original normalization',Z==27*pf(A)>0)
    coarses=(0,8,12)
    rows=[]
    q=[]
    b=[]
    # Six ordered rows with nontrivial phases at all three resolutions.
    for j,l in enumerate((1,2,0,1,0,2)):
        f=sp.zeros(1,maps[l].rows)
        t=(j//3)%f.cols
        f[t]=R(3,5)
        f[(t+1)%f.cols]=4*i/5
        full=sp.zeros(1,14)
        full[:,coarses[l]:coarses[l]+f.cols]=f
        rows.append(full)
        q.append(f*maps[l])
        b.append(levels[l])
    c=sp.zeros(6)
    mean=sp.zeros(6)
    for u,v in product(range(6),repeat=2):
        x,y=sorted([b[u],b[v]])
        c[u,v]=(-(1-R(1,x))/2*sp.sqrt(R(x,y))*(q[u]*C0.inv()*q[v].T)[0]).expand()
        mean[u,v]=(-(q[u]*A.inv()*q[v].T)[0]/sp.sqrt(x*y)).expand()
    H=sp.Matrix.vstack(*rows)
    check('complete covariance',(-H*G.inv()*H.T).expand()==c+mean)
    check('mixed contact',any(b[u]!=b[v] and c[u,v]!=0 for u,v in product(range(6),repeat=2)))
    check('no conjugation',(-H*G.inv()*H.H).expand()!=c+mean)
    for mask in range(64):
        ids=[k for k in range(6) if mask>>k&1]
        n=len(ids)
        if n%2:continue
        M=H[ids,:]
        direct=Z if n==0 else (-1)**(n//2)*pf(sp.Matrix([[sp.zeros(n),M],[-M.T,G]]))
        included=0
        for t in range(1<<n):
            first=[ids[k] for k in range(n) if t>>k&1]
            other=[k for k in ids if k not in first]
            if len(first)%2:continue
            sg=(-1)**sum(x>y for x in first for y in other)
            included+=sg*pf(mean.extract(first,first))*pf(c.extract(other,other))
        check('all mean assignments',sp.expand(direct-Z*included)==0)
    # Top word at b=9 checked in the uncomposed integral.
    top=sp.eye(14)[12:14,:]
    direct=-pf(sp.Matrix([[sp.zeros(2),top],[-top.T,G]]))/27
    cb=R(4,9)
    check('direct top',direct==cb*pf(A+C0*Q9.T*Q9/(9*cb)))
# Full spin blocks with a complex half-circle sector. The projection
# does not commute with the full massive matrix for m<1.
I8,I16=sp.eye(8),sp.eye(16)
V=kron(sp.Matrix([[3,4],[-4,3]])/5,sp.eye(4))
X=kron(sp.Matrix([[3,4]])/5,I8)
D0=sp.diag(D,V*D*V.T)
Cfull=sp.diag(C,C)
check('orthogonal compression',X*X.T==I8)
check('massless kernel',D0.rank()==12)
check('actual charge',D0.T*Cfull==Cfull*D0 and X*Cfull==C*X)
for width in (3,9,27):
    cb=(1-R(1,width))/2
    for m in (R(1,32*width),R(1,7),1):
        A=m*I16+(1-m)*D0
        P=X.T*X
        check('noncommutation',(A*P==P*A)==(m==1))
        v=pf(Cfull*A)
        u=cb**4*pf(Cfull*(A+P/(width*cb)))
        W=(cb*I8+X*A.inv()*X.T/width).expand()
        check('top sign',v>0 and u>0)
        check('determinant ratio',(u/v)**2==W.det(method='domain-ge').expand())
        check('top bound',R(1,16)<=(cb+R(1,width))**4<=u/v<=(cb+R(1,width)/m)**4)
        # Compression of Re(A^{-1})-1 as a Gram matrix.
        Y=A.inv()*X.T
        H=((W+W.H)/2-(cb+R(1,width))*I8).expand()
        rhs=(m*(1-m)*Y.H*(I16-D0.H*D0)*Y/width).expand()
        check('inverse real part',H==rhs)
        check('circle contraction',((I16-D0).H*(I16-D0)).expand()==(I16-D0.H*D0).expand())
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
