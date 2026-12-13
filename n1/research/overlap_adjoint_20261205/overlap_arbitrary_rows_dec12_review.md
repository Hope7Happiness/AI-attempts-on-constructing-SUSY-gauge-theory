# Independent technical review of arbitrary overlap source rows

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(5) under the inherited word, exterior measurability and sign-comparison hypotheses, for fixed $l$. The bound controls the absolute value inside the expectation, including stacks of repeated rows. The covariance is the original positive-mass covariance multiplied by $m$, and the estimate retains $m^l$.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/58aa2ee6366091a50d1654a9fca5940d8cb8df5f) `58aa2ee6366091a50d1654a9fca5940d8cb8df5f` has sole parent `a1796863d37b1ab27f8149106ea8cb6e9429c988`. Input main `a12e81edfbcd431d654f358c5e98c66e9dcae058`. Only the first two files were added. The sign theorem matches the parent. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `overlap_arbitrary_rows_dec12.md` | `aef30e8778451c3777519b40004ed4cee4d90f24` |
| `check_overlap_arbitrary_rows_dec12.py` | `c8a67ed22920f4b74b6d09b5643f5692fa9c864c` |
| `overlap_source_signs_dec12.md` | `47a8dc5385bcc85e35d34b62880f32ca896d5eb1` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |

## Independent signs and the supremum

For fixed rows the complex bilinear form is $\operatorname{Tr}(T v_x^T u_x)$. Hilbert–Schmidt Cauchy–Schwarz and the exact fair-sign second moment thus give

$$
 \mathbb E_0\sup_T\left|\sum_{x\ \mathrm{copies}}\epsilon_x u_x T v_x^T\right|
 \le\sqrt r\left(\sum_{x\ \mathrm{copies}}\|v_x\|^2\|u_x\|^2\right)^{1/2}
 \le\sqrt{rp}.
$$

Averaging over one sign at fixed other coordinates gives the two-array supremum in §2. After the Lipschitz bound the absolute difference can be replaced by the signed difference inside the supremum by exchanging the two arrays. Repeating on every coordinate proves the comparison for positive suprema. Adjoining zero and using the symmetry of the signs costs at most two for absolute suprema.

For $j\ge1$, each signed real linear average of $j$ real or imaginary entry arrays is in $[-1,1]$ and has the same bound by the triangle inequality. Taking its $j$th power costs at most $2j$. In the polarization formula a surviving monomial has odd degree in every one of $j$ variables, hence every degree is one. The full polarization factor in the estimate is $j^j/j!$. The complex expansion costs at most $2^j$ and the number of pairings is $(2j)!/(2^j j!)$. This proves (2) with constants depending only on $j$. For the empty Pfaffian one uses the second moment $p$ of the sign sum. Each sign flip changes the normalized supremum by at most twice the pairing count divided by $p$. Compactness and continuity in $T$ give the measurable supremum separately on each rank stratum.

## Ordered splitting and the actual covariance

At positive mass the contraction of two original rows is $-(CD_m)^{-1}$ between their ordered coefficients with a transpose on the right. The scaled covariance $R=-m(CD_m)^{-1}$ is skew with norm at most one. Pairing the $2l$ rows therefore accounts for the full $m^l$. The positive matrix $K$ depends only on the exterior. Its first spectral compression has norm at most $B$, the middle squared loss equals $\operatorname{Tr}(KP)$ and $Mr\le\operatorname{Tr} K\le 2lp$. Endpoints of the middle interval are excluded.

Replacing rows one at a time by their first and last parts combined preserves the norm bound on all other rows. Summing the losses of norms and applying Cauchy–Schwarz gives the per-copy average cost at most

$$
 \frac{(2l)!}{2^l l!}\sqrt{2l\operatorname{Tr}(KP)/p}.
$$

For any two fixed slots the crossed matrix $U_i R V_j^T$ has rank at most $r$. Multiplication by diagonal unit phases makes its diagonal sum the sum of its absolute diagonal entries. This sum is bounded by its trace norm. Its squared Hilbert–Schmidt norm is at most $B\|V_j\|_{\rm HS}^2\le Bp$. Thus the normalized cost is at most $\sqrt{rB/p}\le\sqrt{2lB/M}$, as in (4). Bounding the other factors by one and summing over all pairings and assignments costs a constant depending only on $l$.

For a fixed assignment the remaining covariance is block diagonal after placing the first rows before the last, in relative order. The sign is $(-1)$ raised to the number of last rows preceding a first row, counted over all such pairs. The Pfaffian vanishes if a block has odd size. For an isometric inclusion $E$ of the last subspace, the correct skew compression is $E^\dagger R\overline E$. Indeed

$$
 (v_{xi}E)(E^\dagger R\overline E)(v_{xj}E)^T
       =v_{xi}R v_{xj}^T .
$$

The norm is at most one. The basis may be fixed by projected coordinate vectors with deterministic tie choices, a Borel procedure. The compressed covariance itself can depend on every gauge link.

## Applying the joint comparison

The first rows have frame bound $B$. The two sign laws for the real and imaginary parts are used separately. Conditional Jensen at fixed full $U$ first recovers the factors $G_x\operatorname{Re}J_x^{(1)}$ or $G_x\operatorname{Im}J_x^{(1)}$, at price $(16B)^{l-j}$. Replacing the actual compression by the supremum then leaves a function solely of the signs and exterior. Its fair-sign mean is bounded by $C_j\sqrt{1/p+2l/M}$ uniformly over the possible ranks. The flip bound just proved permits (9) of the sign theorem. Its hypotheses with $l-j$ follow from those for $l$, as the sign estimate uses the same many-line constants. This yields (5) without an independence assumption on the actual covariance. For $l=0$ the same argument with the empty Pfaffian gives the claim directly.

## Thresholds and rates

For fixed $l\ge1$ the number of candidate intervals is eventually

$$
 1+\left\lfloor
 \frac{\log\log\beta-\log\log\log\beta-\log(7040l)}
      {\log(2l+2)}
 \right\rfloor .
$$

Thus there are at least $c_l\log\log\beta$ disjoint open middle intervals. Summing the expected middle traces costs at most $2lp$. A deterministic minimizer gives the required mean deletion loss by concavity of the square root. The choice may depend on the law and input rows while remaining fixed during sign sampling. For $M=B^{2l+2}$,

$$
 \sqrt{B/M}=B^{-l-1/2},\qquad
 B^{l-j}/\sqrt M=B^{-1-j},\qquad B^l\le\beta^{1/7040}.
$$

Since $p\ge\beta$, the rounded ratio $k_0/p$ lies between $\beta^{-1/880}$ and $2\beta^{-1/880}$ eventually. In particular $k_0\le p/2$. The sign-comparison contribution after the frame cost is at most $C_l\beta^{-3/7040}\sqrt{\log\beta}$, and the separate sampling term costs at most $C_l\beta^{-1/2+1/7040}$. These and $1/B$ are absorbed in (1). For the stated terminal example $k_0L/\beta\ge c' V\beta^{-1-3/880}$ and $k_0L/(\beta p)\ge c b\beta^{-1-3/880}\to\infty$. This verifies both costs of the inherited hypothesis.

## Exact replay

The submitted checker passed 11,555 tests. My independent checker passed **22,633** assertions. It uses a repeated complex stack with eigenvalues on both cutoffs, nonzero middle and crossed contributions, and the true scaled covariance of a finite half-circle model. It checks the shuffle and transpose, the fair-sign supremum and one-sign variation on finite classes, conditional Jensen for correlated signs, all polarization coefficients through order eight and the deterministic rates. The analytic argument above treats the full parameter class.

~~~sh
git show 58aa2ee6366091a50d1654a9fca5940d8cb8df5f:n1/research/overlap_adjoint_20261205/check_overlap_arbitrary_rows_dec12.py | python3 -I -B -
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
from math import isqrt
rng=Random(939411)
# Exact rational upper enclosure, including for complex moduli.
def upper(x):
    y=(x*x.conjugate()).expand()
    if y==0:return sp.S.Zero
    if sp.sqrt(y).is_Rational:return sp.sqrt(y)
    t=10**12
    return sp.Rational(isqrt(int(y.p)*t*t//int(y.q))+1,t)
def hs2(M):return sum((x*x.conjugate()).expand() for x in M)
def pf4(A):
    return (A[0,1]*A[2,3]-A[0,2]*A[1,3]+A[0,3]*A[1,2]).expand()
def even(A,F):
    if len(F)%2:return 0
    if len(F)==0:return 1
    if len(F)==2:return A[F[0],F[1]]
    return pf4(A)
# A repeated 64-row stack. The four low, two middle, and two high
# eigenspaces all have a nonzero component in every row.
p=16
I8=sp.eye(8)
B=4
M=16
F4=sp.Matrix(4,4,lambda j,k:(-1)**(int(j&k).bit_count()))/2
O=sp.kronecker_product(U,F4[:,[2,1,0,3]])*sp.diag(1,i,-1,-i,i,1,-i,-1)
check('unitary columns',(O.H*O).expand()==I8)
spec=sp.diag(1,1,4,4,9,9,16,16)
ids=list(range(8))*8
rng.shuffle(ids)
W=sp.Matrix(64,8,lambda j,k:(-1)**(int(ids[j]&k).bit_count()))*sp.diag(1,1,2,2,3,3,4,4)/8
H=(W*O.H).expand()
check('trace and spectrum',(O.H*H.H*H*O).expand()==spec)
check('row norm',all(hs2(H[x,:])==sp.Rational(15,16) for x in range(64)))
Y=[O[:,:4],O[:,4:6],O[:,6:]]
P=[(g*g.H).expand() for g in Y]
parts=[(H*proj).expand() for proj in P]
a,b,c=parts
check('resolution',a+b+c==H and sum(P,sp.zeros(8))==I8)
check('middle weight',hs2(b)==18)
check('low bound',(O.H*a.H*a*O).expand()==sp.diag(1,1,4,4,0,0,0,0))
r=Y[2].cols
check('rank bound',M*r<=H.rows)
for mass in (1,sp.Rational(1,3),sp.Rational(1,64)):
    R=(-mass*(C*(mass*I8+(1-mass)*D)).inv()).expand()
    check('true skew',R.T==-R)
    check('true contraction',(R.H*R).expand().is_diagonal()
          and all(0<=v<=1 for v in (R.H*R).expand().diagonal()))
    T=(Y[2].H*R*Y[2].conjugate()).expand()
    check('restricted skew',T.T==-T)
    check('restricted contraction',(T.H*T).expand()[0,0]<=1)
    check('adjoint error',T!=(Y[2].H*R*Y[2]).expand())
    delta=cross=0
    for x in range(p):
        L=slice(4*x,4*x+4)
        def block(X):return (X*R*X.T).expand()
        full,kept,low,high=map(block,[H[L,:],a[L,:]+c[L,:],a[L,:],c[L,:]])
        V=W[L,6:8]
        check('conjugate basis',high==(V*T*V.T).expand())
        terms=0
        for mask in range(16):
            first=[j for j in range(4) if mask>>j&1]
            last=[j for j in range(4) if j not in first]
            sg=(-1)**sum(v>t for v in first for t in last)
            term=sg*even(low,first)*even(high,last)
            byrow=sp.Matrix(4,4,lambda j,k:
                      low[j,k] if j in first and k in first else
                      high[j,k] if j in last and k in last else 0)
            check('ordered shuffle',pf4(byrow)==sp.expand(term))
            terms+=term
        check('all assignments',sp.expand(terms-pf4(low+high))==0)
        delta+=upper(pf4(full)-pf4(kept))
        cross+=upper(pf4(kept)-pf4(low+high))
    check('deletion',delta**2<=36*p*hs2(b))
    check('nonzero deletion and crossing',min(delta,cross)>0)
    for j,k in product(range(4),repeat=2):
        # Compute the Hilbert-Schmidt norm from the two smaller Grams.
        A=(a[j::4,:]*R*Y[2].conjugate()).expand()
        V=W[k::4,6:8]
        diag=[(A[x,:]*V[x,:].T)[0].expand() for x in range(p)]
        sq=(A.H*A*(V.T*V.conjugate())).trace().expand()
        cost=sum(map(upper,diag))
        check('rank diagonal',cost**2<=r*sq)
        check('HS bound',sq<=B*hs2(V))
        check('crossing scale',M*cost**2<=4*B*p*p)
# Exact real contraction on finite arrays, before and after applying powers.
for p0 in range(1,9):
    signs=list(product((-1,1),repeat=p0))
    arrays=[[rng.randrange(-9,10) for _ in range(p0)] for j in range(15)]
    def total(j):
        return sum(max(abs(sum(e*x**j for e,x in zip(eps,row))) for row in arrays)
                   for eps in signs)
    for j in range(1,7):
        check('power contraction',total(j)<=2*j*9**(j-1)*total(1))
# Exact multinomial coefficients of polarization for every weak composition.
def ways(n,r):
    if r==1:
        yield (n,)
    else:
        for v in range(n+1):
            for rest in ways(n-v,r-1):yield (v,)+rest
for j in range(1,9):
    for exps in ways(j,j):
        mult=factorial(j)//prod(factorial(x) for x in exps)
        coeff=mult*prod(1+(-1)**(x+1) for x in exps)
        check('polarization',coeff==(2**j*factorial(j) if min(exps)==1 else 0))
# Complex skew contractions with a shared parameter for all copies.
r0,p0=6,8
testrows=[]
for x in range(p0):
    S=sp.zeros(4,r0)
    for j in range(4):
        t,u=rng.sample(range(r0),2)
        S[j,t]=3*i**rng.randrange(4)
        S[j,u]=4*i**rng.randrange(4)
    testrows.append(S)
classes=[]
for n in range(12):
    order=rng.sample(range(r0),r0)
    T=sp.zeros(r0)
    for j in range(0,r0,2):
        t,u=order[j:j+2]
        T[t,u]=i**rng.randrange(4)
        T[u,t]=-T[t,u]
    check('parameter class',T.H*T==sp.eye(r0) and T.T==-T)
    classes.append(T)
eps=list(product((-1,1),repeat=p0))
def gaussian(x):
    x,y=x.as_real_imag()
    if not x.is_Integer or not y.is_Integer:raise ArithmeticError
    return int(x),int(y)
def square(z):return z[0]**2+z[1]**2
def combine(weights,arr):
    return tuple(sum(w*z[k] for w,z in zip(weights,arr)) for k in (0,1))
for j in range(3):
    vals=[]
    for T in classes:
        row=[]
        for S in testrows:
            D0=(S*T*S.T).expand()
            v=(sp.S.One,D0[0,1],pf4(D0))[j]
            row.append(gaussian(v))
        vals.append(row)
    scale=25**j
    check('contraction Pfaffian',max(square(z) for row in vals for z in row)<=scale**2)
    squares=[max(square(combine(eps1,row)) for row in vals) for eps1 in eps]
    check('finite mean supremum',sum(squares)<=len(eps)*scale**2*(1+r0)*p0)
    for e1 in eps:
        for t in range(p0):
            e2=e1[:t]+(-e1[t],)+e1[t+1:]
            # Compare the same parameter in both suprema.
            check('one-sign cost',all(square(combine([x-y for x,y in zip(e1,e2)],row))
                    <=4*scale**2 for row in vals))
    # The actual choice of T can vary with the underlying gauge configuration.
    # At each configuration the signs have a correlated conditional law.
    for trial in range(4):
        w=[rng.randrange(1,17) for _ in eps]
        mean=[sum(n*e[x] for n,e in zip(w,eps)) for x in range(p0)]
        lower=sum(n*isqrt(d*10**18) for n,d in zip(w,squares))
        check('conditional Jensen',max(square(combine(mean,row)) for row in vals)*10**18
              <=lower**2)
# Threshold count at beta=exp(2^n), using log(2)<1.
for l in range(1,25):
    for n in (128,192,256,512,1024):
        # Retain at least all i with (2l+2)^(i-1) <= 2^(n/2).
        power=1
        k=0
        while power<=2**(n//2):
            check('deterministic interval',power*n*7040*l<=2**n)
            k+=1
            power*=2*l+2
        check('interval count',2*k*(2*l+2).bit_length()>=n)
    for j in range(l+1):
        check('rank price',2*(l-j)-(2*l+2)<=-2)
    check('crossed price',1-(2*l+2)<=-2)
check('ceil loss',Q(1,2)-Q(1,7040)>0)
check('sign loss',Q(1,1760)-Q(1,7040)==Q(3,7040))
check('length example',Q(1,880)+Q(1,440)==Q(3,880)<Q(1,220))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
