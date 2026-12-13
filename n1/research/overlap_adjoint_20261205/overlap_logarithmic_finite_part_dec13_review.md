# Independent technical review of the finite part of the second repeated inverse

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3) and §4 at the clarified revision.** The first submission left the displacement range of the bounded logarithmic subtraction implicit. I raised this issue and checked the amendment. The fixed-distance restriction is necessary. The heat expression in (2) remains uniform over all centered torus displacements.

I previously wrote the geometric transport note, contributed observations credited in two-sided counts §3 and local spectral law §3, and reviewed the repeated-grid comparison. This review checks the two earlier proposals at order two and the new finite part.

## Immutable inputs and attribution

| Revision | Commit | Tree |
|---|---|---|
| Scalar proposal | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Local proposal | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Parent of first submission | `b74843d63990cab79ade6469b438f527a60b6926` | `0761171fa33c93e2c55333c6ea48b619edd0d836` |
| First submission | `6f68cb3a349ada4106882aa5bf438e59a000e9ab` | `7bfa6b3c756f0c46a6afdfbc44f1e7fec779b4ff` |
| Clarification | `bd25b3886686281551e401df35f2c2ff13070d0c` | `c67190444926bd9426675e92791d94a480a8caaa` |

The first submission added the proof and checker. Its original proof blob is `9b5d1d192a124de66674ec26a5252a66e6248df3`, SHA-256 `78c55539c73bb5b407ed65ce79a7ec50ff6a60f6c1389ec2298f2b082f727a72`. The clarification changes only the scope sentence after (3). The checker is identical. The two direct and seven supporting references below match the first submission and its parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File at clarification | Git blob | SHA-256 |
|---|---|---|
| `overlap_logarithmic_finite_part_dec13.md` | `4ad3e86fccb716f56769eb9e0758be0626cf0be3` | `0cfb08dd0f6d0754cbdd201d44d4c3178037a912236c1db6f941d26356b6f81d` |
| `check_overlap_logarithmic_finite_part_dec13.py` | `7a3e8578d4dcb3cd34448f939eeb117795b09efb` | `761daebbdad7bdee82793d0f259cd36051c1433a7a854ac59b907699906ea272` |
| `overlap_repeated_grid_dec13.md` | `72420379ee90bc858577f7dc324f4e67d392bc9e` | `1632c2a824307e47c5973bce654eb3ac4799f1a6a98ccbae9c0c9ad6068f7fd9` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `overlap_kinetic_spectrum_dec13.md` | `dfae51d569e0885d108758286462073bf21f7a45` | `96e9e95d17fb26f2df0e7ba61e2f8907e4574dae283cc58f5f2feaa213416342` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `overlap_neutral_repeated_marks_dec13.md` | `24844734a573390f5b6d2fae893c6aac1ea18e22` | `4a7c621ee7b0f40b7d01223ceea292389d62eac8e9c0c3b8f974676c9b2fbc3a` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `overlap_distinct_quartets_dec13.md` | `b4683fc32c0db5bd7b78b2511f1c6020125dda5c` | `10778065a84e9b43fa1f38a37289ac387866eca026250f476f19b9995e0d663b` |

The [scalar proposal, §2 at order two](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7678545137) and [local proposal, §1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7679534479) credit Li Botao and ChatGPT GPT-6.2. Their named local files agree with the respective input commits. I compared the staged texts to the GitHub bodies. Each staged text appends one LF.

| Comment and form | Bytes | Git blob | SHA-256 |
|---|---|---|---|
| 7678545137 body | 7170 | `447effa289d1b8207704aae9e76f619f774ef80c` | `52c066750ca39fff9f718084704e5352ef20bcfca3e2915d748dfe6923823432` |
| 7678545137 staged | 7171 | `9f8e716194773f34bad083eb5321b5dfea90f75b` | `8e100afd7fa0c950889206ecea2abf99e6b2dd8c2f1d5b4c0da9aa8e5d96fb12` |
| 7679534479 body | 7259 | `e50658c760a01896b72be81c60295661ea07f07d` | `58684743ab0f5a2342ca0515b2f79bb9a62d79074b0129b120e3c7115649d054` |
| 7679534479 staged | 7260 | `b6ce15f94895694dc77021ce773130de865488c9` | `8b6936f6136bdb5c61d6bc26b40bd728ad67162c3132ee945b15d9fca694aa45` |

## Free symbol and the scalar proposal

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval, the thermal adjoint half overlap, original smooth collar and positive Majorana exponent. Gauge and spatial spin are periodic and gluino time is antiperiodic. Use the independent probe $0<m\le1$, $t=m^2$, $q=(\log\beta)/\sqrt\beta$ and $u_0=\sqrt{\log\beta/\beta}$. At $r=2$ the complete repeated inverse has scalar free eigenvalue $F_t(p)$ of (1), including $t^{-2}$ at a zero and zero at a unit singular value.

For $u=|p|^2/4$ near zero the free square $v(p)$ of free anchor §1 has $a=v/(1-v)$. In the symbol its polar denominator is the square root of $1+2\sum_{\mu<\nu\ {\rm axis\ pairs}}(1-\cos p_\mu)(1-\cos p_\nu)$. Expanding that root and the Wilson scalar numerator gives

$$
\begin{aligned}
v&=u-\frac1{48}\sum_{\mu\ {\rm axes}}p_\mu^4
+\frac18\sum_{\mu<\nu\ {\rm axis\ pairs}}p_\mu^2p_\nu^2+O(|p|^6),\\
a&=u+\frac1{24}\sum_{\mu\ {\rm axes}}p_\mu^4
+\frac14\sum_{\mu<\nu\ {\rm axis\ pairs}}p_\mu^2p_\nu^2+O(|p|^6).
\end{aligned}
$$

These are analytic near zero, with differentiated remainders bounded by $C|p|^5$. Thus $a\ge c u$ there. Off that ball $v$ is bounded below and the formula in $v$ is regular even at $v=1$.

For 7678545137 the scalar free trace divided by $4V$ counts three quartets per momentum. The four-dimensional radial measure is $u\,du/\pi^2$ after angular integration with $(2\pi)^{-4}$. For fixed small $c>0$,

$$
\frac3{\pi^2}\int_0^c\frac{u\,du}{(u+t)^2}
=\frac3{\pi^2}\left[\log(1+c/t)-\frac c{c+t}\right].
$$

Since $F_t=(a+t)^{-2}$ there, the error is at most $C\int_0^c u^3/(u+t)^3\,du\le Cc$. The complement contributes a bounded term. The proposal's cell error $C/(Nt^3)$ follows from the global derivative bound $C t^{-3}$ in the formula using $v$. It vanishes for either proposed probe regime.

With $\varepsilon=(\log\beta)^3/\beta$ the verified scalar difference bound at $r=2$ costs at most $C[1+\varepsilon/t+q^4/t^2]$ by taking the half step. For shrinking $t$ with $t/\varepsilon\to\infty$ this is bounded. For $t=q^2(\log\beta)^d$, $0<d<1$, the last two terms are $(\log\beta)^{1-d}$ and $(\log\beta)^{-2d}$. Dividing by $\log(1/t)=\log\beta-(2+d)\log\log\beta$ makes the bound tend to zero. This verifies the scalar proposal's order-two coefficient $3/\pi^2$ in mean absolute error for its sea and coefficient laws.

## Local proposal at the older endpoint

For 7679534479 write $s$ for singular value. The unscaled scalar weight has derivative of negative sign with magnitude

$$
\frac{4s(1-s^2)}{[s^2+t(1-s^2)]^3}.
$$

Its integral against the cumulative projection is exact, because integrating from each singular value to one returns the full scalar weight. This includes the zero coordinates. For fixed $|z|_1\le D_*$ and $q\le m\le m_0$ the interval through $q$ costs $Cq^4/m^4\le C$ by local spectral law (1) at $q$ and §4. Above a fixed small $s_0\ge m_0$ the cost is bounded by the dimension and weight at $s_0$.

On the middle interval the derivative magnitude times $s^4$ is bounded by $4/s$. The four terms in the projection estimate of local spectral law (1), integrated with $ds/s$, cost at most

$$
2+3(q\sqrt\beta)^{-1/3}+s_0^2/2+(Nq)^{-1}.
$$

The leading projection uses $\Phi(sz)$ with $\Phi(0)=1/(2\pi^2)$ and $|\Phi(sz)-\Phi(0)|\le C_{D_*} s^2$ by symmetry of the ball. The ratio of the derivative magnitude to $4s/(s^2+t)^3$ is $(1-s^2)(1-ts^2/(s^2+t))^{-3}$, within $Cs^2$ of one. Extending the model down to zero costs at most $C(q/m)^6$. With $x=s^2+t$ one obtains

$$
\int_0^{s_0}\frac{s^5\,ds}{(s^2+t)^3}
=\frac12\left[\log x+\frac{2t}x-\frac{t^2}{2x^2}\right]_{t}^{s_0^2+t}
=\log(1/m)+O_{s_0}(1).
$$

Multiplication by $4\Phi(0)$ gives $2/\pi^2$. The exponentially small exception from local spectral law §5 absorbs $Cq^{-4}$ under each original law, including the terminal top in its own normalization. This verifies the proposed bounded local subtraction at $m=q$.

## Combined periodic residual and heat term

On the small ball the decisive cancellation is

$$
F_t-(u+t)^{-2}
=-\frac{(a-u)(a+u+2t)}{(a+t)^2(u+t)^2}.
$$

It is bounded by $Cu^2/(u+t)^3$, and its $t$ derivative by $Cu^2/(u+t)^4$ by differencing the inverse cubes. Its momentum derivative is

$$
-\frac{2\nabla(a-u)}{(a+t)^3}
+2\nabla u\big[(u+t)^{-3}-(a+t)^{-3}\big].
$$

At $t=0$ these bounds give $C|p|^{-2}$ for the difference and $C|p|^{-3}$ for its gradient. The omitted short heat integral $\int_0^1s e^{-s(u+t)}ds$ and its first derivatives are bounded. Every noncentral reciprocal translate of $M_t$ has Gaussian decay in the translate label, also after one derivative. Thus the **combined** zero-mass integrand of $B$ in (1) is integrable with integrable first derivatives. The inner boundary from a ball of radius $\delta$ costs $C\delta^3\delta^{-2}$. Opposite cube faces cancel for integer $z$. Integrating by parts in a largest displacement component yields $|B(z)|\le C/(1+|z|)$.

For the mass change use $C/u$ below $t$ and $Ct/u^2$ above $t$ on the small ball. Including the regular terms the cost is bounded by

$$
C\left[t+\int_0^{\min(c,t)}du+
t\int_{\min(c,t)}^c\frac{du}u\right]\le C' t\log(2/t).
$$

For $t>0$ unfold the periodic heat sum at integer $z$. The absolute integral is finite. Each normalized Gaussian coordinate gives $(\pi s)^{-1/2}\exp(-z_i^2/s)$, so the four-dimensional transform of the heat integral is

$$
\frac1{\pi^2}\int_1^\infty e^{-t s-|z|^2/s}\frac{ds}s .
$$

The lattice correction $B(z)$ uses no $N$, $\beta$ or probe. As a check on the split, changing the lower heat time from one to any fixed $b>0$ adds $\pi^{-2}\int_1^b e^{-|z|^2/s}\,ds/s$ to $B(z)$ and subtracts the same integral with the factor $e^{-ts}$ from the heat term. Their sum changes by at most $t|b-1|/\pi^2$. Thus the extracted finite part is independent of this auxiliary choice too.

## Thermal grid and all centered displacements

The gradient bound $|\nabla F_t|\le C(m+|p|)^{-5}$ follows from $|\nabla a|\le C|p|$ near zero and regularity elsewhere. For $Nm\ge1$ the variation of periodic distance within a grid cube is at most $4\pi/N\le4\pi m$. Its upper gradient envelope is comparable throughout that cube. Replacing by thermal center samples in $L^1$ costs at most

$$
\frac C N\int_0^\infty\frac{\rho^3\,d\rho}{(m+\rho)^5}
=\frac C{4Nm}.
$$

For centered $z$ let $S$ be the product of four sinc factors in §3 and $\widehat F_t(z)$ the continuum cube coefficient. Integrating each cell, including those cut by the periodic face, gives $|S G_{2,m}(z)-\widehat F_t(z)|\le C/(Nm)$. The temporal half step shifts only the centers. Now $S\ge(2/\pi)^4$ and $|1-S|\le C|z|/N$. For $z\ne0$, $|\widehat F_t(z)|\le C/(m|z|)$ by integration by parts using the same gradient integral. Hence

$$
|G_{2,m}(z)-\widehat F_t(z)|
\le S^{-1}\big[C/(Nm)+|1-S|\,|\widehat F_t(z)|\big]
\le C'/(Nm).
$$

At zero $S=1$. Repeated grid (1) has scaling four and $\lambda=m/\sqrt2$. The scalar error acquires a factor twelve in the block trace norm, since $\eta P$ is unitary. This proves (2) pointwise on the common event and in expectation with the displacement supremum inside, for every sea mass in $[0,1]$, original coefficient law through $j_{\rm f}(1/2)$ and the massless terminal top. The operator-norm spectator claim follows by trace duality.

## Finite part, Bessel kernel and the scope amendment

At $z=0$ the heat integral without its prefactor equals

$$
\int_t^\infty e^{-s}\frac{ds}s
=-\gamma-\log t-\int_0^t(e^{-s}-1)\frac{ds}s .
$$

The final term has modulus at most $t$. For $w=|z|^2$ the difference from the zero-displacement integral, minus $\int_0^1(e^{-wv}-1)\,dv/v$, equals

$$
\int_1^\infty(1-e^{-ts})(1-e^{-w/s})\frac{ds}s
\le w\left[t\int_1^{1/t}\frac{ds}s+\int_{1/t}^\infty\frac{ds}{s^2}\right]
=w t[1+\log(1/t)] .
$$

This proves (3) with the indicated sign. For fixed $|z|\le D_*$ the error vanishes when $m\to0$ and $m/u_0\to\infty$, including $m=q$. For $u_0\le m\le1$ the remainder after subtracting the scalar logarithm is uniformly bounded on that fixed set.

At nonzero $z$ the full positive-time integral equals $2K_0(2m|z|)$ by the substitution $s\mapsto t s$ in the heat integral. The extra short piece is bounded by $\int_w^\infty e^{-v}\,dv/v\le e^{-w}/w$. After restoring $\pi^{-2}$ the extra comparison error including $B(z)$ is at most $C/|z|$.

The first submission's phrase “in the norm of (2)” could suggest a full-torus logarithmic subtraction. Take $m=q$ and a centered displacement of length $N/2$ along one axis. Then $m|z|\to\infty$. The Bessel integral tends to zero by dominated convergence, using the integrable majorant $e^{-s-1/s}/s$ eventually. Also $B(z)\to0$, and the error in (2) tends to zero. Thus the mean block trace norm of the repeated inverse tends to zero there, while that of $\eta P(2/\pi^2)\log(1/m)$ equals $(24/\pi^2)\log(1/m)\to\infty$. The reverse triangle inequality rules out the unrestricted reading. The clarification explicitly restricts the supremum for this logarithmic subtraction and resolves the issue.

## Scalar finite term and smaller probes

At zero displacement $P=1$, $\eta=1$ and tracing with the factor $1/(4V)$ multiplies the scalar comparator by three. For $R_2$ this gives

$$
\frac3{\pi^2}\log(1/m^2)+3B(0)-\frac{3\gamma}{\pi^2}
$$

with the error in (2). To test the small-probe condition let $L=\log(1/m)\to\infty$. If $(u_0/m)^4=o(L)$ then eventually $4L\le4\log(1/u_0)+\log L$. Since $\log L\le L$, one has $m\ge u_0^{4/3}$ eventually, hence $Nm\to\infty$. Also $(u_0/m)^{1/3}=o(L^{1/12})$. Dividing by $\log(1/m^2)=2L$ now sends every error to zero. For $t/\varepsilon\to\infty$ the fourth power is bounded eventually by $(\log\beta)^{-4}$. For $t=q^2(\log\beta)^d$ it equals $(\log\beta)^{-2-2d}$. Both scalar regimes follow. The relative limit alone does not imply a vanishing absolute remainder below $u_0$. The zero-probe physical source integral and the terminal-to-vacuum ratio remain outside this result.

## Reproduction

Bash from the repository root, Python 3.13.2. The last run uses SymPy 1.14.0.

```sh
set -eo pipefail
rev=bd25b3886686281551e401df35f2c2ff13070d0c
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff --name-status "$rev^^" "$rev^"
git diff --numstat "$rev^" "$rev"
for commit in "$rev^" "$rev"
do
  for f in overlap_logarithmic_finite_part_dec13.md check_overlap_logarithmic_finite_part_dec13.py
  do
    git rev-parse "$commit:$sub/$f"
    git show "$commit:$sub/$f" | shasum -a 256
  done
  git show "$commit:$sub/check_overlap_logarithmic_finite_part_dec13.py" | python3 -I -B -
done
```

```text
bd25b3886686281551e401df35f2c2ff13070d0c c67190444926bd9426675e92791d94a480a8caaa 6f68cb3a349ada4106882aa5bf438e59a000e9ab
6f68cb3a349ada4106882aa5bf438e59a000e9ab 7bfa6b3c756f0c46a6afdfbc44f1e7fec779b4ff b74843d63990cab79ade6469b438f527a60b6926
A	n1/research/overlap_adjoint_20261205/check_overlap_logarithmic_finite_part_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_logarithmic_finite_part_dec13.md
2	1	n1/research/overlap_adjoint_20261205/overlap_logarithmic_finite_part_dec13.md
9b5d1d192a124de66674ec26a5252a66e6248df3
78c55539c73bb5b407ed65ce79a7ec50ff6a60f6c1389ec2298f2b082f727a72  -
7a3e8578d4dcb3cd34448f939eeb117795b09efb
761daebbdad7bdee82793d0f259cd36051c1433a7a854ac59b907699906ea272  -
Overlap logarithmic finite part: 20874 exact checks passed
4ad3e86fccb716f56769eb9e0758be0626cf0be3
0cfb08dd0f6d0754cbdd201d44d4c3178037a912236c1db6f941d26356b6f81d  -
7a3e8578d4dcb3cd34448f939eeb117795b09efb
761daebbdad7bdee82793d0f259cd36051c1433a7a854ac59b907699906ea272  -
Overlap logarithmic finite part: 20874 exact checks passed
```

The first independent test expands the exact free symbol on 624 nonzero rays and verifies the sinc numerator by wrapping cell primitives at the periodic face for spatial and thermal centers. The phase uses the exact relation $X^N=-1$.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product,combinations
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
# Series in h**2 through degree two, p=h*d.
def add(*rows):
    return tuple(map(sum,zip(*rows)))
def mul(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(3))
def div(a,b):
    q=[]
    for j in range(3):
        q.append((a[j]-sum(q[i]*b[j-i] for i in range(j)))/b[0])
    return tuple(q)
for d in product(range(5),repeat=4):
    if not any(d):
        continue
    z=add((-1,0,0),*((0,Q(x*x,2),-Q(x**4,24)) for x in d))
    D=add(mul(z,z),*((0,x*x,-Q(x**4,3)) for x in d))
    root=(Q(1),D[1]/2,(D[2]-(D[1]/2)**2)/2)
    ck('gap',mul(root,root)==D and D[1]==0)
    a=div(add(root,z),add(root,tuple(-x for x in z)))
    pair=sum(x*x*y*y for x,y in combinations(d,2))
    ck('odds',a==(0,Q(sum(x*x for x in d),4),
                    Q(sum(x**4 for x in d),24)+Q(pair,4)))
# Cell primitives in units of 1/(2*pi*i*z), X=exp(i*pi/n).
def unit(j):
    k,l=divmod(j,n)
    return l,(-1 if k%2 else 1)
def apply(w,j,a):
    k,b=unit(j)
    w[k]+=a*b
for n,e in product((32,96,288),(0,1)):
    for z in range(-n//2,n//2+1):
        direct=[0]*n
        center=[0]*n
        length=0
        for j in range(-n//2,n//2):
            k=2*j+e
            b=(3*j*j+7*j+1)%37
            cells=[(k-1,k+1)] if k>-n else [(n-1,n),(-n,-n+1)]
            for l,r in cells:
                apply(direct,r*z,b)
                apply(direct,l*z,-b)
                length+=r-l
            apply(center,k*z+z,b)
            apply(center,k*z-z,-b)
            if z==0:
                ck('seam',unit(k*n)==(0,(-1)**e))
        if z==0:
            ck('volume',length==2*n)
        else:
            ck('sinc',direct==center and unit(z)!=unit(-z))
print(dict(c),sum(c.values()))
PY
```

```text
{'gap': 624, 'odds': 624, 'sinc': 832, 'seam': 832, 'volume': 6} 2918
```

The second checks the radial and heat identities, derivatives, constants and the transformed Bessel equation symbolically. The Gaussian normalization uses evenness separately in each coordinate.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import (symbols,pi,exp,log,diff,simplify,integrate,
                   oo,limit,expint,EulerGamma,Rational as Q)
c=Counter()
def ck(k,a,b):
    assert simplify(a-b)==0,(k,a,b)
    c[k]+=1
t,u,s,w,z,x=symbols('t u s w z x',positive=True)
ck('radial',diff(log(1+u/t)-u/(u+t),u),u/(u+t)**2)
ck('grid_L1',integrate(x**3/(1+x)**5,(x,0,oo)),Q(1,4))
ck('normal',integrate(exp(-s*x*x/4),(x,0,oo))**4/pi**4,
   1/(pi**2*s**2))
a=exp(-z*z/s)/(pi**2*s**2)
ck('heat',4*diff(a,s),diff(a,z,2)+3*diff(a,z)/z)
f=exp(-s*t-w/s)/s
ck('Bessel',t*diff(f,t,2)+diff(f,t)-w*f,-diff(s*s*f,s))
ck('rescale',f.subs(s,x/t)/t,exp(-x-t*w/x)/x)
ck('zero',limit(expint(1,t)+log(t),t,0,dir='+'),-EulerGamma)
ck('constant',diff(-EulerGamma-log(w)-expint(1,w),w),(exp(-w)-1)/w)
ck('split',integrate(t/s,(s,1,1/t))+integrate(1/s**2,(s,1/t,oo)),
   t*(1-log(t)))
ck('switch',limit((1-exp(-s*t))*exp(-w/s)/s,t,0,dir='+'),0)
ck('short',f.subs(s,w/x)*w/x**2,exp(-x-t*w/x)/x)
G=(log(s*s+t)+2*t/(s*s+t)-t*t/(2*(s*s+t)**2))/2
ck('local',diff(G,s),s**5/(s*s+t)**3)
ck('local_log',limit(G-G.subs(s,0)+log(t)/2,t,0,dir='+'),log(s)-Q(3,4))
ck('scalar_log',limit(log(1+u/t)-u/(u+t)+log(t),t,0,dir='+'),log(u)-1)
print(dict(c),sum(c.values()))
PY
```

```text
{'radial': 1, 'grid_L1': 1, 'normal': 1, 'heat': 1, 'Bessel': 1, 'rescale': 1, 'zero': 1, 'constant': 1, 'split': 1, 'switch': 1, 'short': 1, 'local': 1, 'local_log': 1, 'scalar_log': 1} 14
```

The independent runs give 2,932 checks. Counting the unchanged submitted checker once gives 23,806. These finite calculations supplement the analytic proof. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
