# Independent technical review of the compact Wilson sign

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 and B08 interface. 12 December 2026. Human operator Li Botao. OpenAI Codex GPT-6 /root derived the proof. OpenAI Codex GPT-6 /root/overlap_review supplied this distinct internal AI review.

**Verdict.** I accept (1)–(3) for even $N\ge8$, $0<b<1$, $m=-b$, and every fundamental plaquette chord at most $R\le b/2048$. Equation (2) uses $Nb\ge1$. The original real spin endpoints have positive normalized Wilson Pfaffian. The intervening phases need only an invertible Hermitian matrix. The argument uses the prior index theorem and leaves the unrestricted Wilson sign problem open. No grade change or external verification.

## Revisions

Original [submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/02602bbbc9d0ee3469d3271a432e3574a8c9e839) `02602bbbc9d0ee3469d3271a432e3574a8c9e839`, parent `f9f317a2984e5fe7554d65dba6d6e336d8d3ba37`, base `8861e770d53d9e487c427b0f4b0f36a67a853e77`. I flagged the source range stopping at line 46 before the definition of $H$. The [correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6043944792b142661afd9504ab3ebe822530ff3c) `6043944792b142661afd9504ab3ebe822530ff3c` changes only this link and its text to end at line 48. Original proof blob `835fd660a8cabff8f725f714b2ae9937b2d4b848`. I compared both revisions, the cited index revision `154e3f550b563977d207c7684456a7356dab35a7` and the inherited sources. Files below are relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `check_wilson_restricted_sign_dec12.py` | `93f42f397d51013e041abff185ec872e9aae240e` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` |
| `adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` |
| `../overlap_adjoint_20261205/smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` |

## Source and gap

I retrieved the pinned November [Basic.lean:55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Basic.lean#L55), blob `ceb8f4d8a4d5aca32d6b0d02a447b7660f15323c`, and [Gap.lean:21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216), blob `db71bd3e8cf38dc64154e75552717e434acbc64d`. `Switch` is the operator norm commutator bound. The generic `WilsonFrame` requires unitarity of the shifts, the self-adjoint Clifford relations, self-adjoint grading with square one, and spin commutation. None fixes the holonomy. The sign and complex phase on a seam depend only on the coordinate along its own axis. Consequently in both orders of a two-step path the two scalar factors coincide even when both edges wrap. The path permutations agree and the remaining block difference is the adjoint face defect times an orthogonal matrix. The Hilbert–Schmidt estimate on traceless color matrices gives $\|[T_\mu,T_\nu]\|\le 2R=e$. Inverse shifts preserve this estimate by conjugating the commutator with unitaries.

The source increment has self-product equal to the sum of itself and its adjoint. This cancels the single-direction terms in $H^2$, leaving one plus six mixed terms. For each pair subtract the positive operator $(1-T_\mu)^*\mathrm{lap}_\nu(1-T_\mu)$. The anticommutator error is bounded by $2e$ from `lap_pair_err`. Each of the two Laplacian–difference commutators and the difference–difference commutator costs at most $e$. This verifies `cross_bound` and `gap` at the claimed constants. The onsite term in `H0` is $4-1=3$, with the original Wilson projectors in both hops. For the whole mass segment with $b\le s\le1$,

$$
 \sigma_{\min}(D_W(-s))\ge\sqrt{1-60R}-(1-s)
 \ge s-60R\ge(1-60/2048)b>b/2 .
$$

The same bound holds throughout the phase interpolation. This is a mathematical use of the source proof. I did not run Lean.

## Index and orientation

The chosen $SU(2)$ lifts themselves give positive-trace plaquettes. The binary cochain in the adjoint index theorem is zero on every face. Indeed $R<1/960$ and §2 of the normalization source bounds the convolution below by $e^{-8/3}/(24\cdot960^3)$ for each such face separately. This does not require each link to be close to identity. The old theorem concerns every thermal field on that support. Its mass-one shift polynomial and its grading match up to a unitary spin basis change and a possible reversal of grading. In its proof the lift obstruction vanishes here, so the integral lift of the second Stiefel–Whitney class can be taken zero, giving $p_1=-4c_2$ on the refined bundle. I use the existing theorem, including its stated external index inputs, without a new continuum identification. No auxiliary gauge weight is introduced.

The thermal index is therefore a multiple of four. In dimension $12V$ the identity $-\operatorname{Tr}\operatorname{sign}(H)/2=n_-(H)-6V$ counts each complex eigenvalue. The uninterrupted gap preserves this integer under each spatial twist and the mass displacement. At the two real endpoints the transpose of chirality transfers across $C$ with four minus signs and six interchanges. Thus $J=C\,\mathrm{chir}$ is skew, $J A$ is skew, and $A^T J=J A$ for $A=\mathrm{chir}\,D_W(-b)$. In the eigenspace decomposition the bilinear form vanishes across unequal eigenvalues, and each diagonal skew block must be invertible. The ratio to $\operatorname{Pf}(J)$ on each block is its eigenvalue raised to half the block dimension. At $A=\mathrm{chir}$ this contributes $(-1)^{3V}$ for $C$. Including the negative exponent gives the normalized sign

$$
 (-1)^{6V}(-1)^{n_-(A)/2}(-1)^{3V}
       =(-1)^{\nu/2}=1.
$$

Even multiplicity alone would allow $\nu=2\bmod 4$ and a negative sign. The zero-background hypothesis is essential to this inference.

## Spin winding

The log Pfaffian is $\operatorname{Tr}\log(A^2)/4$ at these positive endpoints. With the note's $L=8$ and $d=b/2$, the geometric radius is $\rho=(16-b)/(16+b)$. Degree $K=(N-2)/2$ uses closed paths of length at most $N-2$. Their lifted displacements vanish, so even paths crossing multiple seams have total phase one. Taking both remainder norms and counting all slots gives

$$
 \left|\log(P_{-b}^{(1)}/P_{-b}^{(4)})\right|
 \le \frac{12V \rho^{N/2}}{(N/2)(1-\rho)}
 \le \frac{204V}{Nb}e^{-Nb/16}.
$$

Here $1-\rho=2b/(16+b)\ge2b/17$ and $-\log\rho=2\operatorname{arctanh}(b/16)\ge b/8$. Positive integration preserves both bounds on the ratio.

## Exact replay

The submitted checker passed 25,218 tests at both revisions. My independent checker passed **31,740** assertions. It tests rational noncommuting adjoint rotations on a reduced twelve-coordinate stencil, scalar seam crossings in both orders, gap inequalities by exact Schur elimination, the normalized Pfaffian by skew elimination, and the winding threshold of an inhomogeneous block stencil. These finite checks do not establish index divisibility.

~~~sh
git show 6043944792b142661afd9504ab3ebe822530ff3c:n1/research/november_majorana_transfer_20261201/check_wilson_restricted_sign_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
import sympy as s
Q=Counter()
def ck(k,b):
    assert b,k
    Q[k]+=1
def pf(A):
    A=s.Matrix(A)
    z=1
    while A.rows:
        j=next((j for j in range(1,A.rows) if A[0,j]),None)
        if j is None:return 0
        if j!=1:
            A.row_swap(1,j)
            A.col_swap(1,j)
            z=-z
        t=A[0,1]
        z*=t
        v,w=A[0,2:],A[1,2:]
        A=(A[2:,2:]-(v.T*w-w.T*v)/t).applyfunc(s.expand)
    return s.expand(z)
def pos(A):
    D=A.applyfunc(s.expand).to_DM(domain=s.QQ_I)
    L=D.to_Matrix()
    for i in range(L.rows):
        t=L[0,0]
        if not(t.is_real and t>0):return False
        L=(L[1:,1:]-L[1:,:1]*L[:1,1:]/t).applyfunc(s.expand)
    return True
I=s.I
X,Y,Z=s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)
e=s.eye(2)
k=s.kronecker_product
g=[k(X,e),k(Y,e),k(Z,X),k(Z,Y)]
C=k(g[0]*g[2],s.eye(3))
G=k(g[0]*g[1]*g[2]*g[3],s.eye(3))
J=C*G
ck('charge',J.T==-J and J.H*J==s.eye(12) and pf(C)==-pf(J))
r=s.Rational(1,65536)
c,d=(1-r*r)/(1+r*r),2*r/(1+r*r)
def transport(j):
    S=s.Matrix(3,3,lambda u,v:s.LeviCivita(j,v,u))
    return s.eye(3)+2*c*d*S+2*d*d*S*S
U=[transport(j%3) for j in range(4)]
R=s.Rational(1,4096)
ck('cap',16*(2-2*c)<=R*R)
ck('nonabelian',U[0]*U[1]!=U[1]*U[0])
for twist in (1,-1,I,-I):
    T=[q*A for q,A in zip((-1,twist,twist,twist),U)]
    for i,j in combinations(range(4),2):
        for A,B in product([T[i],T[i].H],[T[j],T[j].H]):
            M=A*B-B*A
            ck('switch',pos(4*R*R*s.eye(3)-M.H*M))
    D=3*s.eye(12)
    for A,S in zip(T,g):
        D-=k((s.eye(4)-S)/2,A)+k((s.eye(4)+S)/2,A.H)
    for b in (1,s.Rational(1,2)):
        H=(G*(D+(1-b)*s.eye(12))).applyfunc(s.expand)
        ck('Hermitian',H.H==H)
        ck('gap',pos(H*H-(1-60*R if b==1 else (b-60*R)**2)*s.eye(12)))
        if twist in (1,-1):
            ck('symplectic',H.T*J==J*H)
            P=pf(-J*H)/pf(C)
            ck('Pfaffian',P.is_positive and P**2==H.det(method='domain-ge'))
# Exact one-axis compressed matrix on nonconstant color hoppings.
for N in range(8,18,2):
    A=s.zeros(2*N)
    for j in range(N):
        a,b=2*j,2*((j+1)%N)
        B=s.Matrix([[2+j,1-j],[1,3]])
        A[a:a+2,b:b+2]=B
        A[b:b+2,a:a+2]=B.T
        A[a:a+2,a:a+2]=s.diag(j,1-j)
    W=A.copy()
    W[-2:,:2]=-A[-2:,:2]
    W[:2,-2:]=-A[:2,-2:]
    F0,G0=s.eye(2*N),s.eye(2*N)
    for m in range(N+1):
        ck('winding', (F0.trace()==G0.trace()) == (m<N))
        F0,G0=F0*A,G0*W
for N in range(8,258,2):
    K=(N-1)//2
    for j in range(1,65):
        b=F(j,65)
        rho=(16-b)/(16+b)
        ck('log',2*K<N and K+1==N//2 and 1-rho>=2*b/17)
        ck('cost',12/((K+1)*(1-rho))<=F(204,N)/b)
# Adjacent wrap crossings in all oriented plaquette directions.
for N in (8,10):
    for twist in (1,-1,I,-I):
        def step(x,j,d):
            z=(-1,twist,twist,twist)[j]
            u=x[j]+d
            return x[:j]+(u%N,)+x[j+1:],z if u==N else (s.conjugate(z) if u<0 else 1)
        for j,k in combinations(range(4),2):
            for x in product((0,N//2,N-1),repeat=4):
                for d,t in product((-1,1),repeat=2):
                    y,p=step(x,j,d)
                    z,q=step(y,k,t)
                    Y,P=step(x,k,t)
                    Z,Q0=step(Y,j,d)
                    ck('seam',z==Z and p*q==P*Q0)
print(dict(Q),sum(Q.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
