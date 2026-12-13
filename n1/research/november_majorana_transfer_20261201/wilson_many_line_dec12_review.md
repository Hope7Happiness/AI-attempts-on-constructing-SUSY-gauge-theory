# Independent technical review of centered Wilson lines

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(5), including every numerator spin, the original thermal denominator and the alternate denominators with an antiperiodic direction. The insertion estimate requires rows fixed over the selected fiber. The exponential bound supplies decay when the line term dominates the pressure cost. It does not decide the mixed Ward sign.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1c3c04887a561cae7a6aac684468a886ec187fbb) `1c3c04887a561cae7a6aac684468a886ec187fbb` has sole parent and input main `75505b985dff51c164909d695e35051282bc64b1`. Only the first two files were added. The compact pressure and circle proofs match `d4a73248472b179667b0f9c5f16124b36fd3ec59` and `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` respectively. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `check_wilson_many_line_dec12.py` | `bee0b4ae8e4bba1b7e19838e96cb8b62cf6eb074` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../overlap_adjoint_20261205/imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `../overlap_adjoint_20261205/many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `../overlap_adjoint_20261205/terminal_link_haar_limit.md` | `1543dc4740dfcb1bfb1b109c717ed8c50f9e4e31` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |

The November [Wilson donor, lines 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) has blob `db71bd3e8cf38dc64154e75552717e434acbc64d` at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`.

## Reflected Gram determinants

Combining the donor's Laplacian and difference, with the onsite mass restored, gives the forward and backward coefficients $-(1-\gamma_\mu)/2$ and $-(1+\gamma_\mu)/2$ and total diagonal $4+m$. In the temporal spin frame the real matrix $J_0=C\gamma_5$ intertwines $\gamma_\mu$ with $\overline{\gamma_\mu}$. The complex adjoint transport is orthogonal for the transpose pairing. Reversing it by the transpose therefore preserves charge skewness, while conjugation interchanges the two imaginary displacements. Thus $\overline{D_-}J_0=J_0D_+$, giving identical singular lists.

Each direction is a permutation with color blocks on the two orthogonal spin sectors. The color generator has norm at most two. For $u\le1/4$ this yields

$$
 \|D\|\le8+|m|,\quad
 \|D_\pm-D\|\le8e^{2u}u,\quad
 \|D_++D_--2D\|\le16e^{2u}u^2 .
$$

In the Gram average the cross term costs at most $16e^{2u}(8+|m|)u^2$ and the quadratic remainder at most $64e^{4u}u^2$. Hence $A=257+32(8+\sup_{m\in J}|m|)$ suffices. For a skew pair of singular value $\sigma$ the clipped fourth power is at most $(\sigma^2+u^2)^2$. Concavity of log determinant on the regularized matrices gives (3), also if a complex singular value vanishes. The common majorant is independent of the simultaneous directions.

## Spin changes

For a change of seam, the entire image is supported on two boundary layers of dimension $12N^3$ each. The difference has rank at most $96N^3$ over four seams. Intersecting either singular min–max space with the kernel of the difference loses at most this rank. Summing the resulting interlacing for the increasing function $\log(\sigma^2+t^2)/4$ gives the two-sided cost

$$
 24N^3\log\!\left(1+\frac{(8+|m|)^2}{A u^2}\right)
 =o(Vs)
$$

because $\beta^{221/220}(1+\log\beta)/N\to0$. This handles the thermal comparison for all sixteen signs.

To exchange axes $0,i$, the spin matrix $\mathrm i(\gamma_0-\gamma_i)\gamma_5/\sqrt2$, where $\mathrm i$ denotes the imaginary unit, is unitary, preserves $C$ under congruence, has determinant one and exchanges precisely the indicated Clifford matrices. A permutation of sites acts on blocks of even dimension twelve. Hence the full orientation is unchanged. With an antiperiodic direction chosen as time, the three remaining signs require at most three seam interpolations. Each costs $2\cdot12N^3/(1+m)$ in log partition by the complete two-row thermal bound. Positivity holds throughout these interpolations. No such argument was applied to the all-periodic denominator.

## Thermal tails

The common count includes every slot. After treating $\sigma\le u$, the sum over radii $r=u,2u,\ldots<1$ in (4), apart from fixed constants and $V$, is bounded by

$$
 \sum_{\substack{r<1\\\mathrm{dyadic\ radii}}}
 \frac{u^2}{r^2}\left((2r)^4+\beta^{-4/3}\right)
 \le \frac{64}3 u^2+\frac43\beta^{-4/3}.
$$

The remaining slots cost at most $12V A u^2/4$. Both powers are smaller than $s$. Applying compact pressure (2) with $p=2$ proves the desired contribution on $\mathcal A$.

For (5), the shifted thermal frequency grid has minimum norm $\pi/N$ and at most $C V r^4$ samples in the ball of radius $r$. The Fourier differences in the transported resolvent proof telescope on either parity. All path commutations use centered displacements of distance at most $N/3$, with the Wilson residual actually supported within $N/5+1$. The norm bounds on the tail use only the distance shells, each of size at most $Cr^3$. In particular the proof of the fieldwise estimate applies with no subdivision restriction. The free regularization costs at most $t^2/4$ times the full thermal inverse second moment, bounded by $C_J V t^2$.

For any set of $k$ faces the Wilson kernel has the one-face convolution comparison with constant collar. Min–max and Schatten Hölder at each integer period apply before scalar Hölder over the four axes. Each face enters twice, giving coefficient $\beta/4$ and log cost $(3k/4)\log 2$. For $k=6V$, applying Jensen at exponent $16C(1+\log\beta)^2/\beta\le1$ absorbs the energy term of four times (5). Compact pressure (1) bounds the remaining free-to-signed log ratio by $C_J V/\beta$. After Cauchy–Schwarz the exponent of the discarded second moment is at most

$$
 -V\beta^{-2/3}/2+C_J V(1+\log\beta)^2/\beta+o(Vs).
$$

This is at most $-V\beta^{-2/3}/4$ eventually. Thus (2) uses the original $Z_1$ with all complete degrees retained.

## Conditional circle integral

No plaquette sees two chosen links. Conditional on $\mathcal F$ the pure marginal factors, and an eligible staple sum has norm between three and six. Relative to its peak the density is at least $e^{-3}$ within angle $\beta^{-1/2}$. The peak-reduced integral costs $C\beta^{-3/2}$ by the radial Gaussian bound, while the ball volume is at least $c\beta^{-3/2}$. This proves fixed minorization. Excess ineligible links force distinct large-deficit faces, so the subset estimate above and at most $7^{qL}$ choices give cost $e^{-c\beta qL}$. Independent success flags then leave fewer than $q/2$ good words with probability at most $C e^{-c qL}$.

Use the circle proof's $h$ for the angular radius in this paragraph. The mixture residual depends on prior **base** prefixes, leaving the successful coordinates independent and arcsine after conditioning on flags and bases. The aligned conjugations put the accumulated rotations on the left in the given order. Haar centering followed by circle differencing removes every zero frequency in a good argument. The product Fejér means converge against the integrable angular density, so the deformations act solely on finite Fourier terms and holomorphic Wilson coefficients. The inverse hop is entire in the exponential coordinates. The arcsine endpoint connectors cost $O(\sqrt\epsilon)$, with $\epsilon$ the endpoint cut. The contour changes each real output by an imaginary displacement of norm at most $\kappa h^2\le u$. For $r\ge16$ successes, the negative fourth moment of $S_j$ is at most $2^{16}r^{-4}$ and $\mathbb E e^{-2\alpha S_j}\le e^{-\alpha r/4}$ for $\alpha=\kappa h^2$. The squared frequency sum has expectation at most $1024(\alpha r)^{-2}e^{-\alpha r/8}$. For $L/\beta$ sufficiently large each good word has $\alpha r\ge1$. With success probability $\lambda$, the total over good words has at least $\lambda qL/8$ successes. After Cauchy–Schwarz the Jacobian and frequency exponent together cost

$$
 (2\kappa^2-\kappa\lambda/128)h^2 qL
 =-\kappa\lambda h^2 qL/256,\qquad \kappa=\lambda/512.
$$

Since $h^2=1/(16\beta)$ this absorbs every fixed exponential in $q$ upon increasing the lower bound on $L/\beta$. The unused factor of Cauchy–Schwarz is the unconditional second moment (2). Returning to $2h$ inserted rows, skew reduction bounds each undivided coefficient by the product of the largest $6V-h$ paired singular values, at most $u^{-h} C_m^\eta(i\tau;u)$. The charge division has modulus one. No inverse or sign hypothesis enters this bound.

## Exact replay

The submitted checker passed 3,814 tests. My independent checker passed **5,043** assertions. It uses fundamental complex shifts with $\tau=\operatorname{arctanh}(a)$, all sixteen spin choices, exact Hermitian elimination and a nonzero four-row coefficient at a shifted kernel. It also tests axis exchanges, thermal grids of both parities, noncommuting transfer factors and real and complex aligned link products.

~~~sh
git show 1c3c04887a561cae7a6aac684468a886ec187fbb:n1/research/november_majorana_transfer_20261201/check_wilson_many_line_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt, comb
import sympy as sp
cnt=Counter()
def eq(tag,left,right):
    assert left==right,(tag,left,right)
    cnt[tag]+=1
I=sp.I
id2=sp.eye(2)
zero2=sp.zeros(2)
id4=sp.eye(4)
eps=sp.Matrix([[0,1],[-1,0]])
S1,S2,S3=sp.Matrix([[0,1],[1,0]]),-I*eps,sp.diag(1,-1)
G=[sp.diag(id2,-id2)]+[sp.Matrix([[zero2,I*u],[-I*u,zero2]]) for u in (S1,S2,S3)]
C=sp.Matrix([[zero2,eps],[eps,zero2]])
K=C*G[0]
J=K*G[1]*G[2]*G[3]
R=sp.Rational
kron=sp.kronecker_product
S=(S1,S2,S3)
for j in (1,2,3):
    U=I*(G[0]-G[j])*G[0]*G[1]*G[2]*G[3]/sp.sqrt(2)
    eq('swap preserves charge',(U.H*U,U.T*C*U,U.det()),(id4,C,1))
    for k in range(4):
        eq('swap Clifford',U.H*G[k]*U,G[j if k==0 else 0 if k==j else k])
@lru_cache(None)
def adj(k,side,flat):
    # e^(i tau X) for X=i sigma, projectively. tau=atanh(a).
    a=R(1,32+k)
    eq('shift range',a/(1-a*a)<=R(1,16),True)
    W=id2 if flat else (3*id2+4*I*S[(k+1)%3])/5
    A=(id2-side*a*S[k%3])*W
    Ai=A.inv()
    H=sp.Matrix(3,3,lambda i,j:(S[i]*A*S[j]*Ai).trace()/2).expand()
    eq('complex adjoint',(H.T*H).expand(),sp.eye(3))
    eq('reverse hop',H.T==H.H,side==0)
    return H
def D(n,eta,m,side,flat=False):
    # n temporal sites, one spatial site. For the kernel test shift
    # only the first temporal hop, leaving its third color fixed.
    A=(4+m)*sp.eye(12*n)
    for j,g in enumerate(G):
        T=sp.zeros(3*n)
        for i in range(n):
            p=(i+1)%n if j==0 else i
            k=j+4*i
            if flat:k=2
            h=adj(k,0 if flat and (j or i) else side,flat)
            T[3*i:3*i+3,3*p:3*p+3]=h*(eta[j] if (j or p==0) else 1)
        A-=kron((id4-g)/2,T)+kron((id4+g)/2,T.T)
    return A.expand()
def gram(A):return (A.H*A).expand()
def det(A):return A.det(method='domain-ge').expand()
def ld(M,tag):
    # Fraction-free Hermitian elimination. Previous minor is real.
    from math import lcm
    n=M.rows
    A=[v.as_real_imag() for v in M]
    scale=lcm(*(int(x.q) for v in A for x in v))
    A=[(int(x*scale),int(y*scale)) for x,y in A]
    prev=1
    piv=[]
    for k in range(n):
        t,z=A[k*n+k]
        eq(tag+' real nonzero pivot',z==0 and t!=0,True)
        piv.append(t*prev)
        for i in range(k+1,n):
            a,b=A[i*n+k]
            for j in range(k+1,i+1):
                c,d=A[j*n+k]
                x,y=A[i*n+j]
                X,Y=t*x-a*c-b*d,t*y-b*c+a*d
                if X%prev or Y%prev:raise ArithmeticError
                A[i*n+j]=X//prev,Y//prev
        prev=t
    return piv
u=R(1,16)
e=(1,1,1,1)
masses=(-R(5,6),-R(1,2592),0,R(3,7))
for i,eta in enumerate(product((1,-1),repeat=4)):
    n=2 if i in (1,4,10,15) else 1
    m=masses[i%4]
    L=sp.eye(12*n)
    B=kron(J,sp.eye(3*n))
    H=kron(C,sp.eye(3*n))
    D0,P,M=[D(n,eta,m,t) for t in (0,1,-1)]
    eq('reflected stencil',M.conjugate()*B,B*P)
    for V in (D0,P,M):
        eq('skewness',V.T*H,H*V)
    gp,gm=gram(P)+u*u*L,gram(M)+u*u*L
    eq('reflected Gram',gm.conjugate()*B,B*gp)
    mid=(gp+gm)/2
    cap=gram(D0)+2048*u*u*L
    piv=ld(cap-mid,'Gram gap')
    eq('strict order',min(piv)>0,True)
    eq('determinant chain',det(gm)==det(gp)<=det(mid)<=det(cap),True)
    if n==2:
        E=D(n,(-eta[0],*eta[1:]),m,0)
        eq('seam rank',(E-D0).rank(),12)
        for q in (R(7,11),R(22,5),R(43,2),R(187,5)):
            c=[sum(1 for t in ld(gram(V)-q*L,'inertia') if t<0) for V in (D0,E)]
            eq('inertia count',abs(c[0]-c[1])<=12,True)
        a,b=[det(gram(V)+u*u*L) for V in (D0,E)]
        eq('floor determinant',max(a,b)<=(1+81/u**2)**12*min(a,b),True)
# At free m=0 a single shifted temporal link retains the constant third color.
for n in (1,2):
    H=kron(C,sp.eye(3*n))
    eq('real kernel',12*n-D(n,e,0,0,True).rank(),12)
    M=-H*D(n,e,0,1,True)
    eq('shifted kernel',M.rank(),12*n-4)
    keep=[i for i in range(12*n) if i not in [2+3*n*j for j in range(4)]]
    co=det(M.extract(keep,keep))
    eq('surviving four rows',co!=0,True)
    eq('undivided bound',u**8*(co*co.conjugate()).expand()
       <=det(gram(M)+u**2*sp.eye(12*n)),True)
# Thermal momenta in units of pi/N, keeping the odd shift in time.
for N in range(3,19):
    grid=[range(-N+(N+k)%2,N,2) for k in (0,1)]
    radii=Counter(sum(x*x for x in z) for z in product(grid[1],grid[0],grid[0],grid[0]))
    eq('thermal grid',(min(radii),sum(radii.values())),(1,N**4))
    total=0
    for r in sorted(radii):
        total+=radii[r]
        eq('thermal count',total<=16*r*r,True)
    eq('inverse second',sum(Q(N*N*n,r) for r,n in radii.items())<=128*N**4,True)
    for d in range(-N,N+1):
        t=(d+N//2)%N-N//2
        if N>6 and 3*abs(t)<=N:
            for b in (-1,1):
                eq('short path',(d+b+N//2)%N-N//2,t+b)
# Nonbinary beta. The last radius r can lie above 1/2.
for k in range(2,90):
    u0=Q(1,k**3)
    r=u0
    dyadic=Q(0)
    while r<1:
        dyadic+=u0**2*((2*r)**4+Q(1,k**4))/r**2
        r*=2
    eq('dyadic estimate',dyadic<=Q(64,3)*u0**2+Q(4,3*k**4),True)
eq('exponents',Q(2,3)<1<Q(221,220)<Q(4,3)<2,True)
# Positive real noncommuting transfer factors below one common operator.
T=sp.Matrix([[7,1],[1,6]])
for N in range(3,26):
    Z=sp.eye(2)
    for j in range(N):
        v=sp.Matrix([1,(-1)**j*(j%2+1)])
        A=T-v*v.T/2
        eq('positive transfer',A[0,0]>0 and det(A)>0,True)
        eq('noncommuting transfers',A*T!=T*A,True)
        Z=Z*A
    eq('trace domination',0<=Z.trace()<=(T**N).trace(),True)
for mask in range(64):
    per_axis=[0]*4
    for j,(a,b) in enumerate(((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))):
        if mask>>j&1:
            per_axis[a]+=1
            per_axis[b]+=1
    eq('Hölder powers',(sum(per_axis),Q(3,8)*sum(per_axis)),
                     (2*mask.bit_count(),Q(3,4)*mask.bit_count()))
# Aligned complex rotations along two real noncommuting base prefixes.
def torus(q):return sp.diag(q,sp.cancel(1/q).expand())
for side in (-1,1):
    for flags in product((False,True),repeat=4):
        base=(3*id2+4*I*S[1])/5
        shifted=base
        real=base
        angle,decay=sp.S.One,sp.S.One
        for j,b in enumerate(flags):
            V=(3*id2+4*I*S[j%3])/5
            inter=(5*id2+12*I*S[(j+1)%3])/13
            r=sp.cancel((31+j+I)/(31+j-I)).expand() if b else sp.S.One
            t=R(1000+j,1001+j)**side if b else sp.S.One
            B=(base.H*torus(r)*base*V).expand()
            K=(base.H*torus(t)*base).expand()
            eq('real rotated link',(B.H*B).expand(),id2)
            eq('imaginary displacement',(K*B).expand(),(base.H*torus(t*r)*base*V).expand())
            angle=(angle*r).expand()
            decay*=t
            real=(real*B*inter).expand()
            shifted=(shifted*K*B*inter).expand()
            base=(base*V*inter).expand()
            eq('real prefix',real,(torus(angle)*base).expand())
            eq('complex prefix',shifted,(torus(decay)*real).expand())
        for l in (1,3,7):
            eq('Fourier damping',decay**(side*l)<1,any(flags))
x=sp.Symbol('x',real=True)
def arc(poly):
    return sum(c*R(comb(k,k//2),2**k) for (k,),c in sp.Poly(poly,x).terms() if k%2==0)
eq('arcsine moments',(arc(1-x*x),arc((1-x*x)**2)),(R(1,2),R(3,8)))
for j in range(1,81):
    lam=Q(1,j+1)
    h=lam/512
    eq('contour budget',2*h*h-h*lam/128,-h*lam/256)
    eq('Laplace',1-lam+Q(3,4)*lam**2<=1-lam/4,True)
    eq('series bound',2**(j-1)>=j,True)
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
