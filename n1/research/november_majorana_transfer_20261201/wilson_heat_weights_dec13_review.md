# Independent technical review of smoothed Wilson source weights

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and the periodic example. No correction required.** I authored the upstream geometric transport argument and previously reviewed the patch theorem, residual boxes, defect cost, exterior remainder, diffuse sources, end intervals and scaled spectators. I independently checked the present application, including the heat estimate from source sheets.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `09a22d2ea31b56907b659506461cf7ced2b321fd` | `e9490249aa40b047b907f32c0c6aa3e264727f35` |
| Scaled spectators | `a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1` | `b3f30142074b1971c6e433058fd8f6c00bffd141` |
| Source sheets and sole parent | `723759d957eb0faaac5f9edb32eb9d3ef3ab7f18` | `0a61c07f81547473fa9e9142585843e73842693d` |
| Reviewed commit | `8c852722c8fce099363f0943f39807abe2d74d96` | `c9335ea6f17c353dea46ae51ec9704526eb92d86` |

The reviewed commit adds only the first two files below. All paths are relative to `n1/research/november_majorana_transfer_20261201`. The four supplier pins in the manuscript match the objects at the parent. The last eight suppliers are unchanged from input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_heat_weights_dec13.md` | `79acbeec7abd0def9a735f382c32be9a862976b1` | `c549055fa70fcc9d2dfb6fd6d21c89627d74eb91e0e0bbf3fdde55f66c50d67c` |
| `check_wilson_heat_weights_dec13.py` | `943495c3f6563a15672fcb459733371d2389e4f4` | `8c04d0504a22310a7e078f442e7465de0c1f35f454d279b6490579421a323f70` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `wilson_source_sheets_dec13.md` | `4f54bd96ef6f37a739c350ed0a904193f0ba70ca` | `bb9d810105200971be9808a69001e4f44a7405c88aa9caa8c3f569fd2b0bee9d` |
| `wilson_fourth_sources_dec13.md` | `070e77da99cfc1004e06080a046130ac43c7dfac` | `8a4284734343a2ae105ab1953673b376b6d5b0a8e877e53901a545ea2cf0e86d` |
| `wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `wilson_diffuse_sources_dec13.md` | `3ad8274b4ac47574d13d6dd2ed699f9055a93571` | `a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |

## Heat and trace order

Keep $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, $-cg^2<m\le1/2592$ and $0<c<c'<2G_0+4I_W$ as in scaled spectators §1. The real diagonal envelope $W$ on all $12V$ coordinates is deterministic. For its site sums $u$ of squared weights, autocorrelation $D$ and scalar periodic heat kernel $p_s$ of source sheets §2, counting convolution gives

$$
 \gamma(s)=\langle u,p_s*u\rangle=\|p_{s/2}*u\|_2^2,\qquad
 \gamma(s+t)\le\gamma(s),\qquad
 \sum_{i\ \mathrm{coordinates}}w_i^4\le D(0)=\gamma(0)\le M .
$$

Use $B=\operatorname{Re}D_W(0)+g^2$ with the physical spin seam, $P_h=\mathbf1_{\{B\le h\}}$. We have $g^2\le B\le 8+g^2$ and $P_{10}=1$ eventually. Spectral comparison followed by congruence with $W$ gives

$$
 0\le WP_hB^{-1}W\le eWB^{-1}e^{-B/h}W,\qquad
 \|B^{-1/2}P_h W\|_4^4
 =\operatorname{Tr}\big[(WP_hB^{-1}W)^2\big]
 \le e^2\left\|W\int_{1/h}^\infty e^{-sB}\,ds\,W\right\|_{\rm HS}^2 .
$$

Indeed for positive matrices $0\le F\le H$ the trace difference is $\operatorname{Tr}[(H-F)(H+F)]\ge0$ by cyclicity and positivity after conjugation by $(H-F)^{1/2}$. No order of the squared matrices is needed. The two-time entry product is dominated in modulus by the two scalar walks and $e^{-g^2(s+t)}$. Each coordinate pair supplies squared weights, giving exactly $D(z)$ after collecting the majorant by displacement $z$. The unitary seam costs one. For $s\le t$ take the supremum in the second walk. Symmetry then bounds the last member by

$$
 2Ce^2\int_{1/h}^{\infty}e^{-g^2s}\gamma(s)
 \left[\frac1{1+s}+\frac{e^{-g^2s}}{Vg^2}\right]ds .
$$

The finite-volume term costs at most $Ce^2M/(Vg^4)$. This proves (2). With the manuscript's $q=(\log\beta)/\sqrt\beta$, $J=1+\log(1+\beta q^2)$, assume $\gamma(\beta^\delta)\le\epsilon$ for $0<\delta<1/2$. Above $\beta$ the integral of $e^{-4s/\beta}/(1+s)$ is at most $e^{-4}/4$. Below $\beta$ the split at $\beta^\delta$ costs at most $M(\log 2+\delta\log\beta)+\epsilon\log\beta$ at $h=10$. For $q^2\le h\le\beta^{-1/2}$, $1/h\ge\sqrt\beta$, so $\gamma(s)\le\eta_*=\gamma(\sqrt\beta)\le\epsilon$ throughout and $\log[(1+\beta)/(1+1/h)]\le\log(\beta h)$. Thus both lines of (3) hold with constants independent of $M,\delta,\epsilon$.

## Translation, cutoff and final tail

Use $A=\mathrm{chir}\,D_W(m)$, $X=A^{-1}-K$ with transported kernel $K$, and $R=\|WX\,\mathrm{chir}\,C^{-1}W\|_{\rm HS}$ with spin chirality and charge matrix $C$. Let $\int_*$ denote restriction to the intersection $G\cap\mathcal A$ of the event with no bad boxes and the geometric event under $d\nu=|P_m|d\mu_\beta/Z_m$, with original vacuum $P_m$, gauge law $d\mu_\beta$ and signed divisor $Z_m$ of scaled spectators §1. The measure $\nu$ has total mass at most two. The middle operator $B^{1/2}A^{-1}B^{1/2}$ is bounded on $G$ by residual inverse (1) and accretivity above its endpoint. Spin factors commute with $B,P_h$. Schatten Hölder uses the two outer fourth norms, with no commutation of $W$ or $A$ through $P_h$.

For each fixed $h$, fourth-power sources (4) applies since $g^2\le q^2\le h\le\beta^{-1/2}\le q$ eventually. Its covariant extension by zero on singular fields or failure of that global estimate gives an integrated squared row and column cost $Cq^2/h$ by translation of the full site traces. This avoids stationarity of $G$. Applying $2w_i^2w_j^2\le w_i^4+w_j^4$ yields

$$
 \begin{aligned}
 \int_*\|W(X-P_hA^{-1}P_h)\,\mathrm{chir}\,C^{-1}W\|_{\rm HS}^2\,d\nu
 &\le CM q^2/h,\\
 \int_* R^2\,d\nu
 &\le C[\eta_*(1+\log(\beta h))+M q^2/h].
 \end{aligned}
$$

Indeed $\beta^2/(16V)=(Vg^4)^{-1}\le q^2/h$ eventually. This proves (4). For $h=q^2e^t$ with $0\le t\le t_0=\tfrac12\log\beta-2\log\log\beta$, the compressed squared norm is bounded by $C[M+\eta_*(J+t)]$. Unless the complementary squared norm exceeds $M>0$, $R^2\le C_0[M+\eta_*(J+t)]$ with $C_0=2C+2$. Markov costs $C_1 M e^{-t}/M=C_1 e^{-t}$. Neither constant requires small $M$. At $h=10$, the full inverse estimate and the squared row and column bounds on $K$ give $R^2\le C_2[M+(M\delta+\epsilon)\log\beta]$. Fix positive constants throughout before choosing, for arbitrary $a>0$,

$$
 \delta=\min\left(\frac14,\frac1{8a C_2 M}\right),\qquad
 \epsilon=\min\left(\frac1{8a C_2},\frac1{2a C_0}\right).
$$

Integrating the tail up to the final threshold and bounding the rest by the full estimate gives

$$
 \begin{aligned}
 \int_* e^{aR^2}d\nu
 &\le e^{aC_0(M+\eta_*J)}
 \left(2+C_1\int_0^{t_0}aC_0\eta_*e^{-(1-aC_0\eta_*)t}\,dt\right)
     +C_1 e^{aC_2 M}\beta^{1/4}e^{-t_0}\\
 &\le (2+C_1)e^{aC_0(M+\eta_*J)}
       + C_1e^{aC_2M}\beta^{-1/12}.
 \end{aligned}
$$

Here $aC_0\eta_*\le1/2$ and $t_0\ge(\log\beta)/3$ eventually. The integral term vanishes when $\eta_*=0$. This proves (5).

## Exterior norm and sectors

For the transported comparison let $C_K M$ bound $\|WK\,\mathrm{chir}\,C^{-1}W\|_{\rm HS}^2$ by the row and column estimate. Localized sources §2 gives squared two-form norms at most $C_KM+R^2$ and two-form difference norm at most $R/\sqrt2$. Thus after factoring out $P_m>0$ on $G$, the exponential difference costs at most $\sqrt2 R e^{2(C_K M+R^2)}$ and the individual norm at most $e^{(C_KM+R^2)/2}$. Take $a=8$ in (5). Hölder with exponents $2,4,4$ on $R$, the absolute scalar spectator $|S|$ and the exponential gives the square root in (1) by (4) and scaled spectators (2). Replacing $R$ by one suffices for the individual norm.

On $G\setminus\mathcal A$ the mass is at most $Ce^{-c_1Vq^2}$ by diffuse sources §3. Each exact nonempty bad sector uses its own shifted inverse $G_S$, vacuum $p_S$ and multiplier $R_S$ of exterior remainder §1, with the subscript denoting boxes. Residual inverse (1) bounds the corresponding middle operator everywhere on that sector. At $h=10$ the Gaussian costs at most $C_M\beta^{C_M}$ even at squared radius two. Localized sources (3) costs $e^{CM}$ times the multiplier norm at the fixed radius of exterior remainder (1). This radius is independent of the tail endpoint above. The comparison vacuum is bounded by the same product of $|p_S|$ and the multiplier norm by the empty coefficient. For a fixed product of $d$ prescribed faces, $|S|\le C\beta^{d/2}$ and the total exceptional cost is bounded by

$$
 C_M\beta^{C_M+d/2}
 \left(e^{-c_1Vq^2}+Ve^{-\kappa_1/g^4}\right)
 \le Ve^{-\kappa/g^4},\qquad 0<\kappa<\kappa_1 ,
$$

since $g^{-4}=\beta^2/16$ and $Vq^2g^4\to\infty$. There is no division by a vanishing unshifted Pfaffian. Writing $T=WU'$ with $U'$ contractive preserves the estimates under all measurable rectangular substitutions by exterior powers. The result keeps the original negative exponent, charge Pfaffian division, signed partition and fixed spectator placements. It gives no critical tuning.

## Periodic example and convergence

For spacing $L=\lceil\log\beta\rceil$ and $n=\lfloor N/L\rfloor^4$ retained sites, the last gap on each coordinate circle is $L+(N\bmod L)$. Any radius-$r$ ball contains at most $(1+\lfloor 2r/L\rfloor)^4$ selected sites. The single-coordinate weights $(M/n)^{1/4}$ give $\gamma(0)=M$ and a factor $M/n$ per selected ordered pair. For $0\le s\le N^2$, $V^{-1}\le4(1+s)^{-2}$. The initial ball of radius $\sqrt{1+s}$ and its doublings in source sheets (4) give

$$
 \gamma(s)\le CM(1+s)^{-2}
 \left(1+\frac{\sqrt{1+s}}L\right)^4
 \left(1+\sum_{\substack{j\ge0\\\mathrm{dyadic\ shells}}}2^{4j}e^{-c2^j}\right)
 \le C'M[(1+s)^{-2}+L^{-4}].
$$

Thus $\gamma(\beta^\delta)\to0$ and $\eta_*J\le CM[\beta^{-1}+L^{-4}]J\to0$. More generally $h=q^2\log\beta$ is admissible eventually, $1+\log(\beta h)=1+3\log\log\beta\le3J/2$ and $Mq^2/h=M/\log\beta$. This gives the claimed convergence with just the fixed-$\delta$ smallness and $\eta_*J\to0$. At radius $2N$ every periodic displacement enters. For any fixed $0\le d<4$,

$$
 \frac{\sum_{z\ \mathrm{displacements}} D(z)}{(2N)^d}
 =\frac{Mn}{(2N)^d}
 \ge\frac{M N^{4-d}}{2^{4+d}L^4}\longrightarrow\infty .
$$

Hence the example genuinely exceeds the hypothesis of source sheets (1).

## Reproduction

KaTeX 0.16.21 parsed all 12 displays and 93 inline expressions in the reviewed manuscript in strict mode. From the repository root, using Python 3.13.2, the submitted checker gave the following output.

```sh
set -e
rev=8c852722c8fce099363f0943f39807abe2d74d96
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_heat_weights_dec13.md check_wilson_heat_weights_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_heat_weights_dec13.py" | python3 -I -B -
```

```text
8c852722c8fce099363f0943f39807abe2d74d96 c9335ea6f17c353dea46ae51ec9704526eb92d86 723759d957eb0faaac5f9edb32eb9d3ef3ab7f18
A	n1/research/november_majorana_transfer_20261201/check_wilson_heat_weights_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_heat_weights_dec13.md
79acbeec7abd0def9a735f382c32be9a862976b1
c549055fa70fcc9d2dfb6fd6d21c89627d74eb91e0e0bbf3fdde55f66c50d67c  -
943495c3f6563a15672fcb459733371d2389e4f4
8c04d0504a22310a7e078f442e7465de0c1f35f454d279b6490579421a323f70  -
Wilson heat weights: 1921 exact checks passed
```

## Independent exact diagnostic

Run the Python block with `python3 -I -B -`. The first calculation uses the actual antiperiodic two-site time walk with trivial links, three periodic spatial axes and $g^2=1$. Its gap is two and its time hops cancel. With $1/h=\log(1+1/d)$ for integer $d$ the exponential smoothing factors are rational. The comparison uses $(1+1/d)^d<e$. The periodic grid calculation independently encloses $\gamma(4)/M$ using the line walk conditioned on a Poisson count, bounding the discarded tail in both numerator and denominator. The last block tests the shifted multiplier and all even coefficients in a two-pair model.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, prod

checks = Counter()
def ck(label, test):
    assert test, label
    checks[label] += 1

# Two sites per axis, time is the high bit. The two time hops cancel.
# g^2=1. x=exp(-s). The gap of B is 2. Each spatial excitation adds 2.
I = range(16)
def p(x, z, dim=4):
    j = z.bit_count()
    return ((1+x*x)/2)**(dim-j)*((1-x*x)/2)**j
def heat(x, z):
    return x*x*p(x,z,3) if z<8 else 0
def walsh(z, values):
    return sum((-1)**((z&j).bit_count())*v for j,v in enumerate(values))/len(values)
def inverse(x, d):
    # d=None gives the scalar periodic inverse integrated from -log(x).
    if d is None:
        return [walsh(z,[x**(1+2*j.bit_count())/(1+2*j.bit_count()) for j in I]) for z in I]
    levels = [2+2*j.bit_count() for j in range(8)]
    v = [x**l/l if l<=d else 0 for l in levels]
    return [walsh(z,v) for z in range(8)]+[0]*8

for d in range(2,9):
    # 1/h=log(1+1/d), so d<h<d+1. (1+1/d)^d < e.
    x = F(d,d+1)
    f = inverse(F(1),d)
    g = inverse(x,8)
    k = inverse(x,None)
    for z in I:
        ck("heat", walsh(z,[x**(2+2*(j&7).bit_count()) for j in I]) == heat(x,z))
        ck("resolvent", 0<=g[z]<=k[z])
    for l in range(2,9,2):
        ck("order", int(l<=d)<=x**(l-d))
    for seed in (1,3,6):
        w = [(-1)**i*((seed*i*i+5*i+seed)%7-3) for i in I]
        D = [sum(w[i]**2*w[i^z]**2 for i in I) for z in I]
        def tr(v):
            return sum((w[i]*v[i^j]*w[j])**2 for i,j in product(I,repeat=2))
        ck("trace", tr(f)<=tr(g)/x**(2*d)<=sum(D[z]*k[z]**2 for z in I)/x**(2*d))
        for y in (x,x/2,x/3):
            L = sum(D[z]*heat(x,z)*heat(y,z) for z in I)
            H = sum(D[z]*p(x,z)*p(y,z) for z in I)
            ck("times", 0<=L<=x*y*H<=x*y*p(y,0)*sum(D[z]*p(x,z) for z in I))

# Actual ceiling and seam, beta=16 floor(log_2 N). Certify e by its series.
e0 = sum(F(1,factorial(j)) for j in range(10))
for N in (11,13,17,19,23,29,32,37,50,71):
    beta = 16*(N.bit_length()-1)
    L = next(j for j in range(1,10) if e0**j>beta)
    ck("ceiling", (e0+F(1,3000000))**(L-1)<beta)
    C = range(0,(N//L)*L,L)
    n = len(C)**4
    D = [sum((x+z)%N in C for x in C) for z in range(N)]
    for M in (F(1,100),F(113),F(10**12)):
        ck("mass", M*D[0]**4/n==M and M*sum(D)**4/n==M*n)
    ck("volume", n*(2*L)**4>=N**4)
    for r in range(N//2+1):
        for y in range(N):
            cnt = sum(min((x-y)%N,(y-x)%N)<=r for x in C)
            ck("seam", cnt<=1+(2*r)//L)

    # Continuous heat at s=4. Keep Poisson terms 0 through 40.
    # Bound the remaining mass by a geometric series, then tensorize.
    a = [F(i==0) for i in range(N)]
    b = [F(0)]*N
    t = F(1)
    for j in range(41):
        b = [v+t*u for v,u in zip(b,a)]
        a = [(a[(i-1)%N]+a[(i+1)%N])/2 for i in range(N)]
        t *= F(4,j+1)
    tail = t/(1-F(4,42))
    Z = sum(b)
    H = sum(u*v for u,v in zip(D,b))/len(C)
    lower,upper = (H/(Z+tail))**4, ((H+tail)/Z)**4
    ck("profile", F(n,N**4)<=lower<=upper<=F(1,25)+F(1,L**4))

for a,C0,C2,M in product((F(1,13),F(8),F(41)),(1,3,197),(1,71),(F(1,99),F(1),F(10**30))):
    delta = min(F(1,4),1/(8*a*C2*M))
    eps = min(1/(8*a*C2),1/(2*a*C0))
    ck("parameters", 0<delta<F(1,2) and a*C2*(M*delta+eps)<=F(1,4))
    for eta in (0,eps/11,eps):
        r = a*C0*eta
        ck("tail", 0<=r/(1-r)<=1)
    for k in (10,20,50):
        # beta=2^(12k), log beta < 12k, final cost <= beta^(-1/12).
        ck("endpoint", (12*k)**2*2**(3*k)*2**k<=2**(6*k))

# Four odd tags. Shift only the first pair by 1. The second has mass 2.
for m in (F(-1,2),F(0),F(1,7)):
    for w in ((2,-1,0,3),(1,1,1,1),(13,2,5,-7)):
        x,y = w[0]*w[1],w[2]*w[3]
        p = 2*(m+1)
        r,t = m/(m+1),1/(m+1)**2
        b,c = x/(m+1),F(y,2)
        actual = [2*m,2*x,m*y,x*y]
        restored = [p*r,p*(r*b+t*x),p*r*c,p*(r*b+t*x)*c]
        ck("restored", actual==restored)
        ck("radius", r*r+4*t*t*x*x<=(r*r+t*t/9)*prod(max(1,6*i*i) for i in w))
        if not m:
            ck("zero", actual[0]==0 and any(actual[1:]))
print(dict(checks),sum(checks.values()))
```

```text
{'heat': 112, 'resolvent': 112, 'order': 28, 'trace': 21, 'times': 63, 'ceiling': 10, 'mass': 30, 'volume': 10, 'seam': 6314, 'profile': 10, 'parameters': 54, 'tail': 162, 'endpoint': 162, 'restored': 9, 'radius': 9, 'zero': 3} 7109
```

The 1,921 submitted and 7,109 independent checks total 9,030. These finite diagnostics supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
