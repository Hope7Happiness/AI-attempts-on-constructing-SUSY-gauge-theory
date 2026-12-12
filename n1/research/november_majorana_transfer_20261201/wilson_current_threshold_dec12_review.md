# Independent technical review of the Wilson current threshold

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. Li Botao, human operator. Derivation by OpenAI Codex GPT-6 /root. Distinct internal AI reviewer OpenAI Codex GPT-6 /root/overlap_review. 12 December 2026.

**Verdict.** I accept (1)–(9) as stated. The rates are uniform for $|m|\le1/2592$, including $m=0$, with $\beta/\log N$ in a compact positive interval. The central differences require the shorter clock interval. The sign comparison in (9) does not determine the sign or select a physical mass. No grade change or external verification.

## Revisions

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/21bbffdb29fa3004217db178e100ee26554ffeee) `21bbffdb29fa3004217db178e100ee26554ffeee`, parent `bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01`, input main `8861e770d53d9e487c427b0f4b0f36a67a853e77`. I used the open path proof at the parent and the spin theorem at `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4`. Only the first two files were added. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` |
| `wilson_open_paths_dec12.md` | `158fea1001cad51a35a30f47b3ea6d5f6c13babd` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `../joint65_20261211/wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `../joint65_20261211/wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `../joint65_20261211/wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` |
| `../joint65_20261211/wilson_1212/README.md` | `35bc4641bc7d7274a3780ebf60c6cb26e8c2ce7c` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md` | `559730c22753e2559903b381b06d4f3cdb5af2f7` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |

## Projection and rank

The spatial forward shift of the gluino at $-k$ has symbol $e^{-iq}$ in direction three. From the canonical pairing $P=A/(2\kappa)$ the sign is fixed by

$$
 P=\frac{i}{2}\epsilon_{\rm s}\sigma_3(e^{-iq}-e^{iq})
   =\epsilon_{\rm s}\sigma_3\sin q .
$$

In the free conjugation matrix $S_0=S_0(-k)$ the lower left block is $P/H$. The characteristic equation in the proof gives the annihilation projector and square roots

$$
 \frac{S_0-e^{-E}1}{e^E-e^{-E}},\qquad
 S_0^{\pm1/2}=\frac{S_0^{\pm1}+1}{e^{E/2}+e^{-E/2}} .
$$

The projector fixes the two columns with upper block $1$ and lower block $P/(He^E-1)$. On them the last two rows of $S_0^{1/2}$ multiplied by $\epsilon_{\rm s}$ give $-e^{E/2}\sigma_3\sin q/(He^E-1)$. The first two rows of $S_0^{-1/2}$ give $e^{-E/2}1$. Hence the minus in the top of the coherent spinor follows from $\epsilon_{\rm s}^2=-1$. The magnetic offset factor $(e^{iq}-1)(1+e^{-iq})/2=i\sin q$ and $\gamma_3\gamma_1$ then give both signs in (7).

Take the eight columns of (7) at $q_1,-q_1,q_2,-q_2$ in that order, the two spin columns in canonical order at each momentum, with all electric rows before the magnetic rows. Suppress exactly the common factor in (7). For the positive momenta denote the two values of $u$ by $u_1,u_2$ and those of $2\sin q/h$ by $f_1,f_2$. Pairwise addition and subtraction of the opposite momenta gives determinant

$$
 16\big[(f_1u_1-f_2u_2)(f_2u_1-f_1u_2)\big]^2 .
$$

For fixed $q_1$ each factor excludes a discrete set of $q_2$ in $(0,\pi)$. Indeed $2u\sin q/h$ is positive and vanishes in the limit at $\pi$. For the second ratio use

$$
 \frac{2\sin q}{uh}=\frac{2(H-e^{-E})}{h},\qquad
 (H-e^{-E})(e^E-H)=\sin^2 q .
$$

At $q\downarrow0$ the second ratio tends to $0$ for $m<0$, $+\infty$ for $m>0$ and $1$ for $m=0$, using $E/q\to1$ in the last case. At $\pi$ its limit is positive finite and at $m=0$ equals $2\sqrt2/3$. Analyticity proves rank eight in every punctured threshold neighborhood. A single momentum and one polarization supply two columns.

For a fixed mass and unit list, a nonzero amplitude at one of those momenta persists on an open set by projecting the transverse polarization locally. The unnormalized test columns served only to test vanishing. In the integral the orthogonal projector has norm one and the unprojected coherent rows have Gram matrix $H^{-1}1$. The oscillator factors are bounded, including the spatial curl divided by $\sqrt h$ near $k=0$. Thus the possible zero-mode discontinuity on the null set $k=0$ does not prevent dominated convergence. The integral of the positive continuous test in §2 has a positive minimum on the compact mass interval times the unit sphere. Its support in the compactified ratio variable stays away from both endpoints. Finite uniform nets of tests and finite polarization of the eight rows transfer the minimum to the actual measure, after dividing by the common upper bound for the tests.

## Adjoint and order

For $C\gamma_0$ the real symmetric involution of the proof, the adjoint of the elementary coherent column is $-C\gamma_0$ times that column. Conjugating a temporal bivector across this involution gives a minus, canceled by reversing both placements of the skew derivative. A spatial bivector and the real magnetic multiplier both give plus. Thus the map on the two four-component coefficient lists is antiunitary separately. The probe precedes the sink in the transfer product from the overlap $\bar\psi_t\psi_{t+1}$. Putting the original two odd insertions into that order costs one minus. The probe adjoint supplies the other minus in the $C\gamma_0$ reading. The $C$ reading has an extra $\gamma_0$ acting on the sink.

For $r=\lambda_j/\lambda_i$, the probe in the adjoint position gives the squared entry $|R(z)_{ji}|^2$. The exact weight is

$$
 (w_i+w_j)|(R(z)^\dagger)_{ij}|^2\frac{r^t}{1+r^N}
 =\frac{\lambda_i^{N-t}\lambda_j^t}{Z_N}|R(z)_{ji}|^2 .
$$

Thus the measure uses the adjoint even when the list is complex. Each two-step strip contributes one transfer on either side, leaving $t-2$ and $N-t-2$ ordinary steps. Translation counts $N^3$ copies of each displacement and cancels $N^{-3}$ from the profiles. Two fields give $1/g^2$ and two independently integrated readings give $1/(Z_N^2g^4)$ on the original unnormalized products.

With the signs just established, $\tau_1/g^2=-W_+-W_-$ and $\tau_2/g^2=-W_++W_-$. Substituting $S_0=\gamma_0\chi-2T_0$ for the current cancels the electric-square product. The determinant is

$$
 (-R_++R_-)(-W_+-W_-)-(-R_+-R_-)(-W_++W_-)
 =2(R_+W_--R_-W_+).
$$

The mass denominator similarly gives $2(F_+W_-+F_-W_+)$. The real substitution by $J=C\gamma_5$ preserves $C$, $\gamma_0$ and the oriented measure, and intertwines all conjugated spin matrices. The readouts are real.

## Uniform rates

Each nonzero magnetic entry connects opposite parities. Summing the two orientations of the odd index costs at most $2\|R\|^2p_-$ after extracting $1+e^{N(E_*+\epsilon)}$. The canonical bound and the profile give $\|R\|^2\le C\beta N^3$. In (2) the kernel on the same spectral interval is at least $e^{-t(E_*+\epsilon)}/2$. These imply the uniform lower errors

$$
 \frac{\log p_-}{N}+E_*\ge-\epsilon-\frac{\log(C_\epsilon\beta N^3)}{N},
 \qquad
 \frac{\log(z^*M(t)z)}t+E_*\ge-\epsilon-\frac{\log C_\epsilon}{t}.
$$

On $|m|\ge b_0>0$ the spin and open path bounds give upper errors $\delta+\log(CN^4)/N$ and $\delta+\log(C'\beta)/t$, respectively. The spatial exponential sums are bounded for each fixed $b_0,\delta$. On $|m|<b_0$ the probability is at most one and the form at most its bounded two-weight mass. Their upper errors have limit superior at most $-\log(1-b_0)$. Fix $b_0$, take the cutoff limit, then let $\delta$ and $b_0$ decrease. No uniform open path constant at zero mass is invoked.

On the shorter clock interval the shifts by $\pm\lfloor\rho N/2\rfloor$ remain in (3) with lower fraction $\rho/2$. Both exponential moments of $X=\log r+E_*$ at those shifts are $\exp(o(N))$. On $|X|>\epsilon$ one reserves $e^{j|X|}$ and gains the decaying factor $\exp[-(\lfloor\rho N/2\rfloor-j)\epsilon]$. On $|X|\le\epsilon\le1$ the derivative of $\sinh(X-E_*)^j$ is uniformly bounded. This proves (4) also at zero. Summing the positive diagonal entries gives (5), including the signed difference divided by $c_2$. Only the logarithmic rate is claimed at $t=N/2$. At the negative endpoint $\sinh E_*>0$ gives the rate for $R_+R_-$ and licenses division in (9). It supplies no ordering of the mixed quotients.

## Exact replay

The submitted checker passed 6,551 tests. My independent checker passed **1,872** assertions. It reduces the projector and square roots modulo the pole equation, factors the full determinant and separates the two ratios with rational square-root enclosures at the endpoints and at zero. It compares 864 sink-first coefficients directly with Berezin elimination and checks the two reflected placements in a noncommuting finite matrix example. It also tests asymmetric thermal entries, both clock shifts and the weighted tail inequality. Finite examples test algebraic identities only.

~~~sh
git show 21bbffdb29fa3004217db178e100ee26554ffeee:n1/research/november_majorana_transfer_20261201/check_wilson_current_threshold_dec12.py | python3 -I -B -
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
for i,g in enumerate(G):
    eq('real and reflection',(g.conjugate()*J,g.conjugate()*K),
                           (J*g,(-1 if i==0 else 1)*K*g))
    for j in range(i):
        f=G[j]*g
        eq('individual planes',(-1 if j==0 else 1)*f.conjugate()*K,K*f)
eq('real substitution',(J.T*J,J.det(),J.conjugate(),J*C,J*G[0]),(id4,1,J,C*J,G[0]*J))
# x=t^2=e^E. Reduce modulo the exact pole equation.
H,t,s,c=sp.symbols('H t s c',real=True)
x=t*t
pol=s*s-(H*(x+1/x)-H**2-1)
def vanish(tag,A):
    for entry in A:
        num=sp.cancel(entry).as_numer_denom()[0]
        eq(tag,sp.rem(num,pol,s,domain='EX').expand(),0)
P=I*eps*S3*((c-I*s)-(c+I*s))/2
L=sp.Matrix([[id2,zero2],[P,id2]])
S=L.H*sp.diag(H,H,1/H,1/H)*L
Si=L.inv()*sp.diag(1/H,1/H,H,H)*L.H.inv()
proj=(S-id4/x)/(x-1/x)
root=(S+id4)/(t+1/t)
invroot=(Si+id4)/(t+1/t)
vanish('square roots',sp.Matrix.vstack(root*root-S,invroot*root-id4))
vanish('orthogonal projector',sp.Matrix.vstack(proj.H-proj,proj*proj-proj,S*proj-x*proj))
vanish('projector trace',[proj.trace()-2])
W=sp.Matrix.vstack(eps*root[2:,:],invroot[:2,:])
V=sp.Matrix.vstack(id2,P/(H*x-1))
u=x*s/(H*x-1)
vanish('projected rows',sp.Matrix.vstack(proj*V-V,t*W*proj*V-sp.Matrix.vstack(-u*S3,id2)))
vanish('unprojected Gram',W*W.H-id4/H)
# Four momenta and two independent columns each.
u1,u2,f1,f2=sp.symbols('u1 u2 f1 f2')
def columns(u,f):
    spin=sp.Matrix.vstack(-u*S3,id2)
    return sp.Matrix.vstack(G[0]*G[1]*spin/I,f*G[3]*G[1]*spin)
A=sp.Matrix.hstack(columns(u1,f1),columns(-u1,-f1),
                   columns(u2,f2),columns(-u2,-f2))
det=sp.factor(A.det(method='domain-ge'))
print('eight rows',det)
eq('eight columns',sp.expand(det**2-256*((u1*f1-u2*f2)*(u1*f2-u2*f1))**4),0)
# q=2 atan(1/l). Rigorous rational enclosure at actual masses.
def roots(b):
    n=10**90
    a=isqrt(b.numerator*n*n//b.denominator)
    return Q(a,n),Q(a+1,n)
def ratios(m,l):
    c,s=Q(l*l-1,l*l+1),Q(2*l,l*l+1)
    eq('trigonometric arguments',c*c+s*s,Q(1))
    a=2*(1-c)
    H=1+m+1-c
    A=H**2+1+s*s
    h0,h1=roots(a*(a+4))
    d0,d1=roots(A*A-4*H*H)
    b0,b1=[(2*H*H-A+d)/(2*H) for d in (d0,d1)]
    eq('positive denominators',min(b0,h0)>0,True)
    return ((2*s*s/(h1*b1),2*s*s/(h0*b0)),(2*b0/h1,2*b1/h0))
masses=[Q(j,2592) for j in (-1,0,1)]
for m,l in product(masses,[15,100,10**3,10**6,10**10,10**15]):
    for (a,b),(c,d) in zip(ratios(m,l),ratios(m,l*2)):
        eq('disjoint exact intervals',b<c or d<a,True)
# A direct Grassmann comparison with two canonical modes and pairing.
a,b=[sp.Matrix(4,4,lambda i,j: (-1)**((int(j)&((1<<k)-1)).bit_count())
     *int((j&(1<<k))!=0 and i==j-(1<<k))) for k in range(2)]
def sliceF(h,l,r,p):
    U=id4-p*a*b
    return U*sp.diag(h*r-l*l,sp.Matrix([[r,-l],[-l,h]]),1)*U.T
def marks(F):
    return (F*b.T,-F*a.T,a*F,b*F)
def direct(N):
    dim=4*N
    A=[[0]*dim for _ in range(dim)]
    densities=[]
    def add(i,j,x):
        A[i][j]+=x
        A[j][i]-=x
    for n in range(N):
        h,l,r,p=3+n%3,(-1)**n,2+n%4,n%3-1
        densities.append(sliceF(h,l,r,p))
        for i,j in product(range(2),repeat=2):
            add(4*n+2*i+1,4*n+2*j,-((h,l),(l,r))[i][j])
        for j in (0,2):
            add(4*n+j+1,(4*n+4+j)%dim,1 if n<N-1 else -1)
        add(4*n,4*n+2,-p)
        add(4*n+1,4*n+3,p)
    @lru_cache(None)
    def pf(mask):
        if mask==0:return 1
        low=mask&-mask
        i=low.bit_length()-1
        rest=mask^low
        return sum(x*(-1)**((rest&((1<<j)-1)).bit_count())*pf(rest^(1<<j))
                   for j,x in enumerate(A[i]) if x and ((rest>>j)&1))
    def word(start,end):
        v=id4
        for f in densities[start:end]:v=v*f
        return v
    full=(1<<dim)-1
    eq('vacuum',pf(full),word(0,N).trace())
    psi=[(3,1),(1,-1),(0,1),(2,1)]
    for clock in range(1,N):
        for i,j in product(range(4),repeat=2):
            # Insert sink before the probe in the original coefficients.
            k,r=psi[i]
            k+=4*clock
            l,v=psi[j]
            value=r*v*(-1)**(k+l)*pf(full^(1<<k)^(1<<l))
            trace=(marks(densities[0])[j]*word(1,clock)
                     *marks(densities[clock])[i]*word(clock+1,N)).trace()
            eq('sink first',value,-trace)
for N in range(3,12):direct(N)
# Noncommuting odd marks. The three-state auxiliary multiplier space
# tests ordering of both derivative placements without a link limit.
F=[sliceF(2+j,(-1)**j,6-j,j-1) for j in range(3)]
B=sp.diag(*F)
D=sp.kronecker_product(sp.Matrix([[0,1,-1],[-1,0,1],[1,-1,0]]),id4)
Y=sp.kronecker_product(sp.diag(3,1,-2),id4)
L=sp.kronecker_product(2*sp.eye(3)+sp.ones(3),id4)
def apply(M,x):
    return [sum((v*w for v,w in zip(M.row(i),x)),sp.zeros(12)) for i in range(4)]
raw=[sp.diag(*(marks(f)[j] for f in F)) for j in range(4)]
E=apply(G[0]*G[2],[(D*v+v*D)/2 for v in raw])
M=apply(G[3]*G[1],[Y*v for v in raw])
U=[v+w for v,w in zip(E,M)]
for row in (raw,E,M,U):
    eq('mark adjoint',[v.H for v in row],apply(-K,row))
def read(N,t):
    R=L*(B*L)**(t-1)
    T=L*(B*L)**(N-t-1)
    def form(w):
        orig=sp.Matrix(4,4,lambda i,j:-(U[j]*R*w[i]*T).trace())
        q=[(U[i].H*R*w[i]*T).trace() for i in range(4)]
        p,m=sum(q[:2]),sum(q[2:])
        eq('charge contractions',((C*orig).trace(),(K*orig).trace()),(p-m,p+m))
        return orig,p,m
    A,fp,fm=form(U)
    G0,bp,bm=form(E)
    return A,G0,fp,fm,bp,bm
for N in (12,15,18):
    t=N//3
    mid=read(N,t)
    dA,dB,dFp,dFm,dBp,dBm=[(r-l)/2 for l,r in zip(read(N,t-1),read(N,t+1))]
    f,m=mid[2:4]
    c1,c2=[(V*mid[0]).trace() for V in (C,K)]
    t1,t2=[(V*G[0]*dB).trace() for V in (C,K)]
    s1,s2=[(V*G[0]*(dA-2*dB)).trace() for V in (C,K)]
    eq('determinant',s2*t1-s1*t2,2*(dFp*dBm-dFm*dBp))
    eq('mixing determinant',c1*t2-c2*t1,-2*(f*dBm+m*dBp))
    eq('nontrivial determinant',s2*t1-s1*t2!=0,True)
# Thermal states in a basis with alternating parity.
lam=(Q(7,6),Q(5,4),Q(4,3),Q(7,6))
Zrow=((0,2,0,1),(-4,0,5,0),(0,6,0,9),(1,0,-3,0))
for N in range(36,97,3):
    Z=sum(x**N for x in lam)
    w=[x**N/Z for x in lam]
    mu=[(b/a,(w[i]+w[j])*Zrow[j][i]**2) for i,a in enumerate(lam)
                                         for j,b in enumerate(lam) if (i-j)%2]
    F=lambda t: sum(v*r**t/(1+r**N) for r,v in mu)
    for t in (N//6,N//3,N//2):
        exact=sum(lam[i]**(N-t)*lam[j]**t*Zrow[j][i]**2/Z
                  for i,j in product(range(4),repeat=2))
        eq('adjoint spectral weights',F(t),exact)
        if t<N//2:
            wrong=sum(lam[i]**(N-t)*lam[j]**t*Zrow[i][j]**2/Z
                      for i,j in product(range(4),repeat=2))
            eq('asymmetric orientation',exact!=wrong,True)
    for m in masses:
        x=max(1+m,1/(1+m))
        b=x*Q(7,6)
        t=N//3
        tail=sum(v for r,v in mu if 1/b<r<1)
        eq('odd weight',tail<=2*(1+b**N)*sum(sum(a*a for a in row) for row in Zrow)
                             *(w[1]+w[3]),True)
        eq('positive kernel',tail/(2*b**t)<=F(t)<=sum(v for r,v in mu),True)
        u=N//12
        wt=[(r,v*r**t/(1+r**N)/F(t)) for r,v in mu]
        for shift in (-u,u):
            eq('both tilts',x**shift*F(t+shift)/F(t),sum(v*(x*r)**shift for r,v in wt))
        for j in (1,2,3):
            delta=sum((-1)**k*comb(j,k)*F(t+j-2*k) for k in range(j+1))/2**j
            eq('central shifts',delta/F(t),sum(v*((r-1/r)/2)**j for r,v in wt))
            y=Q(21,20)
            lhs=sum(v*max(x*r,1/(x*r))**j for r,v in wt if max(x*r,1/(x*r))>y)
            rhs=(x**u*F(t+u)+x**(-u)*F(t-u))/F(t)/y**(u-j)
            eq('weighted tails',lhs<=rhs,True)
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
