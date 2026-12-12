# Independent AI technical review of the quartic signed Wilson comparison

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 and C18 at B08.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) for $q\le a\to0$, the stated thermal sequence and every fixed finite $p\ge1$. The complex sheet conclusion uses logarithmic mass increments of modulus at most one quarter of the outer radius. The comparison covers constant complex masses and all unit-row degrees. It leaves the current mixing determinant and any uniform physical source bound open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4) `05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4` adds only the first two files to its sole parent `c2b816fc45a5525e8c9d244eb85c8acbcc54eab2`. The next seven proofs agree with their earlier revisions. The remaining files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_quartic_dec12.md` | `db2ced49704d3ae138cdd3ca7130e460e9a13f06` |
| `check_wilson_quartic_dec12.py` | `bbc5cf243e6c5ab3201036061a902647c9896871` |
| `joint_degree_law_dec12.md` | `cc39d36f6873dd31a78242c4be8d948e5f96ad95` |
| `wilson_signed_comparison_dec12.md` | `1b60d1049d5084f067b900aaf554094ca3f539dd` |
| `joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `wilson_clipped_rows_dec12.md` | `f734425ee6883558e5ac8af931435d0f700ccf2d` |
| `wilson_ward_response_dec12.md` | `23fa2f9c68f09924072175fad3be96b027509e95` |
| `wilson_ward_relative_dec12.md` | `471ae69af8c7103c2615ce8fb776175bc32868a7` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |

## Two exceptional probabilities

The anchors satisfy $a\ge\beta^{-1/3}$ and $Va^4\to\infty$. For $v=a,\sqrt a$ the reduced numerical strip parameter $v^{-3}$ tends to infinity and is bounded by $\beta$. Only the scaled strip variable decreases. The original measure remains fixed. In particular $P_a=C_a(q^2)$ by accretivity. Applying (3) of the degree law at $q^2$, a pure exceptional set of probability at most $e^{-DVv^2}$ has log probability in the positive anchor law bounded above by

$$
 -DVv^2/2+C V[(1+\log\beta)^2/\beta+q^8].
$$

The ratio of the positive scale to $v^2$ tends to zero uniformly because $v\ge q$. One can choose $D>2B$ for either event. The count and shift-zero trace estimate on its complement give (3), since $\log(v^{-3})\le3\ell$ and $a\le x\le2a$. The strip event is independent of the test mass. The heat estimates used here hold on all fields even though $a$ may exceed the smaller signed anchor interval in the earlier work.

For $v=\sqrt a$ the slope error is at most $C_B V(a^{3/2}\ell+a)\le C'_B Va$. Integrating the count gives the bounded squared-norm contribution per site

$$
 \int_a^1 2h^{-3}(h^4+a^2)\,dh=2(1-a^2).
$$

For $v=a$ the slope error is at most $C_B Va^3\ell$. Each band $2^ja\le\sigma<2^{j+1}a$ contributes at most $C_B Va^4\,2^{-j}$ to $a^5\operatorname{Tr}|G|^5$ by the fourth-power count. There are no singular values below $a$. This proves (4) without any normality requirement.

## Complex clipping and the four coefficients

For $|z|\le32a$, $|\Delta|\le33a$. Each singular value moves by at most $33a$. Filling a skew pair below $a$ changes that block by norm at most $a$ and rank two. The total rank is bounded by the full slot count $K_{34a}$ at mass $a$. The heat count bounds it by $CVa^2$ and the sharper count by $C_B Va^4$ on the $v=a$ event. After charge removal,

$$
 1+Y=(D_W(z)+E_z)G,\qquad
 |\det(1+Y)|=C_z(a)^2/P_a^2 .
$$

No choice of singular vectors needs to be measurable because the final clipped product is continuous. For the eigenvalues of $Y$, Schur triangularization followed by averaging diagonal sign conjugations bounds the sum of their absolute powers by the corresponding Schatten powers at orders one, two and five. The first bound gives $CVa$ from above in (5). The scalar inequality $2\log|1+w|\le2\operatorname{Re}w+|w|^2$ gives an error at most $\|Y\|_{\rm HS}^2/4$ in the half-log determinant. On the intermediate event this is bounded by $C_B Va^2$. Also $\|E_zG\|\le1$, so its trace costs at most its rank. Substitution of the intermediate slope estimate gives (6).

For the fourth-order polynomial the scalar error on $|w|\le1/2$ has absolute value at most $2|w|^5/5$. Elsewhere through radius $34$ only an upper estimate is required. The logarithm is bounded above by $\log35$ and the polynomial has bounded modulus. The fifth Schatten power is at most $(34a)^5\operatorname{Tr}|G|^5$. For each order $1\le j\le4$, the identity

$$
 Y^j-(\Delta G)^j=
 \sum_{\substack{0\le i<j\\\mathrm{ordered\ positions}}}
 Y^i E_zG(\Delta G)^{j-1-i}
$$

bounds the trace difference by $j\,34^{j-1}\operatorname{rank}E_z$. This proves (7) with the displayed factor $1/2$.

At real $0\le h\le a/2$, the logarithm series converges since $\|hG\|\le1/2$. The real trace coefficients follow from chirality Hermiticity. On the sharper event the fifth-order tails at the interacting and free anchors each cost $C_B Va^4$. Integrating the slope error over length $h$ costs at most $C_B Va^4\ell$. Thus the coefficient difference polynomial evaluated at $h/a=j/8$ for $0\le j\le4$ is bounded by this last quantity. For $|h/a|\le33$ each Lagrange factor has modulus at most $268^4$ since the node separation is at least $1/8$. This transfers the bound to the complete complex disk and proves the good-event estimate in (1).

The free second and third reciprocal moments cost $CV$ and the fourth costs $CV\ell$, by the free gap and dyadic count. Thus the centered all-field and intermediate costs are respectively $CVa$ and $C_{B_1}Va^2$. Choose $B_1>pC+1$ first. Then choose $B_2>pC_{B_1}+1$. Disjointly summing failure of the first event, failure of the second with the first satisfied, and success of both gives the upper bound

$$
 e^{-Va}+e^{-Va^2}+\exp(C_{B_2}pVa^4\ell).
$$

It suffices for (1) since $Va^4\to\infty$. Independence and nesting of the two events are unnecessary.

## Additive mass disk and real secant

For real $|m|\le4a$, $|m-a|\le5a$. At momenta $|p|>Ka$ the free lower bound makes the Taylor variable at most $1/2$ for fixed large $K$. The fifth moment pays $CVa^4$. Below $Ka$ the Taylor increment is bounded per wave and the true log increment costs $C_K(1+|\log(|p|/a)|)$. The shifted grid has no zero, including for odd periods. The number of waves through $2^{-j}Ka$ is bounded by $C V(2^{-j}Ka)^4$, so the total lower-band cost is at most $C_K Va^4$ by the convergence of the series with terms $(j+1)2^{-4j}$. This verifies (8).

The entire centered function in the submission equals one at $a$. Its disk bound follows from (1) with $p=1$ and $|P_z|\le C_z(a)$ by exact cancellation of the positive anchor density. The Jensen circle of radius $24a$ around $a$ lies in $|z|\le32a$. Each zero within $12a$ costs at least $\log 2$, counting multiplicity. One may use the limiting circle if a zero is on the outer boundary. For the Blaschke radius $R$ between $10a$ and $12a$, the zero-free quotient has boundary modulus bounded by $e^M$ and modulus at least one at the center. Harnack on $|z-a|\le5a$ has factor at most three, giving log modulus at least $-2M$ for the quotient. Each removed factor has modulus at least $|z-z_j|/(R+5a)$. Off disks of total radius $ha$ the ordered distances from the $n$ removed zeros are at least $jha/(3n)$ for $1\le j\le n$. Their product divided by $(32a)^n$ is at least $(h/96)^n n!/n^n\ge(h/(96e))^n$. The empty product is one. This proves (9).

Real logarithmic length is at most twice additive length for $|m|\le4a$ eventually. With $d=a^2$, $h=a/128$, the exclusion costs at most $4ha=d/32<d/2$. Thus the required $y$ exists at every center in the doubled interval. The ratio $(\tau-y)/(y-u)$ lies in $[1/3,1]$ for $u=\tau-2d$. The extrapolation uses the lower bound at $y$ and the upper at $u$, since the coefficient of $p(u)$ is negative. Constant and affine terms of the free log are reproduced exactly. The free curvature costs at most $CVd^2$, whereas (9) costs $CVa^4\ell^2$. This gives the two-sided pressure estimate through $|m|\le2a$. The clipping upper bound uses (1) directly and the same pressure lower estimate. Its lower bound uses $Z_m>0$ and $|P_m|\le C_m(a)$.

The derivative secants have logarithmic length $a^2\ell=o(a)$. Their error is at most $CV[a^4\ell^2/(a^2\ell)+a^2\ell]$. Dividing by $1+m$ proves the additive derivative bound in (2).

## Logarithmic mass and sheets

Use (2) at anchor $2a$ to control the real logarithmic derivative on the doubled interval. At $r=c/(Va^2\ell)$ the centered pressure increase on $[-r,r]$ lies between zero and $C c+C c^2/(Va^4\ell^2)\le1/2$ for small fixed $c$ eventually. Here $r/a\to0$. Positive operator coefficients imply $|Z(\tau+z)|\le Z(\tau+\operatorname{Re}z)$ by contraction factorization and Schatten Hölder. The centered analytic function has value one and derivative zero at the center. Its modulus is at most $e^{1/2}<2$ on radius $r$. Cauchy's bound on radius $r/4$ gives deviation at most $2(1/4)^2/(1-1/4)=1/6$.

Thus the partition has the stated zero-free disk in complex logarithmic mass. The sheet estimate uses the existing hypotheses on fixed degree, profiles, order and placements, with real-to-complex denominator ratio at most $(6/5)e^{1/2}$. The spin transfer factors stay inside the same compact real mass neighborhood. This argument gives no lower bound on a separate current determinant.

## Exact replay

The submitted checker reported 8,264 counted tests. My four independent scripts passed **30,660** assertions, respectively 612, 29,045, 835 and 168. Run the following from a checkout containing the submission.

The first uses nonnormal triangular blocks, their charge-compatible doubles and exact singular-space clipping at both singular and genuinely complex masses. The second checks Blaschke factors, the ordered-distance factorial, both secant directions and the disk constant. The third checks the two exception budgets, dyadic weights, complex interpolation and the centered radius using the conservative lower bound $V\ge a^{-6}$ eventually. The fourth tests the transfer contraction and the trace inequality at rational phases with noncommuting positive operator coefficients.

~~~sh
git show 05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4:n1/research/joint65_20261211/check_wilson_quartic_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as Q, eye, diag, zeros, I, expand, simplify
def clean(X):return X.applyfunc(expand)
def sqdet(X):
    z=expand(X.det())
    return expand(z*z.conjugate())
cnt=0
E=eye(2)
S=Matrix([[0,1],[1,0]])
C=zeros(2).row_join(E).col_join((-E).row_join(zeros(2)))
for a in (Q(1,4),Q(1,9),Q(1,64)):
    for b in (2,3,4,5):
        for u in (-Q(1,2),0,Q(1,2)):
            hi,lo=a*b*b,a*u*u
            r=hi-lo
            z=-r/2+I*a*b*u
            D=Matrix([[r/2,r],[0,r/2]])
            A=D+a*E
            G=A.inv()
            Z=D+z*E
            assert S*A*S==A.T and A.T*A!=A*A.T
            assert D+D.T==r*Matrix([[1,1],[1,1]])
            assert expand(z*z.conjugate())<=(32*a)**2
            assert (Z.H*Z).eigenvals()=={hi**2:1,lo**2:1}
            cnt+=4
            if lo:
                P=clean((hi**2*E-Z.H*Z)/(hi**2-lo**2))
                F=clean((a/lo-1)*Z*P)
            else:F=Matrix([[0,0],[a,0]])
            B=Z+F
            assert (F.H*F).eigenvals()=={0:1,(a-lo)**2:1}
            assert clean(B.H*B).eigenvals()=={hi**2:1,a**2:1}
            assert (C*diag(B,B.T)).T==-C*diag(B,B.T)
            assert F.rank()==1 and F*G!=G*F
            X=(z-a)*G
            Y=clean(X+F*G)
            assert sqdet(E+Y)*A.det()**2==(a*hi)**2
            cnt+=5
            for j in range(1,5):
                L=sum((Y**i*F*G*X**(j-i-1) for i in range(j)),zeros(2))
                assert clean(Y**j-X**j-L)==zeros(2)
                assert expand(L.trace()-(Y**j-X**j).trace())==0
                cnt+=2
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
from math import factorial,prod
from itertools import product
cnt=0
for R in [F(41,4),11,F(47,4)]:
    for x,y in product(range(-5,6),repeat=2):
        if x*x+y*y>25:continue
        for u,v in product(range(-11,12,2),repeat=2):
            if u*u+v*v>=R*R:continue
            num=(x-u)**2+(y-v)**2
            den=(R*R-u*x-v*y)**2+(v*x-u*y)**2
            assert F(num,32**2)*den<=R*R*num<=den
            cnt+=1
for n in range(1,75):
    assert factorial(n)*3**n>=n**n
    cnt+=1
for k in range(5,42):
    a=F(1,2**k)
    d=a*a
    h=a/128
    assert 2*a+4*d<4*a and 4*h*a<d/2
    assert d*(1+k)<=a/2
    cnt+=2
    for j in range(21):
        y=-d*F(20+j,40)
        u=-2*d
        r=-y/(y-u)
        assert F(1,3)<=r<=1 and (1+r)*y==r*u
        assert abs((1+r)*y*y-r*u*u)<=2*d*d
        cnt+=2
        for slope in [-3,0,7]:
            p=lambda z:1+slope*z+2*z*z+z**4
            assert p(0)>=(1+r)*p(y)-r*p(u)
            l=d*(1+k)
            assert (p(0)-p(-l))/l<=slope<=(p(l)-p(0))/l
            cnt+=2
assert 2*F(1,4)**2/(1-F(1,4))==F(1,6)
cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import symbols, I, Rational as Q, expand
cnt=0
for j in range(2,33):
    a=F(1,4**j)
    v=F(1,2**j)
    beta=4**(3*j)
    E=1+2*j
    assert v*v==a and a**(-3)==beta and v**(-3)<=beta
    assert v**3*E+v**4/a<=3*a
    assert sum(F(1,2**l) for l in range(2*j+1))<=2
    assert sum(F(l+1,2**(4*l)) for l in range(3*j+1))<=2
    cnt+=4
    for p in [F(1),F(5,4),F(3),F(89,3)]:
        C=2+j
        B1=p*C+2
        C1=B1*B1+4
        B2=p*C1+2
        assert p*C*a-B1*v*v<=-a
        assert p*C1*a*a-B2*a*a<=-a*a
        for b in [F(1),F(2),F(3,2)]:
            assert -(2*b+4)/2+F(3,2)<=-b
        cnt+=5
    V=a**(-6)
    c=F(1,32)
    r=c/(V*a*a*E)
    assert r<a/4 and 2*V*a*a*E*r+V*r*r/2<=F(1,2)
    cnt+=1
nodes=[Q(j,8) for j in range(5)]
for x in [-33,31,-1+32*I,-1-32*I,0,Q(3,8)]:
    weights=[prod((x-z)/(y-z) for z in nodes if z!=y) for y in nodes]
    for j in range(5):
        assert expand(sum(w*y**j for w,y in zip(weights,nodes))-x**j)==0
        cnt+=1
    for w in weights:
        assert expand(w*w.conjugate())<=268**8
        cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from sympy import eye, Matrix, Rational as Q, I, expand
cnt=0
u,v,w=Matrix([1,0]),Matrix([1,1]),Matrix([1,-2])
def T(x):return (eye(2)+x*u*u.T+x**2*v*v.T+x**4*w*w.T).applyfunc(expand)
for x in [Q(7,8),1,Q(9,8)]:
    B=T(x)
    for j in range(-3,4):
        y=Q(j,5)
        z=(1-y*y+2*I*y)/(1+y*y)
        A=T(x*z)
        H=(B-A.H*B.inv()*A).applyfunc(expand)
        assert H.H==H and H[0,0]>=0 and H[1,1]>=0 and expand(H.det())>=0
        cnt+=1
        P=eye(2)
        for k in range(1,8):
            P=(P*A).applyfunc(expand)
            h=P.trace()
            assert expand(h*h.conjugate())<=(B**k).trace()**2
            cnt+=1
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
