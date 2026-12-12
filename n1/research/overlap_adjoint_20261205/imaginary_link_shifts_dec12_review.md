# Independent technical review of imaginary link shifts

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C14, C15 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(5) for the complete thermal family, including real and shifted kernels, with sufficiently large cutoff. The collar is a real weight throughout. The integrated estimate is exponential in $Vs$ and gives no cutoff-independent normalization of the terminal top.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a821f23a1d702de4a7e9fd03715a6c04b8192f41) `a821f23a1d702de4a7e9fd03715a6c04b8192f41` has sole parent `bfdc074abab528b60e4b8c2054aff93025262e40`. Input main `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. The first two files are the only additions. The real pressure theorem agrees with `d60c961bd7e1dedecddad16c665f0a551599f147`. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `check_imaginary_link_shifts_dec12.py` | `8104627e805a883ec635cf3a7ee314c1aa947c11` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `marked_locality.md` | `0b5c0f5b8866befacdf4454b1467a008cdf697c7` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../joint65_20261211/physical_1212/terminal.md` | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

## Common complex domain

Take disc radius $R=1/4096$. The adjoint generator has norm at most two. The forward and inverse blocks change by at most $e^{2R}-1\le1/2047$. Each shift is a block permutation, so the norm cost is its largest block change. The Wilson perturbation is bounded by $8/2047<1/128$ for any number of changed links. Thus

$$
 \|1-H(z)^2/256\|
 \le511/512+(26/128+1/128^2)/256<1023/1024.
$$

The binomial series gives a common bound $M=1025/2$ on $\|D_m(z)\|$ by convex combination. On the real diameter the kernel stays gapped, so the real identities apply even if a perturbed real point is outside the collar. The functions $(CD_m(z))^T+CD_m(z)$ and
$\mathrm{spinJ}\,\overline{D_m(\bar z)}\,\mathrm{spinJ}^{-1}-D_m(z)$ are holomorphic and vanish there. Both vanish on the disc. Hence $D_+^*D_+$ is unitarily conjugate to the complex conjugate of $D_-^*D_-$. Their characteristic polynomials agree since their spectra are real. This does not require the two matrices to commute.

For $h=|\tau|/R\le1/2$, the Cauchy coefficient bounds give

$$
 \|D_\pm-D_m\|\le M h/(1-h),\qquad
 \|D_++D_--2D_m\|\le 2Mh^2/(1-h^2).
$$

Expanding the two Gram matrices, the mixed terms cost at most the second right side since $\|D_m\|\le1$ at the real point. The quadratic terms cost at most $4M^2h^2$. Thus $A=1+(4M^2+8M/3)/R^2$ suffices in (2). The real circle identity $D+D^*=2D^*D$ gives
$D_m^*D_m=m^2 1+(1-m^2)D^*D$. In particular $(1+Au^2)(1-m'^2)=1-m^2$, as needed.

## Determinant powers and integration

For every complex skew pair with singular value $\sigma$,
$\max(\sigma,u)^4\le(\sigma^2+u^2)^2$. The squared singular value appears twice in the smoothed determinant because $C$ is unitary. The positive regularization $u^2 1$ allows log determinant concavity even when the shifted matrix has a kernel. Equal reflected determinants give the upper bound by the determinant of the average. Positive order then bounds the latter by

$$
 (1+Au^2)^{12V}\det(D_{m'}^*D_{m'})
 =(1+Au^2)^{12V}p_{m'}^4 .
$$

The fourth root contributes $3V$ in (1). The clipping is continuous on the compact set of generators and shifts at fixed cutoff, so the supremum is measurable. Independent imaginary amounts at each link are included by taking $\tau=u$ and scaling the individual generators by the signed ratios to $u$.

On the antiperiodic thermal grid $q_m(p)\ge q_0(p)\ge c|p|$. From the free formula, if the sum of $1-\cos p_i$ over the axes is at least one, then $q_0^2\ge1/2$. Otherwise all $|p_i|\le\pi/2$ and rationalizing the numerator in $q_0^2$ gives the lower bound using $|\sin p_i|\ge2|p_i|/\pi$. The grid has no zero and at most $C V t^4$ momenta of norm at most $t$. Hence the sum of inverse squares is at most $C V$. The six pairs per momentum give $3\log(q_{m'}^2/q_m^2)$ in the free log ratio. This costs at most $3 A u^2/q_m^2$ per momentum. Since $0\le m'-m\le\sqrt A u$, the Lipschitz pressure coefficient costs at most $C V u^2$ after multiplication by $V/\beta$.

The two real pressure errors cost $C V s$. For the upper bound on the logarithm in (3), retaining the actual denominator gives

$$
 6V\log(1+Au^2)+2\log(Z_{m'}/Z_m)
 +\log\mathbb E_{\rm g}[(Z_{\rm g} p_{m'}/Z_{m'})^2]\le C V s.
$$

Here the last term uses clipping at the same comparison mass. These bounds hold at both endpoints.

## Undivided rows and the physical contact

The wedge of $2a$ rows has norm at most $M^{2a}$ for the row bound $M$ of §3. The complementary Pfaffian has modulus at most the product after deleting the smallest $a$ pairs. Restoring each by its clipped value costs at most $u^{-a}$ in total. Overfull exterior degrees vanish. This argument for (4) is algebraic and permits complex kernels.

The continued transports are complex orthogonal. Thus the contact identity uses $Q_b C^{-1}Q_b^T=C^{-1}$, with the algebraic transpose. No Hilbert coisometry on the shifted links is needed. The four coordinates of the root path are sums of the original ternary offsets, each scaled by its level. Its length is at most $4(b-1)$. There are $b^4$ disjoint site contributions to a row with factor $b^{-2}$ apiece. The squared physically dilated row norm is therefore at most

$$
 b^{-1}b^4 b^{-4} e^{16(b-1)u}\le b^{-1} e^{16bu}.
$$

Each noise Pfaffian on $2j$ slots costs at most $c_b^j\le1$. The remaining pairs cost at most $e^{16bu}/(bu)$ each by (4). There are at most $2^r$ subsets for any coordinate coefficient. This proves (5). At $b=N/32$ the prefactor contributes at most $C_r(1+N/\beta)$ to the logarithm, negligible against $Vs$ even after squaring. Only the fermionic polynomials and transports have been continued.

## Exact replay

The submitted checker passed 15,594 tests. My independent checker passed **10,231** assertions. It includes a Cayley family with noncommuting reflected Gram matrices and kernels appearing only at imaginary shift. It tests the fourth powers, extremal skew rows, and a complex orthogonal source map for which replacing the transpose by an adjoint breaks skewness. Direct Grassmann complements check the continued contact expansion. The finite examples supplement the uniform analytic bounds above.

~~~sh
git show a821f23a1d702de4a7e9fd03715a6c04b8192f41:n1/research/overlap_adjoint_20261205/check_imaginary_link_shifts_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
import sympy as sp
cnt=Counter()
def check(key,cond):
    assert cond,key
    cnt[key]+=1
I=sp.I
R=sp.Rational
E=sp.Matrix([[0,1],[-1,0]])
C=sp.diag(-E,E)
J=sp.diag(E,E,E,E)
Cf=sp.diag(C,C)
id2,id4,id8=(sp.eye(n) for n in (2,4,8))
O=sp.zeros(2)
X=sp.Matrix([[O,id2],[-id2,O]])
w=(3+4*I)/5
V=sp.diag(w,w.conjugate(),1,1,1,1,w.conjugate(),w)
check('frame',(V.H*V).expand()==id8 and (V.T*Cf*V).expand()==Cf)
def pf(A):
    @lru_cache(None)
    def p(ids):
        if not ids:return sp.S.One
        i=ids[0]
        return sp.expand(sum((-1)**(j-1)*A[i,ids[j]]*p(ids[1:j]+ids[j+1:])
                             for j in range(1,len(ids)) if A[i,ids[j]]!=0))
    return p
def value(A):return pf(A)(tuple(range(A.rows)))
def det(A):return sp.expand(A.det(method='domain-ge'))
def square(z):return sp.expand(z*z.conjugate())
# A real skew Cayley model in the original spin convention.
# At x*y=-u^2 there is a shifted kernel with regular zero-shift matrix.
def calc(x,y,z,m):
    A=sp.kronecker_product(sp.Matrix([[x,z],[z,y]]),X)
    D=id8-(1-m)*(id8+A).inv(method='DM')
    return (V*D*V.H).expand()
def gram(A):return (A.H*A).expand()
examples=[]
for q in (5,8):
    u=R(1,q)
    for x,y in ((0,0),(0,R(2,3)),(R(2,3),R(-3,4)),(1,-u**2)):
        for m in (0,R(1,9),1):
            real=calc(x,y,0,m)
            plus,minus=[calc(x,y,z,m) for z in (I*u,-I*u)]
            for D in (real,plus,minus):
                check('complex skew',D.T*Cf==Cf*D)
            check('reflected reality',J*minus.conjugate()==plus*J)
            check('real mass',gram(real)==m**2*id8+(1-m**2)*gram(calc(x,y,0,0)))
            gp,gm=gram(plus),gram(minus)
            check('reflected spectra',gp.charpoly().all_coeffs()==gm.charpoly().all_coeffs())
            if x!=y and m<1:
                check('noncommuting', (gp*gm-gm*gp).expand()!=sp.zeros(8))
                check('frame needed',plus!=minus.conjugate())
            z=sp.Symbol('z')
            sector=gp.extract([0,2,4,6],[0,2,4,6])
            check('squared polynomial',sp.expand(gp.charpoly(z).as_expr()
                         -sector.charpoly(z).as_expr()**2)==0)
            p=value(Cf*plus)
            check('fourth power',square(p)**2==det(gp))
            if m==0:
                check('singular stratum',(p==0)==(x*y==-u**2))
                examples.append((u,plus))
            B=(gp+gm)/2+u**2*id8
            # ||(1+A(0))^{-1}||<=1, ||A'||=1, u<=1/4.
            # 1+16/9+32/15 < 5 suffices for this model.
            ref=gram(real)+5*u*u*id8
            for j in range(1,9):
                check('positive order',det((ref-B)[:j,:j])>0)
            mp2=(m*m+5*u*u)/(1+5*u*u)
            gr=mp2*id8+(1-mp2)*gram(calc(x,y,0,0))
            check('real comparison',ref==(1+5*u*u)*gr)
            pfref=sp.prod((mp2+l*l)/(1+l*l) for l in (x,y))
            check('reflected determinant',square(p)**2<=det(gp+u*u*id8)<=det(B)<=det(ref))
            check('24 slots',det(ref)**3==(1+5*u*u)**24*(pfref**3)**4)
def external(A,rows):
    k=rows.rows
    if k==0:return value(A)
    return (-1)**(k//2)*value(sp.Matrix([[A,rows.T],[-rows,sp.zeros(k)]]))
def coordinates(A,ids):
    rest=tuple(j for j in range(A.rows) if j not in ids)
    return (-1)**(sum(ids)-len(ids)*(len(ids)-1)//2)*pf(A)(rest)
# Complex skew congruences with prescribed singular values.
def givens(i,j):
    M=id8.copy()
    M[i,i]=M[j,j]=R(3,5)
    M[i,j]=R(4,5)*w
    M[j,i]=-M[i,j].conjugate()
    return M
rot=(V*givens(1,4)*givens(2,7)*givens(3,6)*givens(0,5)).expand()
check('unitary rows',(rot*rot.H).expand()==id8)
for u in (R(1,5),R(1,8)):
    for sig in ((0,0,u,1),(0,u/2,2*u,1),(u/4,u/3,u/2,u),(u,1,1,1)):
        A=(rot.T*sp.diag(*(v*w**j*E for j,v in enumerate(sig)))*rot).expand()
        clipped=sp.prod(max(s,u) for s in sig)
        for a in range(5):
            best=sp.prod(sig[a:])
            check('attainment',square(external(A,rot[:2*a,:]))==best**2)
            for ids in combinations(range(8),2*a):
                val=coordinates(A,ids)
                check('arbitrary slots',square(val)<=best**2)
                check('scaled rows',square((R(7,4)**(2*a))*val)*u**(2*a)
                                  <=R(7,4)**(4*a)*clipped**2)
# Complex orthogonality, actual transpose and explicit contact expansion.
for u,D in examples:
    a=(1+u*u)/(1-u*u)
    d=2*I*u/(1-u*u)
    Q=sp.Matrix.hstack(a*id4,d*id4)
    check('transpose',Q*Q.T==id4 and Q*Q.H!=id4)
    check('wrong adjoint',(Cf*Q.H*Q).T!=-Cf*Q.H*Q)
    A=Cf*D
    for root in (3,9):
        b=root**2
        c=R(b-1,2*b)
        mean=Q/root
        check('row growth',(mean*mean.H)[0,0]<=(1+16*b*u)/b)
        mix=-mean.T*C/c
        whole=sp.Matrix([[A+mean.T*C*mean/c,mix],[-mix.T,C/c]])
        check('continued kernel',whole.T==-whole)
        check('zero order',sp.expand(c*c*value(whole)+value(A))==0)
        check('top tilt',sp.expand(c**2*coordinates(whole,(8,9,10,11))
               -c**2*value(Cf*(D+Q.T*Q/(b*c))))==0)
        for k in range(0,5,2):
            for ids in combinations(range(4),k):
                orig=c*c*coordinates(whole,tuple(i+8 for i in ids))
                expanded=0
                for j in range(0,k+1,2):
                    for contacts in combinations(ids,j):
                        left=tuple(i for i in ids if i not in contacts)
                        sign=(-1)**sum(i<h for i in contacts for h in left)
                        expanded+=sign*c*c*coordinates(C/c,contacts)*external(A,mean[list(left),:])
                check('every even contact',sp.expand(orig-expanded)==0)
                # Smoothing bounds clipping from above.
                price=max(1,(mean*mean.H)[0,0]/u)
                check('terminal size',square(orig)**2<=(16*price**2)**4*det(gram(D)+u*u*id8))
# Check the uniform disc and thermal-grid counts with rational bounds.
rad=F(1,4096)
M=F(1025,2)
A=1+(4*M*M+8*M/3)/(rad*rad)
check('disc',2*rad/(1-2*rad)==F(1,2047))
check('Wilson perturbation',F(8,2047)<F(1,128))
check('series',F(511,512)+(F(26,128)+F(1,128**2))/256<F(1023,1024))
for j in range(2,101):
    u=rad/j
    h=u/rad
    check('quadratic estimate',u*u+M*M*h*h/(1-h)**2+2*M*h*h/(1-h*h)<=A*u*u)
    for m in (F(0),F(1,720),F(1,2),F(1)):
        m2=(m*m+A*u*u)/(1+A*u*u)
        check('mass shift',m*m<=m2<=1 and m2-m*m<=A*u*u)
for N in (2,4,6,8,12,16,32):
    hist=Counter({0:1})
    for axis in range(4):
        p=[(2*i+int(axis==3)+N)%(2*N)-N for i in range(N)]
        new=Counter()
        for k,n in hist.items():
            for t in p:new[k+t*t]+=n
        hist=new
    check('thermal count',sum(hist.values())==N**4 and min(hist)==1)
    for r in range(1,2*N+1):
        check('shell count',sum(n for k,n in hist.items() if k<=r*r)<=(r+1)**4)
    check('inverse square',sum(F(N*N*n,k) for k,n in hist.items())<=8*N**4)
for j in (1,2):
    b=3**j
    for v in product(range(b),repeat=4):
        length=sum(((x//3**l)%3)*3**l for x in v for l in range(j))
        check('hierarchical path',length==sum(v)<=4*(b-1))
    check('coefficient norm',b**4*F(1,b*b)**2==1)
check('pressure scale',F(221,220)<2 and F(221,220)>1)
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
