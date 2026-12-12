# Independent AI technical review of the joint pure gauge strip law

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(5) for each pure gauge law separately. The linear observable uses the stated open-chain gauge. The rectangular observables are gauge invariant. The law gives no estimate under fermion reweighting by itself.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6e5b6762b4bffa3de8b90c625bcbe481766b7842) `6e5b6762b4bffa3de8b90c625bcbe481766b7842` adds the first two files to its sole parent `a3692eb1715cd1563bf41fe4c18118a5ec70b7e3`. That parent's sole parent is the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. The other four files agree with both ancestors. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `check_joint_strip_law_dec12.py` | `126003f84ab87e293a55948ddae942f8c3517889` |
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `fan_rectangles_dec12.md` | `9e8efbf63f58b728916bc1caad30dffbe8054780` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |

## Finite displacement

For the Gaussian in (2) the squared norm is $(2\beta/\pi)^2(\pi/(2\beta))^2=1$. In the probability density proportional to $\phi_X(z)\phi_Y(z)$ the vector $2(z-Y)$ has mean $X-Y$ and covariance $\beta^{-1}1$. In particular,

$$
 e^{|t|^2/(2\beta)}\frac{S_{t/\beta}\phi_Y(z)}{\phi_Y(z)}
 =\exp\!\left(2t\cdot(z-Y)-\frac{|t|^2}{2\beta}\right).
$$

Averaging gives $e^{t\cdot(X-Y)}$ with the required sign. The untilted inner product is $e^{-\beta|X-Y|^2/2}$. On overlap, Haar invariance gives

$$
 \int f(X^{-1}V)f(Y^{-1}V)\,dV=w(X^{-1}Y),\qquad
 0\le w(X^{-1}Y)\le w(1)
$$

by nonnegativity and Cauchy–Schwarz. Normalizing both translates by $\sqrt{w(1)}$ implements precisely the cancelled weight. Wilson uses the constant unit vector. Translation acts only on the ambient Gaussian variable and leaves all zero collar entries zero. The slice vector has norm at most one after including the transverse square root, so $L$ is Hilbert–Schmidt. The singular values of $L$ square to the eigenvalues of $A$ with multiplicity. Two Schatten exponents $2n$ and the translation norm one give (3) for both parities.

## The residual holonomy

Take the site rotations at the first slice equal to identity and extend by successive multiplication by the temporal links. The final gap contains their full ordered product. Product Haar is preserved by the triangular changes on the chains and the conditional left and right translations of the transverse links. The remaining average rotates the first slice against the last. The transverse factors are invariant and each crossing convolution is central, so $PA=AP$ and the denominator is $\operatorname{Tr}[(PA)^n]=\operatorname{Tr}(PA^n)$. The tilted operators need no commutation with $P$.

For a sufficiently small fixed $c'>0$ the collar ratio exceeds $1/2$ at angle $\theta\le c'/\sqrt\beta$. The single-bond constant eigenvalue is at least

$$
 \frac{e^{-(c')^2/2}}{\pi}
 \int_0^{c'/\sqrt\beta}\sin^2\theta\,d\theta
 \ \ge\ \frac{4(c')^3 e^{-(c')^2/2}}{3\pi^3}\beta^{-3/2}.
$$

Here $c'\le\pi/2$. Positivity on its orthogonal complement follows from the Gram representation. The constant projection is therefore dominated in form order by $C\beta^{3/2}$ times the crossing convolution. Tensoring over $3V_s$ bonds and sandwiching by the spatial multipliers gives the stated form comparison. Dropping one gap uses pointwise positivity of the cyclic integral. The resulting $A_0$ has range in the projected subspace and annihilates its orthogonal complement. Consequently

$$
 \operatorname{Tr} A^n
 \le\operatorname{Tr}(A_0 A^{n-1})
 =\operatorname{Tr}(A_0 P A^{n-1})
 \le (C\beta^{3/2})^{3V_s}Z_{\rm g}.
$$

The last inequality tests the form comparison against the positive operator $PA^{n-1}$. After factoring out the Gaussian exponential in (1), cyclic Hölder bounds the normalized numerator by $(\operatorname{Tr}A^n/Z_{\rm g})^{(n-1)/n}$. This charges one gap for the entire set of tilts. Positivity near identity gives $Z_{\rm g}>0$.

## Shared endpoints, overlapping gaps and the threshold

With gap $n-1$ omitted the starts are $0,\ldots,n-r-1$. Two starts in a common residue class on the same bond are separated by at least $r$. Consecutive such strips share one endpoint and have disjoint half-open gap intervals. Different bonds occupy different coordinates. At a selected start with standard Gaussian four-vector $z$, the tilt $\sqrt{2a\beta/r}\,z$ repeated on $r$ gaps costs $a|z|^2$. The Gaussian expectation on the left gives $e^{aX_r}$ and on the right gives $(1-2a)^{-2}$. Only the auxiliary vectors require independence.

For $X_r\ge h$ one has $e^{X_r/8}-1\le e^{X_r/4-h/8}$, including equality of the threshold arguments. For $X_r<h$ the excess vanishes. The subset expansion at $a=1/4$ contributes $4$ per chosen site and pays the projection cost once, also bounding the empty subset. Hölder with exponent $r$ on the groups handles the overlapping intervals between groups. Their total cardinality is $(n-r)V_s$. Averaging the retained sum over seams counts every site $n-r$ times. By Jensen the same upper bound holds for

$$
 \log\mathbb E_{\rm g}\exp\!\left(\frac{n-r}{8nr}H_h\right),\qquad
 \frac{n-r}{8nr}\ge\frac1{16r}\ge\frac1{32r}.
$$

This proves (4), including $h=0$ and $2r=n$.

## Simultaneous long and short strips

For either threshold, (4) and Markov with cost $(B+1)V\beta^{-2/3}$ imply outside an event of probability at most $e^{-(B+1)V\beta^{-2/3}}$,

$$
 \frac r\beta H_h\le
 \frac{32r^2}{\beta}\left[
   C\frac VN(1+\log\beta)+ C\frac Vr e^{-h/8}
          +(B+1)V\beta^{-2/3}\right].
$$

With $\beta/\log N$ in the stated compact interval, $(1+\log\beta)/N\le\beta^{-2/3}$ and $\log(24N)\le V\beta^{-2/3}$ eventually. The union over twelve ordered axis pairs, two thresholds and lengths through $N/2$ fits the extra unit of allowance. Base changes or reversal preserve the sums by translation, conjugation or inversion. At zero threshold the middle term gives $CVr/\beta$. At $h=32(1+\log\beta)$ one has $e^{-h/8}=e^{-4}\beta^{-4}$, and $2R\le N/2$ eventually. Thus the second line of (5) follows with no $r/\beta$ term.

For $r>N/2$ cut at multiples of $\lfloor\beta^{2/3}\rfloor$. For each piece of length $l$ the first bound already gives $2C_B V l/\beta$. The complete holonomy is the ordered product of the piece holonomies transported to the first base. Telescoping and Cauchy–Schwarz cost the number of pieces, bounded by $1+2r\beta^{-2/3}\le 4r\beta^{-2/3}$ eventually. Translation of the piece bases permutes sites, so the total is at most $8C_B V r^2\beta^{-5/3}$. No new exceptional event is needed. Bounded remaining sizes are covered by enlarging $C_B$ using the chord bound two.

## Exact replay

The submitted checker reported 54,248 counted tests. My three independent scripts passed **9,946** assertions, respectively 576, 6,355 and 3,015. These finite tests supplement the argument above. Run the following from a checkout containing the submission.

The first test uses two sign bonds with a common site flip, $J=2P$, integer-scaled weight entries $32$ and $w\in\{0,1,2\}$, and invariant diagonal multipliers including zeros. At $\beta=2\log 2$ the bare off-diagonal weight is $1/16$. The three off-diagonal collar ratios are $0,1/2,1$. Each tilt $2m\log 2$ costs $2^{m^2}$. Common counting factors cancel, and the test includes every principal minor of the gap comparison, the full projected trace, and the cyclic tilted trace inequality for periods four through seven.

The second test uses rational noncommuting unit quaternions, ordered left and right temporal transports, all seams, thresholds equal to measured chords in the scaled variable, and the ordered product for long strips. The third test compares Taylor coefficients of the displacement average and the four-dimensional Gaussian factor, then tests threshold inequalities on powers of two and length estimates with nonintegral cube roots.

~~~sh
git show 6e5b6762b4bffa3de8b90c625bcbe481766b7842:n1/research/joint65_20261211/check_joint_strip_law_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from itertools import product, combinations, permutations
from math import prod
states=list(product((-1,1),repeat=2))
I=range(4)
def mat(f):
    return [[f(i,j) for j in I] for i in I]
def mul(A,B):
    return mat(lambda i,j:sum(A[i][k]*B[k][j] for k in I))
def power(A,n):
    X=mat(lambda i,j:int(i==j))
    for _ in range(n): X=mul(X,A)
    return X
def tr(A): return sum(A[i][i] for i in I)
def minor(A,S):
    return sum((-1)**sum(u>v for u,v in combinations(p,2))*
               prod(A[i][j] for i,j in zip(S,p)) for p in permutations(S))
J=mat(lambda i,j:int(i==j or i+j==3))
cnt=0
for w,D in product([0,1,2],[[1,2,2,1],[3,0,0,3],[4,1,1,4]]):
    A=mat(lambda i,j:D[i]*D[j]*prod(32 if a==b else w
                        for a,b in zip(states[i],states[j])))
    A0=mat(lambda i,j:32**2*D[i]*D[j])
    JA=mul(J,A)
    assert mul(A,J)==JA and mul(J,A0)==mat(lambda i,j:2*A0[i][j])
    cnt+=1
    diff=mat(lambda i,j:64**2*A[i][j]-(32+w)**2*A0[i][j])
    for m in range(1,5):
        for S in combinations(I,m):
            assert minor(diff,S)>=0
            cnt+=1
    for n in range(4,8):
        U=tr(power(A,n))
        twoZ=tr(mul(J,power(A,n)))
        gap=tr(mul(A0,power(A,n-1)))
        assert 0<twoZ<=2*U<=2*gap
        assert 2*gap*(32+w)**2<=64**2*twoZ
        assert tr(power(JA,n))==2**(n-1)*twoZ
        cnt+=3
        for M in product((-1,0,1),repeat=2):
            T=power(A,0)
            cost=1
            for j in range(n-1):
                m=(M[0]*(-1)**j,M[1]*(j%3-1))
                B=mat(lambda i,k:A[i][k]*2**(8+2*sum(t*(x-y)
                           for t,x,y in zip(m,states[i],states[k]))))
                cost*=2**(8+sum(t*t for t in m))
                T=mul(T,B)
            Zt=tr(mul(T,JA))
            assert Zt**n <= cost**n*U**(n-1)*twoZ*2**(n-1)
            cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
from math import prod
from random import Random
rng=Random(42173)
one=(1,0,0,0)
def mult(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e
def inv(x):return (x[0],)+tuple(-u for u in x[1:])
def sub(x,y):return tuple(u-v for u,v in zip(x,y))
def norm(x):return sum(u*u for u in x)
def q():
    return tuple(F(x*rng.choice([-1,1]),5) for x in rng.sample([1,2,2,4],4))
def run(a,i,r):
    z=one
    for j in range(i,i+r):z=mult(z,a[j%n])
    return z
cnt=0
for n in range(4,15):
    L,R,X=([q() for _ in range(n)] for _ in range(3))
    def rect(i,r):
        return mult(mult(X[i%n],run(R,i,r)),inv(mult(run(L,i,r),X[(i+r)%n])))
    for r in range(1,n):
        Y=[rect(i,r) for i in range(n)]
        z=[F(13,3*r)*norm(sub(one,U)) for U in Y]
        if r>n//2:
            for i in range(n):
                m=n//3
                Z=one
                d=0
                for j in range(0,r,m):
                    W=run(L,i,j)
                    V=rect(i+j,min(r-j,m))
                    Z=mult(Z,mult(mult(W,V),inv(W)))
                    d+=norm(sub(one,V))
                assert Z==Y[i]
                assert norm(sub(one,Z))<=((r+m-1)//m)*d
                cnt+=2
            continue
        marks=[0,min(z),z[n//2],max(z),max(z)+1]
        H=[0]*len(marks)
        for s in range(n):
            U=[mult(mult(run(L,s,j),X[(s+j)%n]),inv(run(R,s,j))) for j in range(n)]
            seen=set()
            for b in range(r):
                rows=[0]*(n-1)
                rhs=0
                for j in range(b,n-r,r):
                    i=(s+j)%n
                    seen.add(i)
                    assert norm(sub(U[j],U[j+r]))==norm(sub(one,Y[i]))
                    cnt+=1
                    t=2*i-3
                    rhs+=r*t*t
                    for k in range(j,j+r):rows[k]+=t
                assert norm(rows)==rhs
                cnt+=1
            for k,h in enumerate(marks):
                H[k]+=sum(z[i] for i in seen if z[i]>=h)
        for h,x in zip(marks,H):
            assert x==(n-r)*sum(v for v in z if v>=h)
            cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from math import comb,factorial
cnt=0
for beta in [F(1),F(7,4),F(43)]:
    for d in [F(-2),F(-2,3),F(0),F(4,5),F(2)]:
        for n in range(13):
            total=0
            for j in range(n//2+1):
                k=n-2*j
                moment=sum(comb(k,2*i)*d**(k-2*i)
                           *F(factorial(2*i),2**i*factorial(i)) / beta**i
                           for i in range(k//2+1))
                total+=(-F(1,2)/beta)**j*moment/(factorial(j)*factorial(k))
            assert total==d**n/factorial(n)
            cnt+=1
a=[F(comb(2*k,k),2**k) for k in range(21)]
b=[sum(a[j]*a[k-j] for j in range(k+1)) for k in range(21)]
for k in range(21):
    assert sum(b[j]*b[k-j] for j in range(k+1))==(k+1)*2**k
    cnt+=1
for i,j in product(range(41),repeat=2):
    assert (2**i-1)*(i>=j) <= F(4**i,2**j)
    cnt+=1
for p in range(5,76):
    u=F(p,5)
    beta=u**3
    k=int(u*u)
    for r in {1,2*int(u),k,k+1,3*k+2,7*k+1}:
        assert F(1,r)/beta**4<=1/u**2
        assert 32*r*r/(beta*u*u)==32*r*r/u**5
        cnt+=2
        if r>=k:
            m=(r+k-1)//k
            assert m*(r/beta+r*k/u**5)<=6*r*r/u**5
            cnt+=1
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
