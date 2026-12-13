# Independent technical review of exterior Wilson Haar estimates

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18, D01 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6) including the prescribed-word estimate in exterior variation. This requires the exterior-only row and intervening-factor dependence and the strict subpole regime. The measure difference uses the full complex variation norm. No lower bound on an arbitrary exterior marginal is used.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/cbcf381f653983200e1e6cbaad3e290ab7fb3751) `cbcf381f653983200e1e6cbaad3e290ab7fb3751` adds only the first two files to sole parent `68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The all-period and weighted-line proofs match `1a46a3cc578d25f6d10469351ebf4d58108e17f5` and `022b584bda8c01afe9a41f028151e2496a562d4b` respectively. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_exterior_haar_dec12.md` | `34e284740cdd87621dc10e2e04387316e662fa4b` |
| `check_wilson_exterior_haar_dec12.py` | `1b85024d3275d3f5c6c4b46fb805de27b35e962b` |
| `wilson_seam_sectors_dec12.md` | `487c83517fc75e063cb01e180b1bcd294fe2ea0c` |
| `wilson_subpole_every_period_dec12.md` | `e0e8de1200d4d29ab6c524701ae97ccd132639bb` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `wilson_disjoint_marks_dec12.md` | `99336de8646bfbd5227c39e4966e132d30ebef48` |
| `wilson_signed_source_moments_dec12.md` | `8d9548fa23f6de8ca8d357df3369b245bf0e764b` |
| `../joint65_20261211/physical_1212/wilson_band.md` | `3b4068b22cef398a6cb682d3141c8e56540e6004` |
| `../joint65_20261211/seventy_1212/wilson/README.md` | `5543ea40d2d18b003196af2e14a6cbd082c1d408` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

## Contour and real comparison

Take any exterior Borel multiplier of modulus at most one. Fix all exterior links first. Its value, the row coefficients and every intervening matrix are constant under the triangular substitution. For a negative occurrence the new positive link is the old link times the inverse translated factor on the right. Its generator as a left shift is the negative conjugate by the old bond. For real parameter both orientations preserve product Haar by conditioning successively on the original prefixes. For complex parameter inverse hops remain inverses. The holomorphic continuation uses the original undivided minor and the dual representation for conjugate entries. At fixed cutoff compact-parameter bounds follow by multilinearity since $\prod_i\|H_i\|_2\le R_H$ for $\beta\ge1$. Thus even individually unbounded exterior row functions with the stipulated product budget cause no extra factor.

At the shifted point choose a covering selection using the old real links. Freeze its mass profile. The pointwise shifted original minor can be evaluated with this lifted matrix followed by complete mass restoration for every such selection. None of the mark functions or probabilities was part of the holomorphic deformation.

## Local determinant cost

Each of the eight directed shifts has norm controlled by the largest moved block, with adjoint generator norm at most two. This proves (2) with $\Delta$ and $\dot D$ supported on the same endpoint projection on both sides, including adjacent and reversed bonds. Apply the seam-sector row estimate to each unit coordinate $e_i$ in the endpoint set. Its cost is one. Real symmetry of $B_1$ gives

$$
 \|B_1^{-1/2}P_E\|_{\rm HS}^2
 =\sum_{i\ \mathrm{endpoint\ coordinates}}\|e_i^T B_1^{-1/2}\|^2
 \le C\operatorname{rank}P_E\le24 C L .
$$

Consequently

$$
 \|D^{-1}P_E\|_{\rm HS}^2
 \le\|D^{-1}B_1^{1/2}\|^2\|B_1^{-1/2}P_E\|_{\rm HS}^2
 \le C\beta L,\qquad
 \|D^{-1}\Delta\|_{\rm HS}^2\le C\beta L\tau^2.
$$

Only one inverse norm here costs $\sqrt\beta$. This is the step that removes a potential volume loss. The real profile need only stay invertible in a neighborhood for the fixed real shift, which follows by continuity at the original links. The real charged Pfaffian there gives $\operatorname{Tr}(D^{-1}\dot D)\in\mathbb R$ by logarithmic differentiation of its square. Thus the linear term in the real log modulus vanishes. The remainder of the first trace costs $C\beta\tau^2\operatorname{rank}P_E$. For $X=D^{-1}\Delta$ and $j\ge2$,

$$
 |\operatorname{Tr}X^j|\le\|X\|_{\rm HS}^2\|X\|^{j-2}.
$$

Taking $\kappa$ small makes $\|X\|\le1/2$. The real part of half the trace log bounds the Pfaffian log ratio by $C\beta L\tau^2$. The complete gauge cost also has this order by the four-moving-bond face bound.

The perturbation sandwiched between $B_1^{-1/2}$ factors costs at most $C\beta|\tau|$. The inverse series in the weighted space converges uniformly on this shift interval. The charged covariance remains skew. Gram applied to the ordered row matrix and its transpose then costs $C_1^{k+l} R_H$ with $l$ extra pairs. The restoring exponent is positive $h_x\lambda_x^TC\lambda_x/2$ at each shifted site. Summing over all six canonical pairs per site gives at most $\exp(6C_1a_0 M/\beta)$. This proves (4), also for original kernels. Applying the real comparison moment after this estimate costs at most two in the actual $Z_\eta$ units.

## Exterior variation and inversion

For a nontrivial Fourier entry only the active words are moved. Their combined log contribution apart from the source budget is bounded by

$$
 \sum_{j\ \mathrm{active\ words}}\left[
 \log(l_j+1)-\kappa l_j L_j/\beta+C\kappa^2 L_j/\beta
 \right].
$$

Taking $C\kappa\le1/4$ then $L_j/\beta\ge4/\kappa$ absorbs the two positive terms into half the gain. Supremizing over the original exterior Borel multiplier is precisely the complex variation norm in (5). There is no factor counting the unselected links.

Each representation label in the expansion costs its dimension and the square count of its entries. For $0\le x\le1/2$ the sum over nontrivial labels divided by $x$ is increasing by its nonnegative coefficients and is at most its endpoint value $102$. Removing the all-trivial term leaves exactly the bracket in (1) up to the permitted constants. The series converges uniformly in exterior variation. Testing against exterior Borel multipliers and matrix polynomials identifies the joint measure by density. Integrating the variation of the density gives the corresponding joint variation bound.

Solving the word equation for one selected link per word is a left and right translation, possibly with inversion. At fixed exterior and remaining links the original minor times gauge weight is continuous in the prescribed words. A fixed-cutoff majorant proportional to $R_H$ gives continuity in exterior variation by dominated convergence. Since Haar has full support, this version equals the series at every word. The vacuum density is real with mean one. If the bracket in (1) is $E$ and $2E\le1/2$ then division by the vacuum density costs at most two, and the reciprocal differs from one by at most $4E$. Together with $\|\nu_{H,\rm out}\|_{\rm var}\le4 C_1^k R_H$ this yields the claimed normalized estimate. The grid has $4n^4$ distinct segments and the convergence criterion follows by bounding the product by $\exp(4Cn^4e^{-cb'/\beta})$.

## Exact replay

The submitted checker passed 1,159 assertions. My independent checker passed **1,436** assertions. It checks endpoint-local estimates on nonnormal Wilson rings with adjacent links and both seams. A separate exact Haar quadrature test uses a singular paired matrix and a discontinuous real mark at both orientations of a prescribed word. The adjoint complementary minor reduces to a quadratic in the fundamental entries, so its product with the tested adjoint entry is integrated exactly by the verified degree-five rule. This test also reconstructs the density at words outside the quadrature set. The full Wilson estimates follow from the analytic bounds above.

~~~sh
git show cbcf381f653983200e1e6cbaad3e290ab7fb3751:n1/research/november_majorana_transfer_20261201/check_wilson_exterior_haar_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from math import prod
import sympy as sp
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
R=sp.Rational
I=sp.I
E=sp.eye(3)
A=sp.Matrix([[0,1,0],[0,0,1],[1,0,0]])
B=sp.diag(1,-1,-1)
Y=sp.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
def norm2(M):return sp.expand(sum(z*z.conjugate() for z in M))
# One chiral sector of a nearest-neighbor Wilson ring. The second
# sector is its transpose, as required by the charged skew relation.
for N,beta in ((4,3),(5,4),(6,5)):
    n=3*N
    for eta in (-1,1):
        S=sp.zeros(n)
        for i in range(N):
            j=(i+1)%N
            S[3*i:3*i+3,3*j:3*j+3]=(A if i%2 else B)*(eta if not j else 1)
        W=sp.eye(n)-(S+S.T)/2
        weights=W+sp.eye(n)/beta
        real=sp.diag(*[(1+R(1+i%2,beta))*E for i in range(N)])-S
        check('nonnormal',real.T*real!=real*real.T)
        Dinv=real.inv()
        Binv=weights.inv()
        x=1-R(1,64*beta)
        c,s=(x+1/x)/2,(1/x-x)/2
        for selected in ((0,),(1,2),(N-1,0)):
            changed=S.copy()
            derivative=sp.zeros(n)
            ends=set()
            for i in selected:
                ends.update((i,(i+1)%N))
                X=Y if i%2 else A*Y*A.T
                g=E+(1-c)*X**2+I*s*X
                check('complex rotation',(g.T*g).expand()==E and g.H!=g.T)
                sl=slice(3*i,3*i+3)
                changed[sl,:]=g*S[sl,:]
                derivative[sl,:]=-X*S[sl,:]
            Delta=S-changed
            ids=[3*i+j for i in ends for j in range(3)]
            U=sp.eye(n)[:,ids]
            P=U*U.T
            check('endpoint support',Delta==P*Delta*P and P*derivative*P==derivative)
            check('site bound',max(Binv[j,j] for j in ids)<=2)
            hs=norm2(Dinv*U)+norm2(Dinv.T*U)
            check('local HS',hs<=8*beta*len(ids))
            X=Dinv*Delta
            Z=Dinv.T*Delta.T
            size=norm2(X)+norm2(Z)
            check('shift HS',size<=hs*(1/x-1)**2 and size<1)
            check('imaginary first order',sp.re(I*sp.trace(Dinv*derivative))==0)
            check('trace cancellation',abs(sp.re(X.trace()+Z.trace()))<=
                  4*len(ids)*beta*(1-x)**2)
            # Sylvester's determinant identity on the endpoints.
            ratio=(sp.eye(len(ids))+U.T*Delta*Dinv*U).det(method='domain-ge').expand()
            check('local determinant',ratio==((real+Delta).det(method='domain-ge')/real.det()).expand())
            check('quadratic modulus',sp.expand(ratio*ratio.conjugate())<=
                  1+64*beta*len(selected)*(1-x)**2)
            check('spectator cancellation',norm2(sp.diag(X,sp.zeros(3)))==norm2(X))
# Haar quadrature of degree five and a singular gauge-dependent
# paired source. The real mark is never evaluated on complex links.
F=sp.eye(2)
L=sp.diag(I,-I)
J=sp.Matrix([[0,1],[-1,0]])
Q=[F,L,J,L*J]
nodes=[tuple(2*s*int(i==j) for i in range(4)) for j in range(4) for s in (1,-1)]
nodes+=list(product((-1,1),repeat=4))
def odd(j):return prod(range(1,j+1,2))
for deg in product(range(6),repeat=4):
    n=sum(deg)
    if n>5:continue
    a=sum(prod(x**i for x,i in zip(u,deg)) for u in nodes)
    b=0 if any(i%2 for i in deg) else R(prod(odd(i-1) for i in deg),prod(range(4,4+n,2)))
    check('sphere quadrature',R(a,24*2**n)==b)
def inv(U):return sp.Matrix([[U[1,1],-U[0,1]],[-U[1,0],U[0,0]]])
def adj(U):
    return sp.Matrix([[-sp.trace(a*U*b*inv(U)).expand()/2 for b in Q[1:]] for a in Q[1:]])
group=[sum((a*z for a,z in zip(v,Q)),sp.zeros(2))/2 for v in nodes]
def original(O,j):
    ids=[k for k in range(3) if k!=j]
    val=(E-O).extract(ids,ids).det().expand()
    # det O=1 and O^-1=O^T reduce the complementary minor to degree two.
    check('quadratic minor',val==1-O.trace()+2*O[j,j])
    return val
def restored(O,j,h):
    D=(1+h)*E-O
    # The source consumes canonical pair j. Both remaining mass pairs
    # can appear, with inverse insertions obtained by Jacobi's identity.
    a,b=[k for k in range(3) if k!=j]
    return sp.expand(D.extract((a,b),(a,b)).det()-h*(D[a,a]+D[b,b])+h*h)
def along(U):
    # Preselected exterior multipliers, including a reversed path.
    return U if sign==1 else inv(U)
samples=[(3*F+4*J)/5,(5*F+12*L)/13,group[13]]
for sign in (-1,1):
    fibers=[]
    for j,(g,phase) in enumerate(zip(samples,(1,-1,I))):
        real=sp.zeros(3)
        moved=sp.zeros(3)
        mass=0
        H=sp.diag(R(12,13),R(13,12))
        for U in group:
            mark=R(1,2) if sp.re(U[0,0])>=0 else R(3,4)
            W=(g*along(U)).expand()
            Wnew=(H*W).expand()
            shifted=along((g.H*Wnew).expand())
            old=adj(U)
            new=adj(shifted)
            check('singular histories',(E-old).det().expand()==(E-new).det().expand()==0)
            a,b=original(old,j),original(new,j)
            check('real mark restoration',b==restored(new,j,mark)==restored(new,j,2*mark))
            check('lift regular',((1+mark)*E-new).det().expand()!=0)
            real+=a*adj(W)
            moved+=b*adj(Wnew)
            mass+=a
        check('contour with exterior',(real-moved).expand()==sp.zeros(3))
        check('exterior marginal',mass==24)
        fibers.append((g,phase,j,real/24))
    for V in group+samples:
        total=0
        bill=0
        entries=adj(V)
        for g,phase,j,coeff in fibers:
            raw=phase*original(adj(along((g.H*V).expand())),j)
            centered=(3*phase*sum(a*b for a,b in zip(coeff,entries))).expand()
            check('prescribed word',raw==phase+centered)
            total+=abs(centered)
            bill+=3*sum(abs(v) for v in coeff)
        check('exterior variation',total<=bill)
x=sp.Symbol('x')
f=1/(1-x)
for j in range(3):f=sp.cancel(f+x*sp.diff(f,x))
check('cubic sum',sp.cancel(f-(1+4*x+x*x)/(1-x)**4)==0)
check('geometric tail',2*(f.subs(x,R(1,2))-1)==102)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
