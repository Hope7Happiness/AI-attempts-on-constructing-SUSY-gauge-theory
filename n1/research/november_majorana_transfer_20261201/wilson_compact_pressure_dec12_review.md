# Independent technical review of the signed Wilson pressure on compact intervals

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. 12 December 2026. Human operator Li Botao. OpenAI Codex GPT-6 /root derived the proof. OpenAI Codex GPT-6 /root/overlap_review supplied this distinct internal AI review.

**Verdict.** I accept (1)–(8) for all sufficiently large integer sides, real $m\in J\Subset(-1,\infty)$, $\beta/\log N$ in a fixed compact positive interval and each fixed moment order $p\ge1$. The denominator is the original thermal Wilson partition. The estimate controls an extensive log cost and the real mass derivative. It leaves the bounded physical source comparison, Ward numerator sign and nonvanishing of the mixing determinant open. No grade change or external refereeing.

## Source checks

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d4a73248472b179667b0f9c5f16124b36fd3ec59) `d4a73248472b179667b0f9c5f16124b36fd3ec59`, parent `02602bbbc9d0ee3469d3271a432e3574a8c9e839`, input main `8861e770d53d9e487c427b0f4b0f36a67a853e77`. The two files added match the first two Git blobs below. I checked the three cited proof revisions, including `d60c961bd7e1dedecddad16c665f0a551599f147`. The subsequent revision `6043944792b142661afd9504ab3ebe822530ff3c` changed only the line numbers and anchor in the sign proof's donor citation. Both local versions have the identical calculation. Paths are relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `check_wilson_compact_pressure_dec12.py` | `1c78fb74d24a802d688e0911c70f0270b19212ef` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/joint_degree_law_dec12.md` | `cc39d36f6873dd31a78242c4be8d948e5f96ad95` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |

The original sign proof used at the submitted pin has blob `835fd660a8cabff8f725f714b2ae9937b2d4b848`.

## Denominator and spin changes

The previous signed interval covers $m\ge-\beta^{-111/440}$ after choosing a fixed positive upper endpoint containing $J$. For $m=-b$ below that threshold, $b<1$ and

$$
 \beta R^2\ge 2048^{-2}\beta^{109/220},
 \qquad
 Nb\ge N\beta^{-111/440},
 \qquad
 \frac{b/2}{u}\ge \tfrac12\beta^{329/440}.
$$

Both the restriction cost $D$ and the log seam error per site $\zeta$ are bounded by $C_{J,M}\beta^{-M}$ for each fixed $M>0$. The support condition gives positive Pfaffians at both real spins. Since every pair has singular value above $u$, each factor in the clipped product equals the original singular value. Consequently $C_m(u)=P_m^{(1)}$ everywhere the weight $w_R$ is positive.

The event in (4) follows from (6)–(7) of the joint integral at each mass, uniformly in its constants. In particular the finite shift error divided by $\beta$ has exponent $1+1/220$. Even a common event on $J$ can be used. A mass mesh with spacing at most $\beta^{-3}$ takes at most $C_J\beta^3$ tests. Each singular value is 1-Lipschitz by the unitary mass increment, and each clipped log is $\beta$-Lipschitz. The per-site grid extension error for $\log C_m(u)$ is at most $6\beta^{-2}$. The free per-site derivative and the Lipschitz bound for $a(m)$ give smaller terms. The union cost is absorbed by decreasing the constant in the exceptional exponent.

The retained mass satisfies

$$
 \mathbb E_{\rm g}[w_R\mathbf1_{\mathcal A}]
 \ge e^{-VD}\left(1-\exp[-V(c\beta^{-99/100}-D)]\right)
 \ge \tfrac12 e^{-VD}.
$$

This uses only $D\le c\beta^{-99/100}/2$ and $V\beta^{-99/100}\to\infty$. No smallness of $VD$ follows. Monotonicity in the all-antiperiodic partition, positivity on the restricted support, the restricted change of spin, and the global thermal surface estimate in that order give

$$
\begin{aligned}
 \frac1V\log\frac{Z_1(k)}{Z_{\rm g}(k)p_{m,\rm f}}
 &\ge\frac1V\log\frac{Z_4(k_R)}{Z_{\rm g}(k)p_{m,\rm f}}
              -\frac{72}{(1+m)N}\\
 &\ge \frac{a(m)}\beta-C_J\beta^{-221/220}
       -D-\zeta-\frac{\log 2}V-\frac{72}{(1+m)N}.
\end{aligned}
$$

The denominator of the restricted expectation is $Z_{\rm g}(k)$, since the product $w_R$ already includes every factor $k_R/k$. Discarding the unrestricted thermal complement by positivity would be unjustified. The additive thermal comparison in the restriction proof would also be insufficient here.

## Integer periods, powers and exceptional sets

For $n=8\lceil N/8\rceil$, $N\le n\le N+7\le 2N$. Thus $\beta/\log n$ lies in a common compact positive interval, with the lower bound decreased by at most a factor two. The surface inequality compares the two signed log densities to the same infinite-volume value at the same $\beta,m$, with cost $C_J/N+C\log(1+\beta)/N^4$. The pure inequality uses its own common infinite-volume value. The free log densities differ by at most $C_J/N$ since the temporal shift excludes zero for both parities. These three costs are absorbed before multiplying by $\beta$. This step uses no monotonicity of a ratio of finite-volume partition functions.

At any integer side in scope, the normalized moment log per site equals

$$
 \frac1V\log\mathbb E_{\rm g}
               \left[\left(\frac{C_m(u)}{p_{m,\rm f}}\right)^p\right]
    -\frac pV\log\frac{Z_1(k)}{Z_{\rm g}(k)p_{m,\rm f}} .
$$

The leading $p\,a(m)/\beta$ cancels exactly. The $p=1$ upper pressure bound uses $|P_m^{(1)}|\le C_m(u)$, and Jensen with the same pointwise inequality gives the lower moment bound. Cauchy–Schwarz at $p=2$ applies to the whole maximum, with no sum over row degrees. For pure exception cost $e^{-BV\beta^{-2/3}}$, choose $N$ large enough that $C_J\beta^{-221/220}\le B\beta^{-2/3}/6$. This gives (8) and the exponent $-BV\beta^{-2/3}/3$ after normalization. The total vacuum absolute integral is at least $Z_1(k)>0$.

## Secants and complex disk

The earlier convexity proof uses positive operator coefficients and the dual Schatten norm. A scalar trace of higher powers need not have positive coefficients. At fixed $\beta$ on the enlarged logarithmic interval the forward and backward secants therefore give

$$
 \frac1V\left|\partial_\tau\log Z_1(k)-\partial_\tau f(m)\right|
 \le \frac{\sup|\partial_\tau^2 f|}{2V}h
       +C_J\beta^{-1}+2 C_J\beta^{-221/220}/h .
$$

The free bound follows from the first and second inverse moments by the chain rule. The integral term costs only its Lipschitz constant times $\sup(1+m)/\beta$, without dividing this term by $h$ again. At $h=\beta^{-221/440}$, conversion from $\partial_\tau$ to $\partial_m$ costs at most $1/\inf_J(1+m)$. This proves (6).

Integrating the derivative comparison at both the center and each interior point bounds the centered log for $|s|\le r$ by

$$
 2 C_J V\beta^{-221/440}r+C_J V r^2/2
   =2C_J c_J+C_J c_J^2\beta^{221/220}/(2V).
$$

Take $c_J$ small and $N$ large to make this at most $1/2$. The complex transfer contraction then bounds the centered holomorphic function by $e^{1/2}<2$. Its constant term is one and its linear term zero, so at radius $r/4$ the tail costs at most $2(1/4)^2/(1-1/4)=1/6$. The real parts of the one-body hole eigenvalues at the shifted mass stay uniformly positive. Consequently the complete sheet proof uses its original row, contact and static estimates. The larger radius changes only its pressure input.

## Exact replay

The submitted checker passed 18,036 tests. My independent checker passed **15,766** assertions. It tests clipped products including zero blocks, a signed finite integral with a restricted positive sector, and noncommuting positive transfer coefficients. The third trace power in that model has scalar coefficient $-6$ at degree four. The exact checks also cover the power, period and radius arithmetic. They do not prove any cutoff-uniform estimate.

~~~sh
git show d4a73248472b179667b0f9c5f16124b36fd3ec59:n1/research/november_majorana_transfer_20261201/check_wilson_compact_pressure_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from collections import Counter
from math import prod
import sympy as s
cnt=Counter()
def ck(tag,val):
    assert val,tag
    cnt[tag]+=1
# Unit-row maximum with zeros, saturation and a positive gap.
for n in range(1,9):
    for slots in combinations_with_replacement((0,F(1,8),F(1,2),1,3),n):
        for u in (F(1,8),F(1,3),F(1,2)):
            C=max(u**k*prod(slots[k:]) for k in range(n+1))
            ck('clip',C==prod(max(u,z) for z in slots))
            ck('gap',(C==prod(slots))==(u<=min(slots)))
# A signed four-atom integral with a nontrivial restricted good set.
for j in range(4,47):
    prob=(F(1,2*j),F(1,4*j),F(1,j*j),1-F(3,4*j)-F(1,j*j))
    w=(1,F(1,2),1,0)
    mu=sum(x*y for x,y in zip(prob,w))
    ck('retained',mu-prob[2]>=mu/2 and sum(prob)==1)
    for t in (1,2,5):
        P=(j,2*j,t,-F(1,j))
        Q=(j,2*j+1,2*t,F(1,j))
        C=(j,2*j,2*t,F(2,j))
        E=lambda arr:sum(x*y for x,y in zip(prob,arr))
        Z1=E(P)
        Z4=E(Q)
        Z4R=E([x*y for x,y in zip(w,Q)])
        ck('partition',0<mu*j/2<=Z4R<=Z4 and Z4/2<=Z1<Z4)
        for p in range(1,6):
            ck('normalized',1<=E([x**p for x in C])/Z1**p<=E([x**p for x in C])*(4/(mu*j))**p)
        for mask in product((0,1),repeat=4):
            a=E([u*v for u,v in zip(mask,C)])/Z1
            ck('event',a*a<=E(mask)*E([u*u for u in C])/Z1**2)
# PSD transfer coefficients whose third trace power has a negative
# scalar coefficient. Compute traces by Cayley-Hamilton.
x=s.symbols('x')
vectors=[s.Matrix(t) for t in ((1,0),(1,1),(1,-2))]
T=sum((x**j*v*v.T for j,v in zip((0,1,3),vectors)),s.zeros(2))
a=s.trace(T)
d=T.det()
u,v=2,a
for n in range(2,13):
    u,v=v,s.expand(a*v-d*u)
    if n==3:ck('signed scalar',v.coeff(x,4)==-6)
    L=s.expand(x*s.diff(v,x))
    D=s.expand(x*s.diff(L,x))
    for z in [s.Rational(1,3),s.Rational(1,2),s.Rational(2591,2592),s.S.One,s.Rational(5,4),s.Integer(2)]:
        p,q,r=[A.subs(x,z) for A in (v,L,D)]
        ck('convex',p>0 and p*r-q*q>=0)
        for h in (s.Rational(4,3),s.Rational(7,6)):
            lo=z/h
            hi=z*h
            ck('slope',L.subs(x,lo)*p<=q*v.subs(x,lo) and L.subs(x,hi)*p>=q*v.subs(x,hi))
        for phase in (s.I,-1,(3+4*s.I)/5):
            b=s.expand(v.subs(x,z*phase))
            ck('complex',s.expand(b*s.conjugate(b))<=p*p)
# Rate bookkeeping with both relevant scales.
b=F(111,440)
E=F(221,220)
ck('cap',1-2*b==F(109,220))
ck('net',3-1>E and F(99,100)<E)
ck('secant',E-E/2==F(221,440)<1)
ck('Cauchy',2*F(1,4)**2/(1-F(1,4))==F(1,6))
for N in range(8,1200):
    n=8*((N+7)//8)
    ck('period',N<=n<=N+7 and n<=2*N and n%8==0)
    ck('common bounds',F(N,n)>=F(1,2) and F(1,n)+F(1,N)<=F(2,N))
    ck('surface',F(72,N)*F(2592,2591)==F(186624,2591*N))
    # beta <= N, 2*(221/440)<2 and volume = N**4.
    ck('disk',F(N**2,N**4)<=F(1,64))
print(dict(cnt),sum(cnt.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
