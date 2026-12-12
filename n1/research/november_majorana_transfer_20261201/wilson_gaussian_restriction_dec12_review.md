# Independent technical review of compact Wilson restriction

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. 12 December 2026. Li Botao, human operator. Derivation by OpenAI Codex GPT-6 /root. Distinct internal AI reviewer OpenAI Codex GPT-6 /root/overlap_review.

**Verdict.** I accept (1)–(4) with $c=1/16$, $8\mid N$, compact $J\subset(-1,\infty)$, $0<R\le1$ and $\beta R^2\ge128$. For the original temporal seam (1) uses additive units $Z_4(k)$. This leaves the relative error in $Z_1(k)$ and terminal source ratios open. No grade change or external refereeing.

## Input audit

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f9f317a2984e5fe7554d65dba6d6e336d8d3ba37) `f9f317a2984e5fe7554d65dba6d6e336d8d3ba37` has sole parent `8861e770d53d9e487c427b0f4b0f36a67a853e77`. Only the first two files were added. I checked the Git objects relative to `n1/research/november_majorana_transfer_20261201/`. The stored transfer theorem agrees byte for byte with `dca73e7869c364b5a1a712f1da1ce65a6974ef6a:n1/research/stage25_20261124/source_transfer_theorem.md`.

| File | Git blob |
|---|---|
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` |
| `check_wilson_gaussian_restriction_dec12.py` | `e8cc060301b37cefb06ef6b1eac3d1542568fc8e` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../stage35_followup_20261124/sources/signed_mass_transfer_boundary.md` | `5505e61ed4326ebadd3e537e5408bbbfdee324da` |
| `../joint65_20261211/joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `../wilson_spin_winding/operator_review.md` | `2880005bec5bd35c38bcb65a043be021f2619e9f` |
| `../wilson_temporal_clover_sources/chessboard_review.md` | `ef236c2a48934eee5ab0c626a53b3e62c9bc5ff0` |

## Gaussian kernel and a failed stronger comparison

In the product of the two features the displacement gives $e^{-\beta |X-Y|^2/2}$. The residual factor is the normalized four-dimensional density $(2\beta/\pi)^2 e^{-2\beta|z|^2}$ in coordinates centered at the midpoint. For chord at most $R/2$, the excluded mass is bounded by

$$
 \int_{\beta R^2/8}^\infty s e^{-s}\,ds
 =(1+\beta R^2/8)e^{-\beta R^2/8}\le\min(1/2,2e^{-\beta R^2/16}).
$$

Here $s=2\beta |z|^2$. At larger chord the bound follows by separating $k^{1/2}$. Intersection at chord $R$ has measure zero. The positive Gram realization uses two feature maps in a direct sum scaled by $\sqrt{1-x}$ and $\sqrt x$. Their squared norm is at most one. Integration against these maps is Hilbert–Schmidt by Haar probability, so the scalar convolution is positive trace class, including at the restricted endpoint.

In fact $h$ fails positive definiteness for the hard cutoff. Let $d=|X-Y|$ satisfy $0<d<R/4$. Along the direction $Y-X$, each line at perpendicular distance below $R/4$ from the axis meets the two balls in intervals differing by translation $d$. Their symmetric difference has length $2d$. The squared truncated feature on its ball is bounded below by $(2\beta/\pi)^2 e^{-\beta R^2/2}$. Thus

$$
\begin{aligned}
 k_R(1)-k_R(X^{-1}Y)
 &=\tfrac12\|\phi_X^R-\phi_Y^R\|_2^2\\
 &\ge d\,\frac{4\pi}3(R/4)^3(2\beta/\pi)^2e^{-\beta R^2/2},\\
 k(1)-k(X^{-1}Y)&\le\beta d^2/2.
\end{aligned}
$$

For sufficiently small positive $d$ this gives $h(X^{-1}Y)>h(1)$, violating the two-point Gram determinant. The submitted proof uses only pointwise nonnegativity of the replacement and its reflected slab norm.

## Signed comparison

The coherent integral in the source theorem (19)–(21) closes by an ordinary trace with antiperiodic spin. All scalar kernels commute with simultaneous endpoint site rotations since each $X^{-1}Y$ changes by conjugation. This holds for a single replaced bond and products of replacements. The last temporal gauge integral therefore retains the full Gauss projection also for marked words. No inverse spatial weight enters this argument.

The unoccupied-mode products for one slice of $V_s=N^3$ sites are bounded below by $\min(1,1+m)^{6V_s}$, and the inverse pairing exponential has norm at most $e^{9V_s}$. Sandwiching the resulting Fock inequality by the scalar spatial and kinetic factors gives a comparison on the invariant space even where the spatial multiplier vanishes. The invariant gauge sector tensored with the empty Fock state reduces the lower comparison operator. Min–max followed by scalar powers gives the stated $e^{-18V}\min(1,1+m)^{6V}$ lower factor. On the link balls each face has $\beta|1-U|^2/2\le1/32$. Haar probability scales there between constant multiples of $\beta^{-3/2}$ by the three-dimensional sphere chart. With $4V$ links this proves (4).

Choose a transverse antiperiodic axis for the $Z_4$ insertion. The proper spin rotation preserves the charge form. Moving the seam across a site changes twelve signs, hence preserves the orientation. The scalar slice observable $h/w_x$ has values in $[0,1/x]$ for $x>0$. Its trace against the positive thermal density is nonnegative. At $x=0$ the single-replacement integral is a polynomial in $x$ evaluated at zero, with no division by $k_R$. A transverse antiperiodic axis is unavailable for a temporal face at spin 1. The proof makes no sign inference for that case.

## Reflections and original units

Inside each slab the spatial and crossing replacements are real. The first commutes with the Fock density. The second is symmetric in the two configurations by inversion invariance. With unchanged half densities at the two ends, taking the adjoint implements the geometric reversal. At $x=0$ the replacements are made before multiplying the remaining factors, avoiding any division by zero. The finite Fock dimension and bounded kernel imply the Schatten condition even for $N=8$ where $n=2$.

The parity operator on occupation degree $r$ is $(-1)^r$, so insertion reverses the coherent overlap sign at the seam. Parity commutes with the Gauss projection and the even Fock density. Schatten Hölder absorbs this unitary at norm one, leaving ordinary traces in the new factors. After all four axes have been used the only spin is 4. For the marked branch each step replicates the marks in one new axis. The other branches have no mark. Thus for the fermionic integral the geometric mean is bounded by

$$
  Z_4(w_x)^{1-1/n^4}
  \left[(m+8)^{6V}(2 e^{-\beta R^2/16})^{n^4}\right]^{1/n^4}.
$$

The orientation bound follows by squaring the modulus and using the norm-one hopping pair on each axis. The pure estimate omits $(m+8)^{6V}$. Dividing by the unmarked integral and inserting (4) gives $\beta^{6V/n^4}=\beta^{1536}$. Integration of the $6V$ replacements gives (1) since $Z_4(w_x)$ increases to $Z_4(k)$. No step controls the same difference relative to $Z_1(k)$.

## Exact replay

The submitted checker passed 104,330 tests. My independent checker passed **3,350** assertions. It uses a longitudinal free Wilson mode with both spin twists and phases $i,-i$, a finite projected gauge model with noncommuting slice and crossing operators, and sequential reflections for every face plane and axis order. The finite models check algebra only. The proof for the interacting SU(2) gauge integral is the calculation above.

~~~sh
git show f9f317a2984e5fe7554d65dba6d6e336d8d3ba37:n1/research/november_majorana_transfer_20261201/check_wilson_gaussian_restriction_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
import sympy as s
from itertools import product,combinations
from collections import Counter
from math import prod
Q=Counter()
def ck(k,ok):
    assert ok,k
    Q[k]+=1
# Norm and radial tail via two independent two-dimensional energies.
u,v,t=s.symbols('u v t', positive=True)
tail=s.integrate(s.exp(-u)*s.integrate(s.exp(-v),(v,t-u,s.oo)),(u,0,t))
tail+=s.integrate(s.exp(-u),(u,t,s.oo))
ck('tail',s.simplify(tail-(1+t)*s.exp(-t))==0)
ck('tail split',s.simplify(s.diff((1+t)*s.exp(-t/2),t)-(1-t)*s.exp(-t/2)/2)==0)
for j in range(16,600):
    ck('small ball',2*(j+1)<=1+j+s.Rational(j*j,2))
# Longitudinal Wilson determinant on one transverse momentum.
for N in (8,16):
    for mass,(c,d,e) in product((s.Rational(-1,2),0,s.Rational(1,3)),combinations((-1,s.Rational(-3,5),0,s.Rational(3,5),1),3)):
        B=4+mass-c-d-e
        S=3-c*c-d*d-e*e
        A=1+B*B+S
        M=s.Matrix([[B*B+S,S],[1,1]])
        ck('mode',M.det()==B*B and M.trace()==A)
        for phase in (1,-1,s.I,-s.I):
            T=s.zeros(N)
            for j in range(N):T[j,(j+1)%N]=1 if j<N-1 else phase
            D=A*s.eye(N)-B*(T+T.H)
            ck('twist',D.det(method='domain-ge')==s.trace(M**N)-(phase+1/phase if phase in (s.I,-s.I) else 2*phase)*B**N)
# Covariant slabs with gauge averaging, parity, and a crossing difference
# indefinite on the full space. At x=0 some spatial weights vanish.
I=s.eye(3)
J=s.diag(1,-1,1)
R=s.diag(1,1,-1)
G=s.kronecker_product(s.eye(4)[[2,3,0,1],:],J)
P=(s.eye(12)+G)/2
Pi=s.kronecker_product(s.eye(4),R)
X=s.Matrix([[2,1,0],[1,4,0],[0,0,2]])
Y=s.Matrix([[3,-1,0],[-1,2,0],[0,0,4]])
rows=[X,Y,J*X*J,J*Y*J]
H0=s.Matrix(4,4,lambda i,j:[1,3,1,3][(i-j)%4])
H=s.kronecker_product(H0,I)
ck('negative',H0*s.Matrix([1,-1,1,-1])==-4*s.Matrix([1,-1,1,-1]))
ck('projector',P*P==P and P.T==P and P*Pi==Pi*P)
for a in range(5):
    K=16*9*s.eye(12)+a*a*H
    L=s.diag(*[(4 if j%2==0 else a)*r for j,r in enumerate(rows)])
    W=L**2
    U=s.diag(*[(j%2)*r**2 for j,r in enumerate(rows)])
    for B in (K,L,W,U,H):
        ck('commuting',B*P==P*B and B*Pi==Pi*B)
    T=L*K*L
    ck('noncommuting',(K*W!=W*K)==(a!=0))
    def slab(j,k):
        B=L
        for p in range(4):
            B=B*(H if j==p else K)
            B=B*(L if p==3 else (U if k==p+1 else W))
        return B
    def tr(B):return s.trace(P*B)
    ck('base',slab(None,None)==T**4)
    for n in (2,4,6):
        V=tr(T**(4*n))
        ck('positive',V>0)
        for j,k in product((None,0,1,2,3),(None,1,2,3)):
            A=slab(j,k)
            ck('reflection',A.T==slab(None if j is None else 3-j,None if k is None else 4-k))
            Z=tr((A.T*A)**(n//2))
            ck('norm',Z>=0)
            for D in (s.eye(12),Pi):
                b=tr(D*A*T**(4*n-4))
                ck('Holder',abs(b)**n<=V**(n-1)*Z)
                if j is None and D==s.eye(12):ck('slice',b>=0)
# Geometric replication by sequential reflection in arbitrary axes.
from itertools import permutations
for n in (2,4):
    for plane,order in product(combinations(range(4),2),permutations(range(4))):
        v=[tuple(1+(j in plane)*int(j in p) for j in range(4))
           for p in ((),(plane[0],),(plane[1],),plane)]
        marks=[v]
        anti={0}
        for axis in order:
            anti.add(axis)
            marks=[[p[:axis]+(4*b+(p[axis] if b%2 else 4-p[axis]),)+p[axis+1:]
                    for p in f] for f in marks for b in range(n)]
        cells={tuple(z//4 for z in f[0]) for f in marks}
        ck('count',len(marks)==len(cells)==n**4 and len(anti)==4)
        ck('corners',len(set(p for f in marks for p in f))==4*n**4)
        ck('inside',all(0<z%4<4 for f in marks for p in f for z in p))
        ck('root',6*(4*n)**4==1536*len(marks))
print(dict(Q),sum(Q.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
