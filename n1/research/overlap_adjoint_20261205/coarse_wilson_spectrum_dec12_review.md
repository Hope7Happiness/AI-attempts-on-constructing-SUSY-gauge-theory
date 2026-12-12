# Independent technical review of the coarse Wilson spectrum

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C15 and C17. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6) and §5 at the corrected revision. The limit uses $b/\beta\to\infty$ and $n=N/b\to\infty$ at a fixed grid origin, uniformly for $0\le m\le1$. It applies to the mass-one Wilson test on the straight products. It gives no large-$n$ density conclusion at fixed $n=32$, no assertion of an exact zero eigenvalue in a finite sample, and no gap conclusion for an exact blocked Schur complement.

## Immutable revisions and correction

[Original submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/63c0180f3a82baf578c8e2c3df1df6313698016b) `63c0180f3a82baf578c8e2c3df1df6313698016b` has sole parent `b4f3d045de080374504783edb0a2281c581cfd49`. Input main `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. I reported that the original checker blob `8b02bd32e8ce494b576da4f238cb5fdd72ea7764` used a spin frame with $\gamma_1\gamma_2\gamma_3\gamma_4=-\mathrm{chir}$. Its Clifford tests passed, but the frame disagreed with the donor grading. [Correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ca834a1ff6a974ac9d183f27766b87e4d17e4367) `ca834a1ff6a974ac9d183f27766b87e4d17e4367` changed only that checker. The four corrected matrices are the donor matrices, with the product equal to chirality and the required conjugation by $\mathrm{spinJ}$. The analytic proof blob is unchanged. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `coarse_wilson_spectrum_dec12.md` | `37ead78645fd2de2044913dee25b9c157d40f036` |
| `check_coarse_wilson_spectrum_dec12.py` | `475096e2a15a9dd7abffe356669a2592b4b14abf` |
| `wilson_kernel_log_count_dec12.md` | `c829eabdc5449e7e3113136fbdd2d0f942d96020` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` |
| `claude_donor_transfer/all_level_complex_link_tube_exact.md` | `39b8b77a3fb4b2320bfddb5720c1f2ca22af16e1` |

The directly checked donor `986dd35e0c0c930b90b0cd5886fb066ff7126be0` supplies [Gap.lean, lines 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48), blob `db71bd3e8cf38dc64154e75552717e434acbc64d`, and [Cliff.lean, lines 11–74](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L11-L74), blob `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d`. No Lean build was used.

## Local tests and the cumulative law

For degree $d$ and $n>2d+2$, every closed path contributing to the diagonal has zero net winding. Its seam sign is one. A local diagonal trace depends on at most $C_d$ distinct positive edges. For any two sites the union still has at most $2C_d$ edges, at any separation. Under the original fixed-origin vacuum, the direction-by-direction replacement bound on that union is at most $C'_d e_b$ because each directional $\sqrt{\min(a^2,n^4)}$ is at most the number $a$ of its tested edges. This use of the Haar theorem needs no convergence in variation of the entire growing graph.

Center each $F_x$ at $\int P\,d\rho$. For disjoint inputs, independence under product Haar makes the comparison expectation of the centered product zero. Transferring this expectation costs at most $8\max_{[-7,7]}|P|^2 C'_d e_b$ in the Borel-event variation convention. For overlapping inputs use $4\max|P|^2$ directly. There are at most $C_d n^4$ overlapping ordered pairs. Division by $n^8$ gives (2), including the squared bias.

Continuous functions follow by uniform polynomial approximation on the common compact support. A continuous cutoff equal to one on the closed interval of radius $t$ and zero outside radius $2t$ gives (3) by the deterministic count. In particular $\rho$ has no atoms, including at $\pm7$. The bounded continuous upper and lower approximations to each cumulative threshold now give squared-mean convergence there. For a mesh of $\rho$-masses at most $\epsilon$, monotonicity bounds the supremum by $\epsilon$ plus the largest mesh error. Its squared mean is at most $2\epsilon^2$ plus twice the sum of the finitely many squared-mean errors. Sending $\epsilon$ down proves the first part of (1).

## Energies and orientations

Under conjugation by the first fundamental link, the second color goes to $\cos\theta$ times itself plus $\sin\theta$ times the third. The second link sends the first color to $\cos\theta$ times itself minus $\sin\theta$ times the third. The donor forward difference has positive Clifford coefficient. On the proposed two occupied colors its antisymmetric part is supported only in the third color with value

$$
 \frac{\sin\theta}{\sqrt2}
    (\gamma_1^2\gamma_2-\gamma_2)u=0 .
$$

The sum of the symmetric Laplacians is $1-\cos\theta$ on each occupied color. The mass term subtracts one. Both components have positive chirality because $\mathrm{chir}$ commutes with $\gamma_1\gamma_2$, which is unitary. Thus the unit pointwise eigenvector has energy $-\cos\theta$ throughout $[-1,1]$.

For equal free momentum $p$ in all axes the scalar part before chirality is $3-4\cos p$. Squaring gives

$$
 (3-4\cos p)^2+4\sin^2p=1+12(1-\cos p)^2.
$$

The traceless Hermitian symbol has two spin states at each sign of this positive square root. The required $1-\cos p$ lies in $[0,2]$ when $1\le|E|\le7$. These infinite-lattice waves serve only to build finitely supported trials.

## Localized residuals and multiplicity

For $\alpha=\pi/(l+1)$ the normalized sine sequence with zero exterior satisfies $h(k+1)+h(k-1)=2\cos\alpha\,h(k)$ inside. The squared first difference including the two ends is $2(1-\cos\alpha)$. Tensoring with the three other unit factors leaves that norm unchanged. Each of eight projected hops costs at most $2\sin(\alpha/2)$ in the commutator. Changing its adjoint link costs at most $2/l$ per hop. Hence

$$
 \|(H(W)-E)\psi\|\le8\pi/(l+1)+16/l<48/l.
$$

The one-step outputs stay in the side-$l+2$ box. At a periodic seam both sites of the cut edge lie outside the inner support. Distinct boxes have disjoint output supports, so the estimate holds on their full trial span.

For an independent check at constant input, the two opposite projected terms on one axis are orthogonal. The scalar inner product between differences in distinct axes is $(1-\cos\alpha)^2$. For a constant spin-color amplitude $v$ of unit norm satisfying the plane-wave equation, the four combined hop amplitudes have norm one each and sum to $(3-E\,\mathrm{chir})v$. Thus the squared residual equals

$$
 8(1-\cos\alpha)+(1-\cos\alpha)^2
      \big(\|(3-E\,\mathrm{chir})v\|^2-4\big).
$$

The finite test uses this equality at $l=2$ in addition to checking the perturbed bound. If the spectral count in the closed interval were smaller than the trial dimension, a nonzero combination orthogonal to that interval would have residual strictly above the allowed bound after normalization. This gives the required multiplicity inequality.

## Box probabilities and fixed guards

The Haar mass of one fundamental ball is $(2/\pi)\int_0^\varphi\sin^2\theta\,d\theta$ with $\varphi=2\arcsin(1/(2l))$. Since $1/l\le\varphi\le\pi/2$, it is at least $8/(3\pi^3 l^3)$. Each box uses $4(l+2)^4$ distinct forward links. Adjacent boxes still use disjoint initial sites. One- and two-box probabilities differ from Haar by at most $C(l+2)^4 e_b$, uniformly in $E$ and $m$.

For the fraction of successful boxes, the Haar second moment around $p_l$ is $p_l(1-p_l)/M$. Expanding that centered square and transferring each term adds at most $C(l+2)^4e_b$. Fewer than $M p_l/2$ successes therefore costs the right side of (6). The spectral normalization at this threshold is exactly $M p_l/(24n^4)$. For fixed $l$, cumulative convergence and absence of endpoint atoms transfer the bound to $\rho$, with $M/n^4\to(l+2)^{-4}$. Taking $l=\lceil48/t\rceil$ gives $l+2\le51/t$ and the claimed lower bound $\exp[-C t^{-4}\log(2/t)]$ on every centered interval in the spectral range. This proves full support. For growing $l$, $-\log p_l\le C l^4\log l$ and $M\ge n^4/[16(l+2)^4]$ show that the stated little-$o$ condition makes both errors in (6) vanish.

At $E=0$ choose $48/l<\Delta/2$ with $l$ fixed. The successful span has dimension at least $M p_l/2$ with probability tending to one. A smaller rank perturbation has a nontrivial kernel there. Another perturbation of norm below $\Delta/2$ still leaves a unit vector of image norm below $\Delta$. Each changed link affects two twelve-dimensional output sites, giving rank cost at most 24. This proves the fixed-gap obstruction for $o(n^4)$ changes. The reverse comparison at shrinking $t$ alters only the deterministic spectral subspace in $[-t,t]$. It has the stated rank bound and carries no locality assertion. The conditional coarse tube requires a real field guard and lies outside this obstruction's unrestricted application.

## Exact replay

The corrected submitted checker passed 19,223 tests. My independent checker passed **7,548** assertions. It uses the literal donor matrices, checks the gap construction symbolically, and tests both free spectral projections. Integer four-dimensional arrays check perturbed residuals with physical time seams at energies $0,-3/5,4/5,\pm1,\pm7$. Further tests include the exact sine recurrence, closed paths, rank defects and finite correlated box laws. These tests supplement the analytic limit argument.

~~~sh
git show ca834a1ff6a974ac9d183f27766b87e4d17e4367:n1/research/overlap_adjoint_20261205/check_coarse_wilson_spectrum_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import comb
import sympy as sp
import numpy as np
cnt=Counter()
def check(tag,ok):
    assert ok,tag
    cnt[tag]+=1
I=sp.I
x,y,z=sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-I],[I,0]]),sp.diag(1,-1)
pauli=x,y,z
kron=sp.kronecker_product
# Literal donor gammaOp and grading.
gamma=[sp.Matrix(a) for a in (
 [[0,0,0,-I],[0,0,-I,0],[0,I,0,0],[I,0,0,0]],
 [[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]],
 [[0,0,-I,0],[0,0,0,I],[I,0,0,0],[0,-I,0,0]],
 [[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])]
chir=sp.diag(1,1,-1,-1)
check('grading',gamma[0]*gamma[1]*gamma[2]*gamma[3]==chir)
for i in range(4):
    check('donor frame',gamma[i]==(kron(y,pauli[i]) if i<3 else kron(x,sp.eye(2))))
a,b,c,s,E=sp.symbols('a b c s E',real=True)
for i in (0,1):
    U=a*sp.eye(2)-I*b*pauli[i]
    R=sp.Matrix(3,3,lambda j,k:(pauli[j]*U*pauli[k]*U.H).trace()/2)
    co,si=a*a-b*b,2*a*b
    exact=(sp.Matrix([[1,0,0],[0,co,-si],[0,si,co]]),
           sp.Matrix([[co,0,si],[0,1,0],[-si,0,co]]))[i]
    for diff in R-exact:
        check('adjoint orientation',sp.rem(diff.expand(),a*a+b*b-1,a)==0)
R1=sp.Matrix([[1,0,0],[0,c,-s],[0,s,c]])
R2=sp.Matrix([[c,0,s],[0,1,0],[-s,0,c]])
B=-sp.eye(12)
for axis,T in enumerate((R1,R2,sp.eye(3),sp.eye(3))):
    B+=kron(sp.eye(3)-(T+T.T)/2,sp.eye(4))+kron((T-T.T)/2,gamma[axis])
H=kron(sp.eye(3),chir)*B
top=sp.eye(4)[:,:2]
v=sp.Matrix.vstack(top,gamma[0]*gamma[1]*top,sp.zeros(4,2))
check('entire gap',(H*v+c*v).expand()==sp.zeros(12,2))
check('norm',v.H*v==2*sp.eye(2))
check('quarter turns',H.subs({s:1,c:0}).rank()==8)
K=chir*((3-4*c)*sp.eye(4)+I*s*sum(gamma,sp.zeros(4)))
check('free signs',K.H==K and K.trace()==0)
for t in (1,-1):
    Proj=(sp.eye(4)+t*K/E)/2
    check('rank two',sp.expand(Proj.trace())==2)
    for exp in list(K*Proj-t*E*Proj)+list(Proj**2-Proj):
        num=sp.cancel(exp).as_numer_denom()[0]
        out=sp.rem(num,s*s+c*c-1,s)
        check('free spectral projection',sp.rem(out,E**2-1-12*(1-c)**2,E)==0)
for axis,T in enumerate((R1,R2)):
    change=T.subs({s:1,c:0})-sp.eye(3)
    hop=kron(change,chir*(sp.eye(4)-gamma[axis])/2)
    defect=sp.Matrix([[sp.zeros(12),hop],[hop.H,sp.zeros(12)]])
    check('rank per link',defect.rank()==8)
# Realify Gaussian integers. Direct full 4D residuals at length 2
# have dyadic squared norm ratios with no trigonometric rounding.
def realify(g):
    return np.block([[np.array([[int(sp.re(t)),-int(sp.im(t))],
                       [int(sp.im(t)),int(sp.re(t))]],dtype=np.int64)
                      for t in row] for row in g.tolist()])
G=[realify(g) for g in gamma]
chi=realify(chir)
Id=np.eye(8,dtype=np.int64)
Id3=np.eye(3,dtype=np.int64)
def R(i,a,b,d):
    out=d*Id3
    j,k=(i+1)%3,(i+2)%3
    out[j,j]=out[k,k]=a
    out[j,k]=-b
    out[k,j]=b
    return out
def sq(f):return int((f*f).sum())
rng=np.random.default_rng(305817)
scale=5*169
# Fundamental perturbation (12 - 5 i sigma_i)/13 has squared chord
# 2/13 < 1/4. Integer color matrices use denominator 169.
pert=np.array([R(i,119,sign*120,169) for i in range(3) for sign in (-1,1)])
check('chord',F(2,13)<F(1,4))
for mat in pert:check('adjoint norm',np.array_equal(mat.T@mat,169**2*Id3))
def act(U,f):
    raw=6*scale*f
    for i in range(4):
        raw-=(Id-G[i])@(np.roll(f,-1,axis=i)@U[i].swapaxes(-1,-2))
        raw-=(Id+G[i])@np.roll(f@U[i],1,axis=i)
    return chi@raw
for n in (8,9):
    roots=list(product((0,4),repeat=4))
    for en in (-35,-5,-3,0,4,5,35):
        # en=5E. All color input matrices have denominator 5.
        base=np.array([5*Id3]*4)
        spin=np.zeros((8,3),dtype=np.int64)
        if abs(en)<5:
            si={-3:4,0:5,4:3}[en]
            base[0]=R(0,-en,si,5)
            base[1]=R(1,-en,si,5)
            spin[0,0]=spin[1,1]=1
            grade=1
        else:
            grade=1 if en in (35,-5) else -1
            spin[0 if grade==1 else 4,0]=1
        f=np.zeros((n,)*4+(8,3),dtype=np.int64)
        for p in roots:
            for vertex in product((1,2),repeat=4):
                pos=tuple(i+j for i,j in zip(p,vertex))
                f[pos]=spin*((-1)**sum(pos) if abs(en)==35 else 1)
        pure=np.broadcast_to((169*base).reshape(4,1,1,1,1,3,3),
                              (4,)+(n,)*4+(3,3)).copy()
        actual=pert[rng.integers(0,len(pert),size=(4,)+(n,)*4)]@base.reshape(4,1,1,1,1,3,3)
        target=2*(scale//5)*en*f
        ref=act(pure,f)-target
        perturbed=act(actual,f)-target
        pure[3,:,:,:,n-1]*=-1
        actual[3,:,:,:,n-1]*=-1
        check('seam',np.array_equal(act(actual,f)-target,perturbed))
        check('free seam',np.array_equal(act(pure,f)-target,ref))
        allsq=0
        for p in roots:
            box=tuple(slice(j,j+4) for j in p)
            length=sq(f[box])
            check('sine normalization',length==16*sq(spin))
            expected=F(4)+F((15-en*grade)**2-100,100)
            check('exact cutoff',F(sq(ref[box]),(2*scale)**2*length)==expected)
            check('transport perturbation',sq(ref[box]-perturbed[box])<=(16*scale)**2*length)
            check('inside residual',sq(perturbed[box])<=(48*scale)**2*length)
            allsq+=sq(perturbed[box])
        check('exterior disjoint',allsq==sq(perturbed))
        # Isolate a box adjoining the end of a packed axis.
        trial=f.copy()
        trial[:4]=0
        trial[:,:4]=0
        trial[:,:,:4]=0
        trial[:,:,:,:4]=0
        only=act(actual,trial)-(2*(scale//5)*en)*trial
        last=(slice(4,8),)*4
        check('isolated residual',sq(only)==sq(only[last]) and
                                 np.array_equal(only[last],perturbed[last]))
# Sine envelope from the exact one-variable recurrence.
one=sp.Poly(1,c)
zero=sp.Poly(0,c)
var=sp.Poly(c,c)
left,right=zero,one
summed=zero
energy=one
for length in range(1,97):
    nxt=2*var*right-left
    summed+=right**2
    energy+=(nxt-right)**2
    check('boundary difference',energy-2*(one-var)*summed==nxt*(nxt-right))
    check('sine sequence',((one-var**2)*2*summed-(length+1)).rem(nxt)==zero)
    left,right=right,nxt
# Coarse closed walks including diagonal steps and seam crossings.
for d in range(1,6):
    n=2*d+3
    for word in product(range(-4,5),repeat=d):
        delta=[word.count(i)-word.count(-i) for i in range(1,5)]
        if any(h%n for h in delta):continue
        check('no winding',delta==[0]*4)
        for start in (0,n-1):
            p=start
            sign=1
            for h in word:
                if abs(h)==4:
                    p+=1 if h>0 else -1
                    if p<0 or p>=n:sign*=-1
                    p%=n
            check('closed seam',sign==1 and p==start)
# Box probabilities in a correlated mixture, checked by summing
# success counts against the actual finite law.
for M in (2,5,16,64,128):
    for p in (F(1,4),F(1,2),F(9,10)):
        for eps in (F(0),F(1,500),F(1,32)):
            weights=[(1-eps)*comb(M,j)*p**j*(1-p)**(M-j)+eps*int(j==0)
                     for j in range(M+1)]
            check('mass',sum(weights)==1)
            first=sum(w*F(j,M) for j,w in enumerate(weights))
            pair=sum(w*F(j*(j-1),M*(M-1)) for j,w in enumerate(weights))
            second=sum(w*(F(j,M)-p)**2 for j,w in enumerate(weights))
            check('pair',abs(first-p)<=eps and abs(pair-p*p)<=eps)
            check('variance',second<=p*(1-p)/M+3*eps)
            small=sum(w for j,w in enumerate(weights) if 2*j<M*p)
            check('count lower tail',small<=4*second/(p*p))
for n in range(8,65):
    for l in range(2,n//2-1):
        M=(n//(l+2))**4
        check('box constants',F(32,l+1)+F(16,l)<F(48,l))
        check('two-box size',8*(l+2)**4<=4*n**4 and M*(l+2)**4<=n**4)
        check('normalization',F(M,24*n**4)>=F(1,384*(l+2)**4))
for den in range(1,81):
    t=F(1,den)
    l=48*den
    check('lower interval',F(48,l)<=t and l+2<=F(51,1)/t)
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
