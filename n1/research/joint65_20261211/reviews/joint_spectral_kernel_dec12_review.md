# Independent AI technical review of the displaced spectral kernels

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) at the corrected pin, for the stated pure gauge event, $t>0$, $q/t\to0$, $m/t\to\alpha$. Uniformity in the displacement refers to the translated sum of block trace norms. The proof supplies neither pointwise convergence at each individual site nor a bound at physical inverse-side resolution.

## Immutable inputs and scope

[Corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ed070fb85cd0b5b54efc67d6a7165c95d2939790) `ed070fb85cd0b5b54efc67d6a7165c95d2939790` has sole parent `314d23f34e1686ecb6934e697b5a0fd971de397a`. The original submission added the first two files to `cc081c029e029bc863b06ce40eb4480b15935abf`. The three preceding proofs match their earlier revisions. The last four files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `joint_spectral_kernel_dec12.md` | `3b871b3ca03f9f4b87c7788cb96c6f3da4a1df68` |
| `check_joint_spectral_kernel_dec12.py` | `fd2a9a1e8442453446c641e4dc7e69be0471cf9d` |
| `joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |

The earlier proof blob `0c8507b8df718bb3fee56fc241b75cfeea462920` relied on the inherited nonnegative threshold convention. I flagged the literal negative sequence $t=-\sqrt q$, $m=0$, which would make the projection empty and violate (2). The corrected pin adds exactly $t>0$ and leaves the checker and all estimates unchanged.

## Resolvent filter and displaced blocks

The sign difference is $2is(A^2+s^2)^{-1}$. At $s_j=t\sqrt{v_j}$ the prefactor in (3) yields $t^2c_j(A^2+v_jt^2)^{-1}$. The partial fraction residues are the stated $c_j$ and their sum is zero by the decay at infinity. The free term under column transport is exact by linearity. The trace-norm quadratic cost divided by $Vt^4$ is bounded by $C_B[(q/t)^3+(q/t)^4]$ for fixed heights.

For each fixed displacement, the partial polar isometry of the block from $y$ to $y+a$ has adjoint from $y+a$ back to $y$. These reverse blocks have disjoint inputs and disjoint outputs, hence form a contraction. Pairing with this contraction gives exactly the sum of the selected block trace norms. Multiplication of each free block by its own unitary and by $\chi\in[0,1]$ only decreases this sum. No global unitary implementing all the column frames is needed.

## First residual at distinct endpoints

The real shift derivative of order $j$ is $i^j j!(A_{\rm f}-is)^{-j-1}$. The thermal grid permits the same smooth inner cutoff as in the projected proof, including $s=0$. On a piece of scale $h'$ the sample bound $CV(h')^4$ and localized derivative bound $C_l(h')^{-1-j-l}$ give $C_l(h')^{3-j}(1+h'd)^{-l}$ by finite differences. Summing at $1/r$ yields $Cr^{j-3}$ for $j\le2$. This is uniform on the two mass intervals. The commutator and distant tails cost at most $Ct\sqrt V$ after multiplication by $K_{-s}^*$ and the filter. The relative cost $C/(N^2t^3)$ vanishes since eventually $t\ge q$ and $\beta/N^2\to0$.

In the remaining column term, the changed operator and the choices of cutoff and discarded spatial regions are independent of $s$. A derivative therefore acts only on the free kernel. For fixed offset $b$ the translated mean of the changed hop is bounded by the square root of its translated mean square. This gives $\sqrt{r/\beta}+r\beta^{-5/6}$ by the projected strip bound. The exponential convolution absorbs powers of the hop displacement, giving (6) for Wilson and for the full overlap contour.

Fix $z-y$ while translating the two endpoints. For the matrix product $K_{-s}(z,y+a)^*L_s^{\rm int}(z,y)$ the two column frames can differ. Its translated mean norm at derivative order $j\le2$ is bounded by

$$
 C_B r_1^{-3}r_2^{-3}
 \left(\sqrt{r_2/\beta}+r_2\beta^{-5/6}\right)
 \max(r_1,r_2)^j .
$$

Use the pointwise derivative estimate on the first factor and the translated estimate on the second. Passing to trace norm costs at most twelve. Taylor expansion before taking norms cancels the constant by antisymmetry and the linear term by $\sum_j c_j=0$, since $s_j/\sqrt{v_j}=t$. The integral second-order remainder and the original bound give the minimum in (7).

At dyadic maximum radius $R$ one kernel costs $R^{-3}$ and the sum of the other over its ball costs at most $CR$. This is uniform in both centers, including offsets at half a period and all blocks where $\chi$ vanishes. Below $1/t$ the sums after extracting the powers of $\beta$ are controlled by $t^3 R^{1/2}$ and $t^3 R$ per scale. Above it they cost $tR^{-3/2}$ and $tR^{-1}$. After summation and division by $t^4$ the result is at most

$$
 C_B\left[(q/t)^{3/2}+\sqrt q\,(q/t)^2\right]\longrightarrow0 .
$$

This controls the first residual with no diagonal color-trace assumption.

## Sharp threshold and free normalization

The count at height $t$ costs $C_B Vt^4$ since $q\le t$ eventually. Higher dyadic bands carry relative factors bounded by $C2^{-2j}$ after multiplication by $(1+A^2/t^2)^{-3}$. The free grid gives the same estimate. Thus uniform errors after division by $w^3$, $w=(1+x)^{-1}$, cost at most a fixed multiple of that error in the normalized displaced sum.

For coalescing positive heights the divided filters converge uniformly on the closed interval $0\le w\le1$ to $(1+(v-1)w)^{-3}$. At $v=1$ their successive parameter derivatives are

$$
 \left.\partial_v^j(1+(v-1)w)^{-3}\right|_{v=1}
 =(-1)^j\frac{(j+2)!}{2}w^j .
$$

Uniform finite differences and polynomial approximation give every compactly supported continuous test, whose divided form extends by zero at $w=0$. Approximation parameters may be fixed before taking the lattice limit, so close-height constants do not require uniformity in the height separation.

At momentum $tp$ the Wilson squared symbol divided by $t^2$ tends to $\alpha^2+|p|^2$. For overlap the height-one Wilson kernel square differs from one by a term bounded by $C t^4$ on bounded $p$. The half-overlap squared symbol divided by $t^2$ thus tends to $|p|^2/4$ at zero mass, and the exact massive square adds $\alpha^2$ in the limit. The lower grid bounds localize each compact spectral test in a fixed rescaled ball. Since $Nt\to\infty$, the shifted mesh gives (9) with all twelve complex slots.

At displacement zero the transported free diagonal is the original one. This gives the interacting continuous-test trace limit uniformly on the event. Upper and lower ramps bracketing the sharp indicator differ only in the band $[1-\epsilon,1+\epsilon]$. In units of $12(\pi^2/2)/[(2\pi)^4c^2]$ its limiting mass is

$$
 (1+\epsilon-\alpha^2)_+^2-(1-\epsilon-\alpha^2)_+^2
 \le4\epsilon,\qquad 0<\epsilon\le1.
$$

It equals $\epsilon^2$ at $|\alpha|=1$. The block contraction bound applies to both ramp errors, including equality at the threshold. Sending $\epsilon$ to zero after the lattice limit gives (1). The unit coefficient is $3/(8\pi^2 c^2)$, hence $3/(8\pi^2)$ and $6/\pi^2$ respectively in (2).

## Exact replay

The unchanged submitted checker reported 6,544 counted tests. My four independent scripts passed **8,695** assertions, respectively 490, 2,680, 5,108 and 417. Run the following from a checkout containing the correction.

The first tests the rational filter with opposite signs and both residual terms on thermal chains with the two zero-spatial-momentum symbols, including negative Wilson mass, color holonomy, a zero mode and the spatial cutoff. The second checks trace-norm domination by endpoint factors for nonnormal matrices and every displacement. The third enumerates all displacements on small four-tori and tests the two dyadic sums at nondyadic scales. The last checks finite-difference moments, the free expansions with the leading half-trace deficit and the fourth-order pair terms, and shrinking threshold bands.

~~~sh
git show ed070fb85cd0b5b54efc67d6a7165c95d2939790:n1/research/joint65_20261211/check_joint_spectral_kernel_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as Q, eye, zeros, diag
from math import prod
def block(D):
    Z=zeros(D.rows)
    return Z.row_join(D.T).col_join(D.row_join(Z))
roots=(Q(1,2),Q(1),Q(3,2))
coeff=[1/prod(b*b-a*a for b in roots if a!=b) for a in roots]
cnt=0
for n in (6,7,11):
    E=eye(2*n)
    T=zeros(n)
    for i in range(n):T[i,(i+1)%n]=1 if i<n-1 else -1
    u=[-1 if i==1 else 1 for i in range(n)]
    U=diag(*u)*T
    def offset(x,y):return ((x-y+n//2)%n)-n//2
    def path(x,y):
        k=offset(x,y)
        return prod(u[j%n] for j in range(y+min(0,k),y+max(0,k)))
    W=Matrix(2*n,2*n,lambda i,j:path(int(i),int(j)))
    C=Matrix(2*n,2*n,lambda i,j:max(0,min(1,2-Q(10,n)*abs(offset(i,j)))))
    def mask(X):return W.multiply_elementwise(C).multiply_elementwise(X)
    for t in (Q(1,5),Q(1,11)):
        for a,b in [(1-t,1),(1,1),(1+t,1),(Q(1,2),Q(1,2)),((1+t)/2,(1-t)/2)]:
            F=block(a*eye(n)-b*T)
            A=block(a*eye(n)-b*U)
            H=E
            Hf=E
            linear=quadratic=zeros(2*n)
            for c,b0 in zip(coeff,roots):
                s=t*b0
                H=H*(A**2/t**2+b0*b0*E)
                Hf=Hf*(F**2/t**2+b0*b0*E)
                R=(A**2+s*s*E).inv()
                Rf=(F**2+s*s*E).inv()
                K=mask(F*Rf)
                M=mask(s*Rf)
                L=A*K+s*M-E
                B=A*M-s*K
                D=K.T*B+M.T*L
                Y=L.T*R*(A*B+s*L)+B.T*R*(A*L-s*B)
                assert s*R==M-D+Y
                linear=linear+t*c*D/b0
                quadratic=quadratic+t*c*Y/b0
                cnt+=1
            X=H.inv()
            Y=mask(Hf.inv())
            assert X==Y-linear+quadratic
            cnt+=1
            for d in range(n):
                pairs=[((y+d)%n,y) for y in range(n)]
                assert all(X[i,j]==(Y-linear+quadratic)[i,j] for i,j in pairs)
                if min(d,n-d)*5>=n:
                    assert all(Y[i,j]==0 for i,j in pairs)
                    cnt+=1
                cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as Q, eye, diag
def reflection(v):return eye(v.rows)-2*v*v.T/v.dot(v)
def block(X,i,j):return X[2*i:2*i+2,2*j:2*j+2]
cnt=0
for n in range(4,16):
    U=reflection(Matrix([(-1)**j*(j+1) for j in range(2*n)]))
    V=reflection(Matrix([3*j-2*n for j in range(2*n)]))
    for a in [[j%7-3 for j in range(2*n)],[int(j%3==0) for j in range(2*n)]]:
        D=diag(*map(abs,a))
        X=U*diag(*a)*V.T
        A=U*D*U.T
        B=V*D*V.T
        for d in range(n):
            total=0
            for i in range(n):
                j=(i+d)%n
                Y=block(X,j,i)
                u=(block(A,j,j).trace()+block(B,i,i).trace())/2
                assert (Y.T*Y).trace()+2*abs(Y.det())<=u*u
                total+=u
                cnt+=1
            assert total==D.trace()
            cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from itertools import product
from math import lcm
from fractions import Fraction as F
cnt=0
for n in (4,5,6):
    pts=list(product(range(n),repeat=4))
    L=lcm(*range(1,2*n+2))**3
    def r(b):return 1+sum(min(i,n-i) for i in b)
    dist={b:r(b) for b in pts}
    for a in pts:
        bins={}
        for b,v in dist.items():
            u=dist[tuple((x-y)%n for x,y in zip(b,a))]
            R=2**(max(u,v).bit_length()-1)
            bins[R]=bins.get(R,0)+(L//u**3)*(L//v**3)
        for R,h in bins.items():
            assert h*R*R<=64*L*L
            cnt+=1
for i in range(1,47):
    t=F(1,i*i)
    a=b=0
    for j in range(64):
        R=2**j
        f=F(1,R)*min(1,t*t*R*R)
        a+=f*F(1,2**(j//2))*(F(3,4) if j%2 else 1)
        b+=f
    assert a<=7*t/i and b<=4*t
    cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from sympy import symbols, Rational as Q, factorial, binomial, diff, simplify, sqrt, limit
from math import comb
w,v,t,A,p,h=symbols('w v t A p h',positive=True)
cnt=0
for j in range(11):
    assert simplify(diff((1+(v-1)*w)**-3,v,j).subs(v,1)-
                    (-1)**j*factorial(j+2)*w**j/2)==0
    cnt+=1
    for k in range(j+1):
        assert sum((-1)**(j-i)*comb(j,i)*i**k for i in range(j+1))==(
            factorial(j) if k==j else 0)
        cnt+=1
W=t*t*p/2
B=t**4*h
wil=A*A*t*t+2*(1+A*t)*W+2*B
ov=A*A*t*t+(1-A*A*t*t)*(1+(W-1)/sqrt(1+2*B))/2
for z,c,b in [(wil,Q(1),Q(3,8)),(ov,Q(1,4),Q(6))]:
    assert limit(z/t**2,t,0)==A*A+c*p
    assert 12/(32*c**2)==b
    cnt+=2
    for j in range(13):
        a=Q(j,8)
        for k in range(1,13):
            e=Q(1,2**k)
            upper=max(0,1+e-a*a)**2
            lower=max(0,1-e-a*a)**2
            assert 0<=upper-lower<=4*e
            if a==1:assert upper-lower==e**2
            cnt+=1+int(bool(a==1))
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
