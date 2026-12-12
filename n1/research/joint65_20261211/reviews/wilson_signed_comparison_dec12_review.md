# Independent AI technical review of the signed Wilson comparison

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 and C18 at B08.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (2)–(8) on (1), including the complete centered complex mass norm, the row supremum and both endpoints of the anchor interval, for each fixed finite $p\ge1$. The denominator is the original signed $Z_m$. The bound remains extensive and supplies no critical mass determination.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/cc081c029e029bc863b06ce40eb4480b15935abf) `cc081c029e029bc863b06ce40eb4480b15935abf` adds only the first two files to its sole parent `d5050662939f9eae94e5ea8c3ac930bc74ee2f63`. The following four proofs match their named predecessors. The remaining files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_signed_comparison_dec12.md` | `1b60d1049d5084f067b900aaf554094ca3f539dd` |
| `check_wilson_signed_comparison_dec12.py` | `0e243d2f634436d497109c09ed1dac7ef0ac8c3c` |
| `joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `wilson_clipped_rows_dec12.md` | `f734425ee6883558e5ac8af931435d0f700ccf2d` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `../joint60_followup_20261209/wilson/full_source_negative_mass_bound.md` | `ae870a3329a7fc269c5150e58ca64b5317d3faac` |

## The real anchor and the exceptional event

The canonical transfer is positive for $1+m>0$ on the thermal Hilbert space with the full gauge projection. Its expansion in $1+m$ has positive operator coefficients by the unoccupied-mode products of the spatial Wilson form. Against a positive Schatten dual test each coefficient is nonnegative. The logarithm of the resulting exponential sum is convex in $\log(1+m)$, and taking the supremum and multiplying by the time period gives convexity of $\log Z_m$. The degree bound gives slope between $0$ and $6V$. This argument works for either parity, including when coefficients of a trace of noncommuting products have no assigned sign.

For $u=\beta^{-1}$ use the fieldwise clipped estimate at the real mass $a$. The thermal grid excludes zero on both parities. Neither the column cutoff nor the finite-difference proof of the free bound requires an even period. There are $6V$ skew pairs, so the canonical negative exponent contributes sign one. On every field $P_a\le C(u)$ at that mass, with equality at $a\ge u$. The single-face comparison with constant collar gives

$$
 \log\mathbb E_{\rm g} e^{\beta E/4}\le(9/2)V\log 2 .
$$

Indeed four axis choices in Hölder count each of $6V$ faces twice. With $\varepsilon_\beta=(1+\log\beta)^2/\beta$ as in the pure moment argument, concavity at power $8C\varepsilon_\beta\le1$ yields

$$
 \log\mathbb E_{\rm g}(P_a e^{-f(a)})^2\le C' V\varepsilon_\beta .
$$

The additive $(1+\log\beta)^2+Vu^4$ is absorbed. On the shell $\beta E\le C_0V$ of pure probability at least $1/2$ the lower bound for the same clipped product gives $\log(Z_a/Z_{\rm g})-f(a)\ge-C'V\varepsilon_\beta$ when $a\ge u$. For $a<u$ compare to $u$ itself. The transfer slope costs at most $6Vu$ and the free slope at most $CVu$. This establishes the same lower bound everywhere in (1).

Cauchy–Schwarz under the pure law now gives

$$
 \log\mathbb P_a(\mathcal B)
 \le -BVq^2/2+C''V\varepsilon_\beta
 \le -BVq^2/3,
 \qquad
 \varepsilon_\beta/q^2=(1+\log\beta)^2\beta^{-1/3}\longrightarrow0 .
$$

The required cutoff may depend on $B$. The positive law is used only at $a$.

## Uniform spectral estimates and signed tangent

At $a\ge N^{-2}$, $a^{-1}\le N^2\le Vq^2$ and $Va q^2\ge N^2q^2\ge1$ eventually. Thus the finite-period term in the sitewise bound is absorbed. Translation including the thermal seam gives the same free site derivative at every site. This proves (5), also for $a>q^2$ since $q^4/a\le q^2$ and $\beta^{-1}(1+\log\beta)\le C q^2$.

Integrating the heat count on $[a,1]$ against $t^{-2}$ and $2t^{-3}$ gives terms bounded by $C[a^{-1}+V]$ and $C[a^{-2}+V\log(1/a)]$, respectively. The higher singular values add at most $12V$ to either bound. On the good event, for $a<q^2$ the sharper count gives

$$
 a^2\|G\|_{\rm HS}^2
 \le C_B[1+Va^2(1+\log(q^2/a))]\le C'_B Va q^2
$$

by $1+\log(q^2/a)\le q^2/a$. For $a\ge q^2$, the integral of $2t^{-3}(t^4+q^4)$ between $a$ and one is $1-a^2+q^4(a^{-2}-1)\le2$. Hence the cost is at most $C_B Va^2\le C_B M_0 Va q^2$. On every field $|S_a|\le\|G\|_1/2\le CV$, so (4) and (5) give $|\mathbb E_a S_a-f'(a)|\le C_{B,M_0}Vq^2$.

At the positive anchor $\partial_a\log Z_a=\mathbb E_a S_a$ by finite-volume differentiation. For $r=(1+m)/(1+a)$, eventually $1/2\le r\le1$ uniformly, and

$$
 0\le m-a-(1+a)\log r
 \le (1+a)(1-r)^2/r\le 8a^2 .
$$

The supporting line for the original $\log Z_m$ therefore gives (7) with the stated lower sign. Its error consists of $C Va^2+C_{B,M_0}Va q^2$. There is no differentiation under a signed probability at $m$.

## Complex masses, centering and moments

A complex scalar mass on the full site block commutes with $C$ and transposes to itself. Hence $CD_{m+\delta}$ remains skew. In the skew basis the full exterior Hilbert norm squared at $h^2=a$ is the product of $\sigma_i^2+a^2$ over skew pairs. This is the square root of $\det(D_{m+\delta}^*D_{m+\delta}+a^2)$ including the zero blocks. Its fourth-root determinant norm is $e^{F_{m+\delta}(a)}$.

Congruence by $G$ multiplies that determinant by $|\det G|^2=P_a^{-4}$. The resulting positive matrix is $(1+\Delta G)^*(1+\Delta G)+a^2G^*G$. Subtracting identity in its trace gives

$$
 2\operatorname{ReTr}(\Delta G)+\|\Delta G\|_{\rm HS}^2+a^2\|G\|_{\rm HS}^2 .
$$

Dividing by four proves (8) by $\log x\le x-1$. This argument is valid at singular complex perturbations and requires no smallness of $\|\Delta G\|$. At the real anchor the local traces are real by chirality Hermiticity. The linear part therefore equals

$$
 (m-a) S_a+
 \frac12\sum_{x\ \mathrm{sites}}\operatorname{Re}\delta_x\operatorname{tr}_x G .
$$

The sitewise absolute sum in (5) controls every choice of the phases. Changing the center from $f'(a)$ to $f'(m)$ costs at most $C M_0 Va^2$ by the uniform free second derivative. The quadratic term is controlled by $\|\Delta\|\le(2+M_0)a$ and the preceding good-event estimate. The signed tangent cancels $(m-a)f'(a)$ after addition of $\log(Z_a/Z_m)$.

On all fields, the absolute linear cost is bounded by $C_{M_0}a(V+1/a)$ and the quadratic cost by $C_{M_0}[1+Va^2(1+\log(1/a))]$. Both fit $C_{M_0}Va$. The free center and transfer slope have the same bound. This constant is independent of $B$, so the choice $B/3\ge pC_{M_0}M_0+1$ is noncircular. The exceptional part of the moment is at most

$$
 \exp\!\left(pC_{M_0}Va-BVq^2/3\right)\le e^{-Vq^2}.
$$

Adding the good contribution costs at most another $\log 2$, absorbed by $Va q^2\ge1$. This proves (2), uniformly for the stated anchor choices with the supremum over $\delta$ inside the moment. At $p=1,\delta=0$ the $P_a/Z_a$ density cancels its reciprocal exactly. The triangle inequality and $\sigma_i\le\max(\sigma_i,a)\le\sqrt{\sigma_i^2+a^2}$ yield (3). At $a=M/\beta$ the exponent is bounded by $C_M V\beta^{-5/3}$.

For the row comparison the Hermitian part is bounded below by $W-(1+M_0)a$. The two skew-block averages apply with $u=a$ and $b=(1+M_0)a$. The factor $C_1=(6+M_0)C_4^2$ suffices in the submitted normalization. Since the saturation probability is at most one, division by the product of the stated row factors leaves at most the clipped product, hence at most $e^{F_{m+\delta}(a)}$. Each nonzero row can be rescaled to its unit sphere by homogeneity. The denominator there is continuous and strictly positive. A finite maximum over degrees and compact suprema in rows and masses are measurable. Hölder against a gauge spectator uses the conjugate exponent in the anchor law, including the essential supremum at $p=1$.

## Exact replay

The submitted checker reported 10,164 counted tests. My three independent scripts passed **9,976** assertions, respectively 361, 783 and 8,832. Run the commands from a checkout containing the submission.

The first script tests a transfer with positive noncommuting coefficients for which the cube trace has coefficient $-6$ at degree $21$. The supporting-line test uses rational enclosures for logarithms by the odd series at $(y-1)/(y+1)$ with a geometric remainder after rescaling to $[1,2]$. The second tests all complementary skew minors in eight coordinates including exact kernels, complex site increments, the determinant ratio and local trace. The third checks the exponent budgets across anchor regimes and several nonintegral moment orders, followed by explicit two-point changes of probability.

~~~sh
git show cc081c029e029bc863b06ce40eb4480b15935abf:n1/research/joint65_20261211/check_wilson_signed_comparison_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from sympy import Matrix, eye, Poly, symbols, expand, Rational as Q
from fractions import Fraction as F
x=symbols('x')
u,v,w=Matrix([1,0]),Matrix([1,1]),Matrix([1,-2])
terms={0:eye(2),1:u*u.T,4:v*v.T,16:w*w.T,18:u*u.T}
T=sum((x**j*A for j,A in terms.items()),0*eye(2))
def log_bounds(y):
    if y==1:return (F(0),F(0))
    if y<1:
        a,b=log_bounds(1/y)
        return -b,-a
    k=0
    while y>2:y/=2;k+=1
    z=(y-1)/(y+1)
    s=2*sum(z**(2*j+1)/(2*j+1) for j in range(10))
    e=2*z**21/(21*(1-z*z))
    if not k:return s,s+e
    l,h=log_bounds(F(2))
    return s+k*l,s+e+k*h
cnt=0
P=eye(2)
for n in range(1,8):
    P=(P*T).applyfunc(expand)
    if n<3:continue
    Z=Poly(P.trace(),x)
    if n==3:
        assert Z.nth(21)==-6
        cnt+=1
    for k in (4,8,16,64):
        a=Q(1,k)
        t=1+a
        W=T.subs(x,t)**(n-1)
        coeff={j:(A*W).trace() for j,A in terms.items()}
        assert min(coeff.values())>=0
        z=Z.eval(t)
        slope=t*Z.diff().eval(t)/z
        assert slope==n*sum(j*b*t**j for j,b in coeff.items())/z
        assert 0<=slope<=18*n
        cnt+=3
        for m in (-a,-a/3,0,a/2,a):
            y=1+m
            h=Z.eval(y)
            dual=sum(b*y**j for j,b in coeff.items())
            assert dual**n<=h*z**(n-1)
            assert h>=z*(y/t)**(18*n)
            left=log_bounds(F(h/z))[0]
            right=F(slope)*log_bounds(F(y/t))[1]
            assert left>=right
            cnt+=3
print(cnt)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, diag, zeros, eye, I, Rational as Q, expand, re
from itertools import combinations
def pf(A,L):
    if not L:return 1
    return sum((-1)**(j+1)*A[L[0],L[j]]*pf(A,L[1:j]+L[j+1:])
               for j in range(1,len(L)))
C=zeros(4).row_join(eye(4)).col_join((-eye(4)).row_join(zeros(4)))
idx=tuple(range(8))
cnt=0
for j in (0,1,2):
    R=diag(Matrix([[0,j,0],[-j,1,1],[0,-1,2]]),3)
    for a in (Q(1,4),Q(1,11),Q(1,49)):
        A=diag(R,R.T)+a*eye(8)
        G=A.inv()
        p=pf(-C*A,idx)/pf(C,idx)
        assert A.det()==p*p and p>0
        cnt+=1
        for m in (-a,0,a):
            for delta in [(0,0,0),(-m,I*a,-I*a),(a,a*I/2,-a),(0,-a,I*a)]:
                delta=delta+(0,)
                B=diag(*delta,*delta)+(m-a)*eye(8)
                D=A+B
                H=-C*D
                assert H.T==-H
                terms=[]
                for k in range(5):
                    terms.append(sum(expand(abs(pf(H,L))**2)*a**(8-2*k)
                                    for L in combinations(idx,2*k)))
                assert terms[0]==a**8 and terms[-1]==expand(abs(D.det()))
                M=D.H*D+a*a*eye(8)
                assert sum(terms)**2==expand(M.det())
                T=(G.H*M*G).applyfunc(expand)
                assert expand(T.det()*p**4-M.det())==0
                assert T==((eye(8)+B*G).H*(eye(8)+B*G)+a*a*G.H*G).applyfunc(expand)
                local=sum((m-a+re(delta[i]))*G[i,i] for i in range(4))
                assert expand(T.trace()-8-4*local-
                       ((B*G).H*B*G+a*a*G.H*G).trace())==0
                assert expand(((B*G).H*B*G).trace())<=9*a*a*(G.H*G).trace()
                cnt+=7
                if j==0 and delta[0]==-m:
                    assert D.det()==0 and terms[-1]==0 and sum(terms)>0
                    cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
cnt=0
for p,M in product((F(1),F(7,6),F(3,2),F(5),F(101,2)),(1,2,7,19)):
    C=2+M*M
    B=3*(p*C*M+2)
    for j in (1,3,7,12,16):
        k=2**j
        beta=k**3
        q=F(1,k)
        u=F(1,beta)
        for a in (q**8,u/2,u,q*q/2,q*q,M*q*q):
            if a>M*q*q or a>F(1,4):continue
            assert p*C*a-B*q*q/3<=-q*q
            assert a*a<=M*a*q*q
            assert q**8<=a
            cnt+=3
            if a<=q*q:
                assert a*a*(1+q*q/a-1)<=a*q*q
                cnt+=1
            else:
                assert 0<=1-a*a+q**4*(1/a**2-1)<=2
                cnt+=1
            for m in (-a,0,a/3,a):
                r=(1+m)/(1+a)
                assert (1+a)*(r-1)==m-a
                assert 0<r<=1 and (1+a)*(1-r)**2/r<=8*a*a
                cnt+=2
            for e in (B/12,B/20,B/100):
                assert -B/2+e/2+e<=-B/3
                cnt+=1
for j in range(1,12):
    k=2**j
    good=F(1)-F(1,2**(6*k))
    bad=1-good
    weight=F(2**(2*k))
    norm=good+bad*weight
    assert norm>=1 and good+bad*weight**2<=2
    assert bad*weight/norm<=F(1,2**(2*k))
    cnt+=2
    for p in (1,2,3,4,6):
        t=F(2**(k//p))**p
        assert bad*weight*t/norm<=F(1,2**k)
        assert (good+bad*weight*t)/norm<=2
        cnt+=2
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
