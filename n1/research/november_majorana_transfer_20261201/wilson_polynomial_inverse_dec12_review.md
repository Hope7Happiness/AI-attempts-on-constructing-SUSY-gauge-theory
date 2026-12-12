# Independent technical review of the local Wilson inverse expansion

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. Li Botao, human operator. OpenAI Codex GPT-6 /root derived the proof. OpenAI Codex GPT-6 /root/overlap_review supplied this distinct internal AI review. 12 December 2026.

**Verdict.** I accept (1)–(6) and the fixed-power variant for $0<b_0\le |m|\le1/2592$ and $0<\delta<\min_m|\log(1+m)|$ on that set. The construction is uniform over every link field, the real cycle signs, $t\ge0$ and sufficiently large integer sides. The matrix inverted is $B^\eta(t)=J[H+i(q+t)]$. The proof leaves the removal of $q$ in the original Berezin integral to a separate argument. No grade change or external verification.

## Revisions

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ac0672d2f5356ee35085e386657633d7a243f080) `ac0672d2f5356ee35085e386657633d7a243f080`, parent `ce08a3bb55da57838fadb77aa0df11cd6af9d122`, input main `8861e770d53d9e487c427b0f4b0f36a67a853e77`. I checked the Git blobs below relative to `n1/research/november_majorana_transfer_20261201/`. Only the first two files were added. The sign proof agrees with `6043944792b142661afd9504ab3ebe822530ff3c`.

| File | Git blob |
|---|---|
| `wilson_polynomial_inverse_dec12.md` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `check_wilson_polynomial_inverse_dec12.py` | `22bf0d67cce4f1a30ecc971beaeed5c0ec46538e` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |

## Exact free strip

In the canonical Wilson symbol the scalar part of $D_W(m)$ is $d+u-\cos p_0$ for $d=1+m$ and $u$ the sum of the three spatial deficits. Clifford multiplication with chirality gives the scalar square

$$
 H_{\rm f}^2=
 \left((d+u)^2+1-2(d+u)\cos p_0+
       \sum_{j\ \mathrm{spatial\ axes}}\sin^2 p_j\right)1.
$$

This uses a polynomial identity, without complex conjugating a complex momentum. For real spatial momenta the minimal real denominator at width $|\log d|$ equals

$$
 s^2+(d+2-d^{-1})u+
        2\sum_{i<j\ \mathrm{spatial\ axis\ pairs}}u_i u_j .
$$

Indeed $2\cosh(\log d)=d+d^{-1}$ and $\sin^2p_j=u_j(2-u_j)$. The coefficient is positive at the smallest $d=2591/2592$ and is increasing. Reducing the width by $\delta/2$ adds at least

$$
 2d\left[\cosh(|\log d|)-\cosh(|\log d|-\delta/2)\right]>0
$$

uniformly by compactness. The spatial thickening to $2\zeta$ uses the bounded derivative of the trigonometric part only. This keeps the lower bound $s^2+c_{b_0,\delta}/2$ for all $s\ge0$. The numerator has norm at most $C+s$. Shifting each contour in the decaying direction gives (4) with $\kappa_0=\min(\delta/2,\zeta)>0$. A single inverse row obeys four estimates by separate contour choices. Simultaneous displacement of all four contours by the larger time width is unnecessary.

## Transport and site variation

For a frozen row at $x$ let $s=t+q_x$. In the product on the right by $H+i(q+t)$ the onsite difference at endpoint $y$ is $i(q_y-q_x)$ times the trial entry. Each hop difference consists of the original row coefficient times the appended transport minus the ordered path transport, with the same spin matrix on the right. In particular the noncommuting color factors remain in their traversal order. The free convolution is the identity before restriction to $|z|_1\le L$. The tail times the onsite coefficient is bounded uniformly since $(C+s)/(1+s)$ is bounded. A hop changes the weight by a bounded factor.

For a good row, each interchange of distinct directions contributes at most $2\sqrt{2r}$ in adjoint norm. Opposite adjacent steps cancel. The seam signs agree even at a wrap. Every face used lies in the radius $L+2$ cube. On rough rows use instead the difference bound two and $(1+s)^{-1}\le(1+T/2)^{-1}$. Each entry separately is dominated after weighting by the same summable exponential envelope times the larger error. This proves the bound with gauge suprema **inside** each row sum.

## Polynomial cutoff and parameters

The cone in (6) is supported in the larger fixed cube obtained by extending the radius $L+2$ by $W$. Translation by one step changes each cone coefficient by at most $T/W$, also at the boundary of support. On the fixed collection of faces, replacing each deficit by twice its Bernstein binomial fraction of degree $n$ costs at most $1/\sqrt n$ in expected absolute value by its variance. Multiplying the sum of these errors by $T/r$ gives uniform approximation of the cone. The range and the zero value at the all-zero argument are preserved. For the initial polynomial $q'_x$ even the direct bound

$$
 0\le q'_x/T\le
 \min\left(1,\frac1r\sum_{f\ \mathrm{in\ the\ enlarged\ cube}} E_f\right)
$$

follows by replacing the maximum by a sum before taking the Bernstein expectation. For $q_x=T(q'_x/T)^p$, the rough-row lower bound is $T-p\xi$ by $1-v^p\le p(1-v)$ for $0\le v\le1$. The variation is at most $p(LT/W+2\xi)$. Thus the power modification preserves (1) and the needed lower bound by choosing $W$ and the uniform error $\xi$ for that fixed $p$.

The choices can be made in order. Select $L$ by the exponential tail, $r$ and $T$ by the two transport cases, $W$ and then the Bernstein degrees by variation and approximation. The mass and time-axis dependence enters only through common compact bounds in these choices. The polynomial degree and locality radius can be large but are fixed before $N$ increases.

## Charge and geometric expansion

Since $J^T=-J$, $JH$ is skew and the site scalar commutes with $J$, the auxiliary perturbation preserves skewness by transpose. Multiplication of the trial inverse row on the right by $J^{-1}$ gives exactly the desired order for $Q B^\eta(t)$. For large $t$ the onsite choice gives $R=-(it)^{-1}(H+iq)$, whose weighted entry bound is at most $C(1+T)/t$. Choose $T_1$ after $T$. On the compact remaining interval the real-momentum inverse has derivative in $s$ bounded by $b_0^{-2}$ in operator norm. Finite support and the bounded right-hand matrix allow uniform Bernstein approximation of each retained coefficient with arbitrarily small weighted error. Fixed spin-basis changes multiply the bounds by at most fixed finite factors and can be allowed first.

Take $N$ large enough for the fixed polynomial cubes and for the unique short lift of every step of length at most $L+1$. All contributions to an entry carry its same endpoint spin sign. In a word the factors keep the concatenated displacement on the cover, even when the endpoint on the torus has a shorter representative. With the product of the individual weights, nonnegative row iteration gives

$$
 \sum_{\substack{n\ge0\\\mathrm{Neumann\ orders}}}
     (2\|R\|_w)^n\,2\|Q\|_w
 \le \tfrac83\|Q\|_w,\qquad
 \sum_{\substack{n\ge1\\\mathrm{Neumann\ orders}}}
     (2\|R\|_w)^n\,2\|Q\|_w
 \le \tfrac{16}3\|R\|_w\|Q\|_w .
$$

These are the two asserted large-$t$ orders. For every link field, the ordinary row norm is no larger than the weighted bound. The partial sum multiplied on the right by $B^\eta(t)$ equals $1-R^{n+1}$ through order $n$. Passing to the limit gives a left inverse of the finite square matrix and hence its full inverse.

## Exact replay

The submitted checker passed 5,340 tests. My independent checker passed **10,154** assertions. It checks the four-spin complex free symbol, Bernstein variation with a changing visible face list, both signs in a truncated one-axis inverse, exact frozen-row residuals in a charge-preserving Wilson stencil and a telescoping ordered transport difference across noncommuting wraps. These finite tests do not estimate uniform constants.

~~~sh
git show ac0672d2f5356ee35085e386657633d7a243f080:n1/research/november_majorana_transfer_20261201/check_wilson_polynomial_inverse_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import comb
import sympy as s
Q=Counter()
def ck(tag,v):
    assert v,tag
    Q[tag]+=1
I=s.I
e=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
k=s.kronecker_product
g=[k(Z,e),k(X,X),k(X,Y),k(X,Z)]
c=k(Y,e)
U=s.eye(4)
for d in (s.Rational(2591,2592),s.Rational(2593,2592)):
    for z in product((s.S.One,I,-s.S.One,-I),repeat=3):
        for h in (d,1/d,d*I,1/(d*I)):
            T=(h,)+z
            D=(3+d)*U-sum(((U-g[j])*w/2+(U+g[j])/(2*w) for j,w in enumerate(T)),s.zeros(4))
            H=c*D
            u=[s.expand(1-(x+1/x)/2) if x!=1 else s.S.Zero for x in z]
            A=d+sum(u)
            L=s.expand(A*A+1+sum(x*(2-x) for x in u)-A*(h+1/h))
            ck('square',(H*H-L*U).applyfunc(s.expand)==s.zeros(4))
            for t in (0,s.Rational(2,7),20):
                ck('shift',((H+I*t*U)*(H-I*t*U)-(L+t*t)*U).applyfunc(s.expand)==s.zeros(4))
            if h in (d,1/d):ck('pole',(L==0)==(sum(u)==0))
# Bernstein smoothing with two visible faces and one site entering or leaving.
def weight(p,k,n):return comb(n,k)*p**k*(1-p)**(n-k)
n=6
for probs in product([F(0),F(1,6),F(2,3),F(1)],repeat=3):
    a=b=F(0)
    for i,j,l in product(range(n+1),repeat=3):
        z=weight(probs[0],i,n)*weight(probs[1],j,n)*weight(probs[2],l,n)
        x,y,w=[min(F(1),F(4*h,n)) for h in (i,j,l)]
        a+=z*max(x,y/2)
        b+=z*max(x/2,y,w/2)
    for p in (1,2,5,11):
        ck('cone',0<=a**p<=a<=min(1,4*sum(probs)))
        ck('variation',abs(a**p-b**p)<=F(p,2))
        ck('power',1-a**p<=p*(1-a))
# Exact free geometric truncation ratios at both mass signs.
for d in (F(2591,2592),F(2593,2592)):
    y=F(8193,8192)
    w=max(d,1/d)/y
    ck('weight',1<w<max(d,1/d))
    for j in range(1,400):
        ck('geometric',(w*min(d,1/d))**j==1/y**j)
# Frozen rows for a nonconstant site shift on a genuine Wilson time stencil.
eps=s.Matrix([[0,1],[-1,0]])
for n in (3,4,5):
    for spin in (-1,1):
        S=s.zeros(n)
        for j in range(n):S[j,(j+1)%n]=1 if j<n-1 else spin
        C=k(s.eye(n),X,eps)
        J=k(s.eye(n),s.eye(2),eps)
        H=k(s.eye(n),X,e)*((s.Rational(2591,2592))*s.eye(4*n)
           -k(S,(e-Z)/2,e)-k(S.T,(e+Z)/2,e))
        vals=[j%2 for j in range(n)]
        q=k(s.diag(*vals),s.eye(4))
        for t in (0,2):
            A=H+I*(q+t*s.eye(4*n))
            B=J*A
            ck('skew',B.T==-B)
            free=[(H+I*(t+a)*s.eye(4*n)).inv(method='DM') for a in (0,1)]
            V=s.Matrix(4*n,4*n,lambda i,j:free[vals[i//4]][i,j])
            W=V*J.inv()
            R=s.eye(4*n)-W*B
            ck('variation residual',(R+I*(V*q-q*V)).applyfunc(s.expand)==s.zeros(4*n))
            ck('inverse identity',((s.eye(4*n)-R)*B.inv(method='DM')-W).applyfunc(s.expand)==s.zeros(4*n))
            if t:
                M=(I*t)**-1*J.inv()
                Y0=s.eye(4*n)-M*B
                ck('site', (Y0+(H+I*q)/(I*t)).applyfunc(s.expand)==s.zeros(4*n))
# Charged residual on a two-dimensional array with exact signed rotations.
rot=[s.eye(3),s.Matrix([[0,-1,0],[1,0,0],[0,0,1]]),s.Matrix([[1,0,0],[0,0,-1],[0,1,0]])]
for N in (7,8):
    def step(x,j,d,spin):
        y=list(x);y[j]=(y[j]+d)%N;y=tuple(y)
        p=x if d==1 else y
        A=rot[(p[0]+2*p[1]+j)%3]
        a=spin[j] if p[j]==N-1 else 1
        return y,a*(A if d==1 else A.T)
    def row(x,z,spin):
        H=s.eye(3)
        for j in (0,1):
            for _ in range(abs(z[j])):
                x,P=step(x,j,1 if z[j]>=0 else -1,spin)
                H=H*P
        return x,H
    for spin,x,z in product(product((-1,1),repeat=2),[(0,0),(N-1,0),(N-1,N-1)],product(range(-2,3),repeat=2)):
        y,V=row(x,z,spin)
        for j,d in product((0,1),(-1,1)):
            f=list(z);f[j]+=d
            yp,P=step(y,j,d,spin)
            xp,W=row(x,f,spin)
            ck('endpoint',yp==xp)
            cur=V*P-W
            a=1 if z[1]>0 else -1
            if j==1 or z[1]==0:
                ck('ordered',cur==s.zeros(3))
                continue
            H=s.zeros(3)
            for r in range(abs(z[1])):
                y0,U0=row(x,(z[0],a*r),spin)
                ya,A=step(y0,1,a,spin)
                yb,B=step(y0,0,d,spin)
                yc,C0=step(ya,0,d,spin)
                yd,D0=step(yb,1,a,spin)
                yf,V0=row(yc,(0,z[1]-a*(r+1)),spin)
                ck('square face',yc==yd and yf==yp)
                H+=U0*(A*C0-B*D0)*V0
            ck('transported swap',H==cur)
print(dict(Q),sum(Q.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
