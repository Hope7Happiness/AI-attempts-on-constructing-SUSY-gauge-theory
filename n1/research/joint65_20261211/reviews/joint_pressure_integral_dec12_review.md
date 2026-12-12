# Independent AI technical review of the two pressure integrals

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) at the corrected pin. On Wilson the signed comparison (1) and moments (2) hold for every sufficiently large integer side and $-M\beta^{-111/440}\le m\le m_1$. The clipped comparison (3) holds on each fixed compact interval in $(-1,\infty)$. On overlap all three use $N=32\cdot3^j$ and $0\le m\le1$. The constants for moments may depend on the fixed finite order $p\ge1$. These estimates leave the fixed negative Wilson endpoint in signed units and a bounded terminal ratio open.

## Immutable inputs and correction

[Corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d60c961bd7e1dedecddad16c665f0a551599f147) `d60c961bd7e1dedecddad16c665f0a551599f147` has sole parent `99c41189b1e7eebba252fb58771706ad2bfec58e`. The original submission added the first two files to `05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4`. The following six proofs match their cited predecessors. The remaining files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `check_joint_pressure_integral_dec12.py` | `f88a44bdf296480fe656a80fccf2b5f16eb6b58b` |
| `wilson_quartic_dec12.md` | `db2ced49704d3ae138cdd3ca7130e460e9a13f06` |
| `joint_degree_law_dec12.md` | `cc39d36f6873dd31a78242c4be8d948e5f96ad95` |
| `joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `overlap_quadratic_pressure_dec12.md` | `4bc500ff62b9341f393e884095f4fc19c1f15b34` |
| `overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `overlap_low_pressure_dec12.md` | `30ce1de85f69981e1420aa98f6262a5bd2394123` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `overlap_large_frames_dec12.md` | `2329ed4ed2b03197588092f2a03a57d37b38b7fb` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

The previous proof blob `5c7cf7d1eed30739fa89b4c00439dd79c7a86562` said every integer period without repeating the inherited large-volume qualification. I flagged $N=5$, $\beta=2$, $M=4$. The printed lower endpoint then allows $m=-2$, where temporal momentum $\pi$ and zero spatial momentum give a free Wilson zero. The correction explicitly requires sufficiently large $N$ in the general statement and the Wilson domain. The lower endpoint then lies inside a common compact interval above $-1$. The checker is unchanged.

## Normalization and vertices

One fundamental quaternion logarithm is $-i\boldsymbol X\cdot\boldsymbol\sigma$. The second-order Taylor coefficient of the single-face deficit is half the squared linear curl. Its Gaussian covariance in the face coordinates is the periodic curl projection. Indeed, at nonzero momentum the curl is exterior multiplication by the forward difference vector and its nonzero squared singular values equal $\lambda(q)$. Independent real link colors with covariance $1/\lambda(q)$ there realize the prescribed face covariance exactly. The constant mode is absent.

In the canonical color basis $L_j=2\operatorname{ad}(T_j)$ has eigenvalues $0,\pm2i$, giving $\operatorname{tr}L_j^2=-8$. A wave of momentum $p$ in the positive hop contributes $e^{ip_\mu}$. A backward derivative inserts the negative generator at $x-\hat\mu$, hence phase $e^{-i(p+q)_\mu}$. The stencil contributes the second minus sign. The two opposite-momentum derivatives on a single hop both give the same generator square. This recovers (4) including the signs of the contact vertex.

On the real link ray the Hermitian form satisfies $F=\tfrac12\log|\det(A-it)|$. Consequently

$$
 \frac{\mathbb E_X F''}{2V}
 =\frac1{4V}\operatorname{Re}\mathbb E_X\operatorname{Tr}
 (GA''-GA'GA').
$$

The Fourier pair contributes $1/(V\lambda(q))$ exactly once, including self-opposite $q$. Thus the finite sum has prefactor $1/(4V^2)$ and the integral prefactor $1/4$. The Wilson division by the charge Pfaffian is fixed, and the negative exponent contributes $(-1)^{6V}=1$.

The overlap variable term is $(1-m)$ times the positive Wilson Riesz projection up to a constant matrix. Its contour derivatives therefore have prefactor $1-m$, with ordered insertions $R H'R$ and $R H''R+2R H' R H' R$. Both pieces of the second derivative enter in addition to the negative mixed resolvent term. At $m=1$ both overlap vertices vanish and the pressure correction is zero. The original collar is retained in its pure law.

## Integrability and grid errors

The free shifted Wilson symbol squared is bounded below by $m^2+c_J|p|^2$ for the entire compact mass interval by the positive minimum of $1+m$. The half-overlap square at mass $m$ dominates its massless value, itself bounded below by $c|p|^2$ in the principal cube. All vertex first derivatives are bounded, using the fixed Riesz contour on overlap. Thus a resolvent derivative costs at most $C|p|^{-2}$. For fixed periodic $q$ the shift $p\mapsto p+q$ permutes the thermal grid. Hölder with exponents $3/2$ and $3$ bounds the mean of $|p|^{-2}|p+q|^{-1}$ by the third inverse moment. This moment is bounded in dimension four for the continuum and the shifted grid of either parity. The remaining $|q|^{-2}$ is integrable with the zero mode excluded in the sum. This proves uniform mass and shift Lipschitz bounds.

With $\delta=N^{-1/20}$ the $q$ ball costs $C\delta^2$. Either fermion ball costs $C\delta$ by Cauchy–Schwarz, since the inverse-square moment in the ball costs $C\delta^2$. The cutoff amplitude costs $C\delta^{-4}$ and its Lipschitz bound $C\delta^{-5}$. The cell error is $C N^{-1}\delta^{-5}=C N^{-3/4}$. This proves (6).

## Spectral subtraction and local expansion

For $\sigma\le u$ the smooth-minus-clipped log per full slot lies in $[0,\log(2)/4]$. Above $u$ it is at most $u^2/(4\sigma^2)$. On a band starting at $h=2^j u$ the projected count gives cost at most $C V u^2(h^2+\beta^{-4/3}h^{-2})$. Summing through one and using dimension above one gives $CV(u^2+\beta^{-4/3})$. The free inverse-square moment adds $CVu^2$. The two-sided subtraction between $u$ and $t$ then yields (8), including the extensive free subtraction, at pure failure probability at most $e^{-V\beta^{-2/3}}$.

The changed Wilson stencil lies outside the cube up to one step. Exponential conjugation at rate $c\min(s,1)$ and a complex change of maximum link log at most $ct$ both keep the resolvent at norm at most $2/s$ for $s\ge t$ by a Neumann series. The two endpoint weights supply exponential decay in $tl$. Integrating the resolvent difference and using the two opposite signs for analytic continuation gives the same locality estimate as for the gapped overlap contour. Simultaneous color rotation kills the first variation. The quadratic coefficient costs $Ct^{-2}$ times the squared maximum log and the cubic remainder costs $Ct^{-3}$ times its cube. These use no spectral gap at the interacting Wilson mass.

The rough-face tilt at threshold $\beta^{1/20}$ gives total scaled bad energy at most $V\beta^{-99/100}$ outside the stated exception. At most $C V l^4\beta^{-99/100-1/20}$ centers are affected. The good face chord is bounded by $C\beta^{-19/40}$. A tree link uses at most $Cl$ faces with bounded multiplicity. The linear filling therefore costs $C\sqrt l$ from the face Euclidean norm to the maximum link norm. The transport change costs $Cl^2\beta^{-19/40}$, and in conjugating a face it is multiplied by the additional face chord. Summing over the filling gives the log linearization error $Cl^3\beta^{-19/20}$. Its product with the log bound $Cl\beta^{-19/40}$ produces the $l^4\beta^{-57/40}$ term. The form norm is bounded by $Clt^{-2}$.

On bad centers the above-threshold energy costs at most $Cl^4V\beta^{-99/100}$ after translated incidence. The remaining scaled squared face norm is at most $Cl^4\beta^{1/20}$ per bad center. Multiplication by $Clt^{-2}/\beta$ gives the restored quadratic cost in (9).

The patch estimate extends from the earlier radius to $l=\lfloor\beta^{1/200}\rfloor$. Each patch is retained for a fraction at least $1-Cl/\ell$ of translated partitions, and each face has incidence at most $Cl^4$. Since $l^2\le\ell$, the tilted rebasing error obeys $|z|M l/\ell\le(z^2M^2+1/\ell)/2$. Cutting the boundary changes the curl ranks by at most $CV/\ell$. Open intervals of lengths in $[\ell,2\ell]$ suffice without divisibility. Thus the same two real tilts of size $\sqrt\eta/M$ with $M=Cl^5t^{-2}$ give centered cost $CVM\sqrt\eta/\beta$ and failure probability at most $e^{-V\eta}$. The tree rotation of the full Gaussian ray acts by similarity on the diagonal trace. Its second derivative of the tree log multiplies the vanishing first variation. The Gaussian maximum second moment is bounded by $C(1+\log V)\le C'\beta$. Cauchy on the complex circle of radius $ct/(l\|X\|_\infty)$ therefore restores the original Gaussian Hessian with polynomial prefactors times exponential decay.

## Exact powers and original partitions

The target decay per site before multiplying by $\beta$ is $\beta^{-221/220}$. The following are the decay exponents before logarithmic factors.

| Contribution | Exponent | Excess over $221/220$ |
|---|---:|---:|
| $t/\beta$ | $221/220$ | $0$ |
| $u^2$ | $2$ | $219/220$ |
| count remainder | $4/3$ | $217/660$ |
| cubic | $384/275$ | $431/1100$ |
| tree linearization | $3071/2200$ | $861/2200$ |
| bad diagonals | $51/50$ | $17/1100$ |
| restored bad quadratics | $4259/2200$ | $2049/2200$ |
| centered comparison | $133/132$ | $1/330$ |
| signed Wilson return | $111/110$ | $1/220$ |
| overlap uncapping | $51/50$ | $17/1100$ |

Here $1/200-1/220=1/2200>0$ makes the exponential locality remainder smaller than every required power. All logarithmic factors have a positive excess available. The exceptional scales satisfy $1/12<2/3<99/100<1$. For each fixed mass, the union has pure probability at most $e^{-cV\beta^{-99/100}}$ with uniform constants. The fixed $2p$ log moment bound $C_p V(1+\log\beta)^2/\beta$ is smaller than that exceptional exponent in magnitude. Cauchy–Schwarz therefore controls the discarded $p$ moment even when the leading coefficient is negative. The good probability is at least $1/2$, and (6) replaces the finite sum at cost $C(t+N^{-1/20})$. This gives (3).

At Wilson $m\ge u$, accretivity and the original orientation give $P_m=C_m(u)$. In the remaining stated interval $a=\max(\beta^{-1/3},|m|)$ satisfies $a\ge u$ and $a\le C_M\beta^{-111/440}$. Monotonicity in clipping height and the quartic comparison bound the log price per site by $C_M\beta^{-111/110}(1+\log\beta)^2$. This proves the signed return only in the asserted shrinking negative interval.

On overlap the uncapping set has pure mass at least $e^{-CV\beta^{-51/50}}$. Removing the exception in (7) leaves at least half that mass since $51/50>99/100$ and $V$ dominates all powers of $\beta$. The log ratio and the probability cost are both absorbed since $51/50>221/220$. Positivity permits integration there, including at zero mass. This proves (1) in each original gauge normalization. Subtracting $p$ times its log pressure from (3) gives the upper bound in (2), with Jensen and $C_m(u)\ge|p_m|$ giving the lower bound. The improved sufficient condition in the overlap degree law follows because $\beta^{-4/3}\log\beta$ is smaller than $\beta^{-221/220}$ eventually.

## Exact replay

The submitted checker reported 25,925 counted tests. My four independent scripts passed **4,376** assertions, respectively 88, 128, 2,945 and 1,215. Run the commands from a checkout containing the correction.

The first script tests all four Wilson spin directions in a small $2\times4\times1\times1$ algebraic model, with a real-space inverse Laplacian on the nonconstant sector. It checks the two momentum insertions separately and compares the full sum with the position-space covariance contraction, including self-opposite modes. The second checks the two Riesz derivatives by the projector and commutator identities, including repeated eigenvalues. The third checks the error powers, count sum and retained fractions. The fourth checks the curl covariance projection and shifted-grid shell estimates. The small models test finite identities only.

~~~sh
git show d60c961bd7e1dedecddad16c665f0a551599f147:n1/research/joint65_20261211/check_joint_pressure_integral_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
import sympy as s
from itertools import product
from math import prod
Q=s.QQ_I
def dm(X):return X.to_DM(domain=Q).to_sparse()
def tr(X):return sum((row.get(i,Q.zero) for i,row in X.to_dod().items()),Q.zero)
def shift(n,seam):
    T=s.zeros(n)
    for j in range(n):T[j,(j+1)%n]=1 if j<n-1 else seam
    return T
I=s.I
e=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
k=s.kronecker_product
H=k(Z,Z)
gamma=[k(X,e),k(Y,e),k(Z,X),k(Z,Y)]
P=[H*(s.eye(4)-g)/2 for g in gamma]
R=[H*(s.eye(4)+g)/2 for g in gamma]
T=[k(shift(2,-1),s.eye(4)),k(e,shift(4,1)),s.eye(8),s.eye(8)]
spin=list(product([I,-I],[1,I,-1,-I],[1],[1]))
gauge=list(product([1,-1],[1,I,-1,-I],[1],[1]))[1:]
lap=k(shift(2,1),s.eye(4))
U=s.ones(8)/8
cov=(4*s.eye(8)-lap-lap.T-T[1]-T[1].T+U).inv()-U
L2=0
for j in range(3):
    adj=s.Matrix(3,3,lambda r,c:2*s.LeviCivita(j,c,r))
    L2+=s.trace(adj**2)
assert L2==-24 and cov*s.ones(8,1)==s.zeros(8,1)
cnt=1
for m,t in [(-s.Rational(1,2),s.Rational(1,3)),(0,0),(s.Rational(2,3),s.Rational(1,7))]:
    A=k(H*(4+m),s.eye(8))-sum((k(p,u)+k(r,u.T)
                              for p,r,u in zip(P,R,T)),s.zeros(32))
    G=dm(A-I*t*s.eye(32)).inv().to_sparse()
    D={p:dm(H*(4+m)-sum((P[j]*p[j]+R[j]/p[j] for j in range(4)),s.zeros(4))
                       -I*t*s.eye(4)).inv().to_sparse() for p in spin}
    total=Q.zero
    direct=Q.zero
    for q in gauge:
        lam=Q.from_sympy(sum(2-z-1/s.sympify(z) for z in q))
        L=s.diag(*(q[0]**x*q[1]**y for x in range(2) for y in range(4)))
        for j in range(4):
            def B(U):return dm(-k(P[j],U*T[j])+k(R[j],T[j].T*U))
            C=dm(-k(P[j],T[j])-k(R[j],T[j].T))
            contact=tr(G*C)
            mixed=tr((G*B(L.H))*(G*B(L)))
            a=b=Q.zero
            for p in spin:
                r=tuple(x*y for x,y in zip(q,p))
                V=dm(-P[j]*p[j]+R[j]/r[j])
                W=dm(-P[j]*r[j]+R[j]/p[j])
                a+=tr(D[p]*dm(-P[j]*p[j]-R[j]/p[j]))
                b+=tr(D[p]*W*D[r]*V)
            assert a==contact and b==mixed
            total+=(a-b)/lam
            cnt+=1
    for j in range(4):
        blocks=[]
        for x in range(8):
            U=s.zeros(8)
            U[x,x]=1
            V=dm(-k(P[j],U*T[j])+k(R[j],T[j].T*U))
            W=dm(-k(P[j],U*T[j])-k(R[j],T[j].T*U))
            blocks.append(G*V)
            direct+=Q.from_sympy(cov[x,x])*tr(G*W)
        for x,y in product(range(8),repeat=2):
            direct-=Q.from_sympy(cov[x,y])*tr(blocks[x]*blocks[y])
    assert -24*total/Q(4*8**2)==Q.from_sympy(L2)*direct/Q(4*8)
    cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
import sympy as s
from itertools import product
from random import Random
rng=Random(817004)
def herm():
    X=s.Matrix(4,4,[rng.randrange(-2,3)+s.I*rng.randrange(-2,3) for _ in range(16)])
    return X+X.H
def div(*u):
    v=sorted(u)
    if len(v)==1:return int(v[0]>0)
    if v[0]==v[-1]:return 0
    return s.Rational(1,v[-1]-v[0])*(div(*v[1:])-div(*v[:-1]))
def comm(A,B):return A*B-B*A
def eq(A,B):return (A-B).applyfunc(s.expand)==s.zeros(4)
cnt=0
for x,y in product(range(1,5),repeat=2):
    h=(x,-x,y,-y)
    H=s.diag(*h)
    P=s.diag(*(div(i) for i in h))
    V,W=herm(),herm()
    J=s.Matrix(4,4,lambda i,j:div(h[i],h[j])*V[i,j])
    K=s.Matrix(4,4,lambda i,j:div(h[i],h[j])*W[i,j]+
                      2*sum(div(h[i],h[l],h[j])*V[i,l]*V[l,j] for l in range(4)))
    assert eq(P*J+J*P,J)
    assert eq(P*K+K*P+2*J*J,K)
    assert eq(comm(H,J)+comm(V,P),s.zeros(4))
    assert eq(comm(H,K)+2*comm(V,J)+comm(W,P),s.zeros(4))
    cnt+=4
    for m in [0,s.Rational(1,3),1]:
        B,M=(1-m)*J,(1-m)*K
        assert eq(B.H,B) and eq(M.H,M)
        if m==1:assert B==M==s.zeros(4)
        cnt+=1+int(m==1)
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
e=F(1,220); l=F(1,200); box=F(1,12); bad=F(99,100); face=F(1,20)
d={'resolved':1+e,'u2':2,'q4':F(4,3),'small3':F(57,40)-3*l-3*e,
   'linearization':F(57,40)-4*l-2*e,'badlog':bad+face-4*l,
   'badQ':1+bad-9*l-2*e,'centered':1+box/2-5*l-2*e,
   'signed':4*(F(1,4)+F(1,440)),'uncap':F(51,50)}
from math import isqrt
cnt=0
target=1+e
for k,b in d.items():
    assert b-target==(0 if k=='resolved' else {
        'u2':F(219,220),'q4':F(217,660),'small3':F(431,1100),
        'linearization':F(861,2200),'badlog':F(17,1100),'badQ':F(2049,2200),
        'centered':F(1,330),'signed':e,'uncap':F(17,1100)}[k])
    cnt+=1
assert l-e==F(1,2200) and box-2*l==F(11,150)
assert 1-5*F(1,20)==F(3,4)
assert box<F(2,3)<bad<1<target<F(51,50)
cnt+=3
for j in range(1,45):
    u=F(1,8**j)
    q=F(1,2**j)
    total=0
    for k in range(3*j):
        h=u*2**k
        total+=u*u*((2*h)**4+q**4)/(h*h)
    assert total==F(16,3)*u**2*(1-u*u)+F(4,3)*q**4*(1-u*u)
    cnt+=1
for L in range(2,19):
    for N in range(2*L,6*L+2):
        k=N//L
        lengths=[L]*(k-1)+[N-(k-1)*L]
        cuts=[]
        for a in lengths:cuts.append(sum(lengths[:len(cuts)]))
        assert sum(lengths)==N and min(lengths)>=L and max(lengths)<2*L
        cnt+=1
        for r in range(1,1+isqrt(L)):
            if r*r>L:continue
            lost=sum(any((cut-x)%N in range(1,2*r+1) for cut in cuts) for x in range(N))
            assert lost*L<=2*r*N
            cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
import sympy as s
cnt=0
pairs=list(combinations(range(4),2))
for z in product((1,-1,s.I,-s.I),repeat=4):
    d=[w-1 for w in z]
    lam=s.expand(sum(w*w.conjugate() for w in d))
    if lam==0:continue
    D=s.Matrix([[d[i]*int(k==j)-d[j]*int(k==i) for k in range(4)] for i,j in pairs])
    P=(D*D.H/lam).applyfunc(s.expand)
    assert P.H==P and P.trace()==3
    assert (P*P-P).applyfunc(s.expand)==s.zeros(6)
    cnt+=2
for n in range(3,18):
    def norm(p):return max(min(u,2*n-u) for u in p)
    even=list(range(0,2*n,2))
    odd=list(range(1,2*n,2))
    thermal=Counter(norm(p) for p in product(odd,even,even,even))
    periodic=Counter(norm(p) for p in product(even,repeat=4))
    assert 0 not in thermal and periodic.pop(0)==1
    cnt+=1
    for counts in [thermal,periodic]:
        for j in (1,2,3):
            assert sum(c*F(n,r)**j for r,c in counts.items())<=32*n**4
            cnt+=1
        for R in range(1,n+1):
            assert sum(c for r,c in counts.items() if r<=R)<=16*R**4
            assert sum(c*F(n,r)**2 for r,c in counts.items() if r<=R)<=32*n*n*R*R
            cnt+=2
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
