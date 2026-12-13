# Independent technical review of repeated inverses on the thermal grid

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** The bound (1) is uniform in the order. The scalar bound (4) has order-dependent constants. I previously wrote the geometric transport note, contributed the entropy suggestion credited in two-sided counts §3 and the loss observation credited in local spectral law §3, and reviewed rectangle moments and axis averages. Here I check the new repeated-power arguments, including the two proposal steps identified below.

## Immutable inputs and attribution

| Revision | Commit | Tree |
|---|---|---|
| Scalar proposal | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Local proposal | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `f0369a96e10be5c44872a182e86d656ab51efe74` | `1404daab84d9d1be9204cf82ff2df8e91dfb89ec` |
| Repeated grid | `9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5` | `4c57bb98ed80bb5fee73114bd6b4045d3c49df3a` |

Only the first two files were added at the reviewed commit. The four direct references and eight supporting files agree with its parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_repeated_grid_dec13.md` | `72420379ee90bc858577f7dc324f4e67d392bc9e` | `1632c2a824307e47c5973bce654eb3ac4799f1a6a98ccbae9c0c9ad6068f7fd9` |
| `check_overlap_repeated_grid_dec13.py` | `93895aa74348c78481f401f3bf4a8d8527275c50` | `869d8ffeb32afd3098e92b59ac91430d5623d018ed22af1636f72a1de5a869f8` |
| `overlap_kinetic_spectrum_dec13.md` | `dfae51d569e0885d108758286462073bf21f7a45` | `96e9e95d17fb26f2df0e7ba61e2f8907e4574dae283cc58f5f2feaa213416342` |
| `overlap_axis_averages_dec13.md` | `8710a43e0ea27d8b589bc6c55be3971415e18e8c` | `274a571208b31ccdef6607113efa58da5bb3f08ed93f29fe3314c50f903a4c55` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `overlap_neutral_repeated_marks_dec13.md` | `24844734a573390f5b6d2fae893c6aac1ea18e22` | `4a7c621ee7b0f40b7d01223ceea292389d62eac8e9c0c3b8f974676c9b2fbc3a` |
| `overlap_kinetic_comparison_dec13.md` | `417f44a575b99d9b7207110224651a93f045e8c1` | `e0c8d683807f560a01720d4a82683f4acf05f6dd9a1af928c947034c8ab87691` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `overlap_distinct_quartets_dec13.md` | `b4683fc32c0db5bd7b78b2511f1c6020125dda5c` | `10778065a84e9b43fa1f38a37289ac387866eca026250f476f19b9995e0d663b` |

I compared the live bodies of [7678545137](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7678545137) and [7679534479](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7679534479) with their staged texts. Each staged file adds exactly one LF to the UTF-8 body. The blob column gives the Git hash of those bytes.

| Comment and form | Bytes | Git blob | SHA-256 |
|---|---|---|---|
| 7678545137 body | 7170 | `447effa289d1b8207704aae9e76f619f774ef80c` | `52c066750ca39fff9f718084704e5352ef20bcfca3e2915d748dfe6923823432` |
| 7678545137 staged | 7171 | `9f8e716194773f34bad083eb5321b5dfea90f75b` | `8e100afd7fa0c950889206ecea2abf99e6b2dd8c2f1d5b4c0da9aa8e5d96fb12` |
| 7679534479 body | 7259 | `e50658c760a01896b72be81c60295661ea07f07d` | `58684743ab0f5a2342ca0515b2f79bb9a62d79074b0129b120e3c7115649d054` |
| 7679534479 staged | 7260 | `b6ce15f94895694dc77021ce773130de865488c9` | `8b6936f6136bdb5c61d6bc26b40bd728ad67162c3132ee945b15d9fca694aa45` |

Both proposals credit Li Botao and ChatGPT GPT-6.2. The scalar comment's four named files match at its input after #565. The local comment's two files match at its input after #566. The latter uses the cumulative projections of local spectral law, extending the high-interval argument of distinct quartets to include every singular value. I accept the scalar difference argument of 7678545137 §1 and the Stieltjes step of 7679534479. This review stops at the exact thermal grid for the new comparison. The continuum free limits fall outside this review.

I checked [the donor at lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), full blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, SHA-256 `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2`. The sign of the safe Hermitian kernel $H$ is a self-adjoint involution. Hence $2D-1=\mathrm{chir}\operatorname{sign}H$ is unitary and $D^\dagger D=(D+D^\dagger)/2$. For $D_m=D+m(1-D)$ this gives

$$
B_m=D_m^\dagger D_m=D^\dagger D+m^2(1-D^\dagger D),\qquad 0\le D^\dagger D\le1 .
$$

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, the full thermal adjoint half overlap, smooth collar, positive Majorana exponent, periodic links and spatial spin and antiperiodic time spin. The probe is independent of the sea or other gauge law.

## Full projection integral and the lower spectrum

For integer $r\ge2$, $0<m\le1$ and $\lambda=m/\sqrt r$, the scaled eigenvalue at singular value $s$ is

$$
f(s)=r^2m^{2r-4}\left(\frac{1-s^2}{s^2+m^2(1-s^2)}\right)^r.
$$

The underlying quotient has derivative $-2s/[s^2+m^2(1-s^2)]^2$. This proves the derivative in (2), including both endpoint values by continuity. For the cumulative projection $\Pi_s=\mathbf1_{\{|D|\le s\}}$, the proposal's full Stieltjes integral acts on a singular coordinate $a\in[0,1]$ by

$$
\int_0^1(-f'(s))\mathbf1_{a\le s}\,ds=f(a)-f(1)=f(a).
$$

In particular the contribution is $\lambda^{-4}$ at $a=0$ and zero at $a=1$. Before scaling each zero quartet contributes four copies of $m^{-2r}$. Splitting at the kinetic threshold $t_0$ gives the upper term $f(\max(a,t_0))$ exactly, including $a=t_0$. At the earlier local proposal's scale $q=(\log\beta)/\sqrt\beta$ its unscaled lower interval costs at most $C q^4m^{-2r}$ by local spectral law (1) at $q$ and §4. This is bounded for $r=2$, $m\ge q$. No subtraction of a kernel projection occurs.

For the new comparison use $u_0=\sqrt{\log\beta/\beta}$. On the common event, cumulative ranks through $u_0$ are at most $CVu_0^4$ by kinetic spectrum (1) and the free count. At each centered displacement the sum of the translated block trace norms is at most the full trace norm, by duality against a translated block diagonal contraction. For free blocks the sign $\eta$ and ordered adjoint transport $P$ preserve the norm. Thus the interval through $u_0$ costs at most $C u_0^4[f(0)-f(u_0)]\le C(u_0/\lambda)^4$.

Above $u_0$ through $t_0$, kinetic spectrum (1) costs $C u_0^{1/3}s^{11/3}$ for the mean block error, uniformly over all centered torus displacements with the original tie convention. The integrand after multiplication by $-f'$ is nonnegative. Extend its bound to $[0,1]$ before integrating by parts. For $s=\lambda y\le1$,

$$
f(s)\le\lambda^{-4}(1+y^2/r)^{-r}
\le\lambda^{-4}(1+y^2/2)^{-2}.
$$

Indeed the coefficient of $y^4$ in $(1+y^2/r)^r$ is $(r-1)/(2r)\ge1/4$ and all higher coefficients are nonnegative. The endpoint terms are zero for every fixed positive probe. Consequently

$$
\begin{aligned}
u_0^{1/3}\int_0^1s^{11/3}(-f'(s))\,ds
&=\frac{11}3u_0^{1/3}\int_0^1s^{8/3}f(s)\,ds\\
&\le \frac{11}3 (u_0/\lambda)^{1/3}
\left(\int_0^1 y^{8/3}\,dy+4\int_1^\infty y^{-4/3}\,dy\right)\\
&=\frac{11}3 (u_0/\lambda)^{1/3}\left(\frac3{11}+12\right).
\end{aligned}
$$

## The upper spectrum and uniformity of (1) and (3)

For $s\ge t_0$, $m^2(1-s^2)/(s^2+m^2(1-s^2))\le (1+t_0^2)^{-1}$. Retain $r-2$ such ratios and use the denominator bound $t_0^2$ on every remaining factor. This gives

$$
f(s)\le r^2 t_0^{-4}(1+t_0^2)^{2-r},\qquad
|f'(s)|\le2r^3 t_0^{-6}(1+t_0^2)^{2-r}.
$$

The suprema over integer $r\ge2$ are finite. Hence $\phi(v)=f(\max(|v|,t_0))$ is bounded and Lipschitz uniformly, including its corners. The argument works at $m=1$ as well.

For clarity, kinetic spectrum §3 presents its hop estimate with $u=\sqrt{u_0t}$. The present choice $u=\sqrt{u_0}$ belongs to the full axis averages range $[u_0,1]$. Here is a direct verification at that choice. Write $F$ for the contraction from the direct sum of free spaces, $E=1-FF^\dagger$ and $H_{\rm f}$ for the free Hermitian Wilson kernel on each copy. By the stencil of kinetic comparison §1 the diagonal spin terms cancel in $HF-FH_{\rm f}$. Each hop on copy $y$ has a fixed bounded spin multiplier and common seam sign times $O(x,x')F_y(x')-F_y(x)$. Thus by axis averages (1),

$$
\|HF-FH_{\rm f}\|_{\rm HS}^2\le C V u^2,\qquad
\operatorname{Tr}E\le C V (u_0/u)^2 .
$$

All copies are included once. Gauge weight §1 gives $H^2,H_{\rm f}^2\ge1/2$. For two such eigenvalues $a,b$,

$$
|\operatorname{sign}a-\operatorname{sign}b|\le\sqrt2\,|a-b|.
$$

Indeed opposite signs require $|a-b|\ge\sqrt2$. In the two eigenbases multiply this inequality by the modulus of the corresponding entry of $F$ and sum squares. Since $F$ commutes with chirality, $A=\mathrm{chir}\,D=(\mathrm{chir}+\operatorname{sign}H)/2$ satisfies

$$
\|AF-FA_{\rm f}\|_{\rm HS}^2\le\tfrac12\|HF-FH_{\rm f}\|_{\rm HS}^2 .
$$

Use the same entrywise argument for $\phi$ on $A,A_{\rm f}$. On multiplying the defect by $F^\dagger$ there are at most $12V$ singular values. By $0\le E\le1$,

$$
\begin{aligned}
\|\phi(A)-F\phi(A_{\rm f})F^\dagger\|_1
&\le\sqrt{12V}\|\phi(A)F-F\phi(A_{\rm f})\|_{\rm HS}
   +\|\phi\|_\infty\operatorname{Tr}E\\
&\le C V(\sqrt{u_0}+u_0).
\end{aligned}
$$

For the scalar free coefficient of $\phi(s(p))$, translating the thermal grid by one step in a largest centered coordinate $z_i$ preserves its half-step shift. The change in the symbol is at most $C/N$ by the free Lipschitz bound. For $z\ne0$ the phase gain is $|1-e^{2\pi\mathrm i z_i/N}|\ge4|z_i|/N$. At zero use the supremum. This gives $C/(1+|z|_1)$ for the coefficient. The two frame rows differ from ordered transport in site-mean trace norm by at most $C(u|z|_1+u_0)$, by telescoping the same hop bound, Cauchy–Schwarz with the second row, and $\operatorname{Tr}E/V\le C u_0$. Their product with the Fourier bound costs $C\sqrt{u_0}$ uniformly, absorbed by $(u_0/\lambda)^{1/3}$.

Outside the event each scaled block has operator norm at most $\lambda^{-4}$. The translated mean trace-norm difference, even after the supremum, costs at most $24\lambda^{-4}$. By rectangle moments §1 the expected contribution in each stated law is at most

$$
24\lambda^{-4}\exp(-V\beta^{-1-1/440})\le C(u_0/\lambda)^4 .
$$

This includes sea masses in $[0,1]$, every original coefficient law through $j_{\rm f}(1/2)$ and the massless terminal top in its own normalization. The bound is valid for every positive probe through one, even when its right side grows. The error in (1) vanishes if $r\log\beta/(\beta m^2)\to0$. At $m=q$ this is $r/\log\beta\to0$. For $r=2$ the scaling factor is exactly four and the unscaled error is bounded by $C(\log\beta)^{-1/6}$.

## Scalar proposal and (4)

Put $t=m^2$, $\varepsilon=(\log\beta)^3/\beta$, $e(t)=\varepsilon+q^4/t$ and use the proposal's $R_r(t)=\operatorname{Tr}\mathcal R_r(\sqrt t)/(4V)$. The neutral repeated trace in neutral repeated marks (1) is $4V R_2$, with coefficient $p_{\sqrt t}/4$. A zero quartet contributes $t^{-r}/V$ to $R_r$ and a unit quartet contributes zero.

For $0<t\le1/4$ and $t/2\le s\le3t/2$, $\sqrt s\le\sqrt{3/8}<3/4$, $1-s\ge5/8$ and $e(s)\le2e(t)$. The formula for $B_m$ gives

$$
R_1(s)=\frac{\operatorname{Tr} B_{\sqrt s}^{-1}/(4V)-3}{1-s}.
$$

Two-sided counts (1) therefore gives the required $C e(t)$ absolute error on its common event and in mean under every stated sea or coefficient law.

For fixed $r\ge2$, $k=r-1$, $0<\delta\le t/(2k)$ and quartet data $a=v_i$, $b=1-v_i$, the normalized forward difference of $b/(a+sb)$ is

$$
\frac{(-1)^k}{k!\delta^k}\Delta_\delta^k\frac b{a+s b}
=\prod_{j=0}^{k}\frac b{a+(s+j\delta)b}.
$$

The induction step subtracts neighboring products with the same middle factors. The outer difference contributes $(k+1)\delta b$ to the numerator before normalization. All denominators are positive, including at $a=0$ or $b=0$. Each factor decreases in $s$ or is constant. Thus the two differences starting at $t$ and $t-k\delta$ bracket $R_r(t)$ from below and above after the quartet sum.

The free count also holds below $u_0$. On the principal cube free anchor §1 gives $s(p)^2\ge1/2$ if $-1+\sum_{\mu\ {\rm axes}}(1-\cos p_\mu)\ge0$. Otherwise the denominator of the fraction in the free square is at least one, so

$$
s(p)^2\ge\frac12\sum_{\mu\ {\rm axes}}(1-\cos p_\mu)\ge |p|^2/\pi^2.
$$

Since $|p|\le2\pi$, globally $s(p)\ge |p|/(2\sqrt2\pi)$. The shifted thermal grid has $|p|\ge\pi/N$. Below the resulting gap the count is zero. Above it the cube count $C(1+Nu)^4$ through singular value $u$ is at most $C'Vu^4$, also after the three quartets per momentum.

Consequently the contribution to $R_{r+1,\rm f}(s)$ from below $\sqrt t$ is at most $C t^2(2/t)^{r+1}$. Each doubled band from $u=2^j\sqrt t$ costs $C u^{2-2r}$. These sum to $C_r t^{1-r}$. Using $R'_{r,\rm f}=-r R_{r+1,\rm f}$ the free bracket endpoints differ from $R_{r,\rm f}(t)$ by at most $C_r\delta t^{1-r}$. Each normalized difference error costs at most $C e(t)2^k/(k!\delta^k)$ by the binomial triangle inequality. Add both errors before taking expectations. Multiplication by $t^{r-2}$ gives exactly

$$
t^{r-2}\mathbb E|R_r(t)-R_{r,\rm f}(t)|
\le C_r\left[\frac\delta t+\frac{e(t)}t\left(\frac t\delta\right)^{r-1}\right].
$$

The same calculation is pointwise on the older event. The balanced choice $\delta/t=(e(t)/t)^{1/r}$ is allowed when $e(t)/t\le(2k)^{-r}$, including equality. Otherwise $1/(2k)$ gives $C'_r(1+e(t)/t)$. At zero displacement taking the trace in (1) instead bounds this left side by $C r^{-2}[(u_0/\lambda)^{1/3}+(u_0/\lambda)^4]$ including the terminal law. No gauge probability is differentiated. Neither comparison controls the zero-probe limit at fixed cutoff or the additional singular source weight in the fourth response.

## Reproduction

Bash from the repository root, Python 3.13.2. The last run uses SymPy 1.14.0.

```sh
set -eo pipefail
rev=9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git rev-list --ancestry-path --parents "$base..$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_repeated_grid_dec13.md check_overlap_repeated_grid_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_repeated_grid_dec13.py" | python3 -I -B -
```

```text
9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5 f0369a96e10be5c44872a182e86d656ab51efe74
f0369a96e10be5c44872a182e86d656ab51efe74 1d48e88d4e139c1aa8dfb985153367a05aa2e431
1d48e88d4e139c1aa8dfb985153367a05aa2e431 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd 4ae2ffbfb68773161bde2ef23ecf7c3062090826
4ae2ffbfb68773161bde2ef23ecf7c3062090826 4bad2d64ec7c281518b6a2f71ac36542a392dacb
9ea1717f91c8a9520ecd4946ca0a7a27ff977dd5 4c57bb98ed80bb5fee73114bd6b4045d3c49df3a f0369a96e10be5c44872a182e86d656ab51efe74
A	n1/research/overlap_adjoint_20261205/check_overlap_repeated_grid_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_repeated_grid_dec13.md
72420379ee90bc858577f7dc324f4e67d392bc9e
1632c2a824307e47c5973bce654eb3ac4799f1a6a98ccbae9c0c9ad6068f7fd9  -
93895aa74348c78481f401f3bf4a8d8527275c50
869d8ffeb32afd3098e92b59ac91430d5623d018ed22af1636f72a1de5a869f8  -
Overlap repeated grid: 12018 exact checks passed
```

The first independent test computes differences recursively from inverse traces on arrays of six quartets at volume two. It checks mixtures using expected absolute error at each sample point. The phase calculation uses arbitrary rational data and the exact identity $X^N=-1$ for the temporal half step.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb,factorial
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
fields=[[Q(a,10) for a in row] for row in
        [(0,0,1,3,7,10),(0,1,1,4,4,4),(4,6,8,9,10,10)]]
free=[Q(i,7) for i in range(1,7)]
def R(v,s,r):
    return sum(((1-x)/(x+s*(1-x)))**r for x in v)/2
def B(v,s):
    return sum(1/(x+s*(1-x)) for x in v)/2
for r,t in product((2,3,5,8,15,25),(Q(1,4),Q(1,81),Q(1,2**40))):
    k=r-1
    h=t/(2*k)
    points=[t+(j-k)*h for j in range(2*k+1)]
    def diff(v):
        a=[(B(v,s)-3)/(1-s) for s in points]
        for j in range(1,k+1):
            a=[(x-y)/(j*h) for x,y in zip(a,a[1:])]
        return a[-1],a[0]
    lo,hi=diff(free)
    shift=k*h*r*R(free,t/2,r+1)
    ref=R(free,t,r)
    ck('free',ref-shift<=lo<=ref<=hi<=ref+shift)
    err=[]
    for v in fields:
        x,y=diff(v)
        ck('ordered',x<=R(v,t,r)<=y)
        e=max(abs(R(v,s,1)-R(free,s,1)) for s in points)
        cost=e*2**k/(factorial(k)*h**k)
        ck('transfer',max(abs(x-lo),abs(y-hi))<=cost)
        err.append(abs(R(v,t,r)-ref))
    weights=(Q(1,12),Q(1,4),Q(2,3))
    def avg(a):
        return sum(x*y for x,y in zip(weights,a))
    e=max(avg(abs(R(v,s,1)-R(free,s,1)) for v in fields) for s in points)
    ck('mixture',avg(err)<=shift+2*e*2**k/(factorial(k)*h**k))
for r in (2,3,8,32,121,1024):
    ck('coefficient',4*comb(r,2)>=r*r)
    for y in (Q(0),Q(2,5),Q(1),Q(9),Q(2**20)):
        ck('uniform',(1+y*y/r)**r>=(1+y*y/2)**2)
# Half-step phases in the quotient by X**n+1.
for n in (4,8,16,32):
    def multiply(X,j):
        out=[0]*n
        for i,a in enumerate(X):
            k,l=divmod(i+j,n)
            out[l]=(-1 if k%2 else 1)*a
        return out
    def fourier(a,z):
        X=[0]*n
        for i,b in enumerate(a):
            k,l=divmod((2*i+1)*z,n)
            X[l]+=(-1 if k%2 else 1)*b
        return X
    a=[Q(i+1,2*n-i)**2 for i in range(n)]
    b=a[1:]+a[:1]
    for z in range(-n//2,n//2+1):
        X=fourier(a,z)
        ck('half_step',fourier(b,z)==multiply(X,-2*z))
        ck('seam',fourier(a,z+n)==[-x for x in X])
print(dict(c),sum(c.values()))
PY
```

```text
{'free': 18, 'ordered': 54, 'transfer': 54, 'mixture': 18, 'coefficient': 6, 'uniform': 30, 'half_step': 64, 'seam': 64} 308
```

The second test uses rational self-adjoint involutions, a rectangular contraction commuting with chirality, repeated singular values and cuts at eigenvalues. The two-dimensional blocks test the spectral calculation. They do not model a sampled gauge field.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from sympy import Matrix,eye,diag,kronecker_product,Rational as Q
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
def hs(x):
    return sum(v*v for v in x)
def blocks(labels):
    S=[]
    for a,b in labels:
        ck('unit',a*a+b*b==1)
        S.append(Matrix([[2*a*a-1,2*a*b],[2*a*b,1-2*a*a]]))
    sign=diag(*S)
    H=diag(*[(Q(3,4)+i)*z for i,z in enumerate(S)])
    chir=kronecker_product(eye(len(S)),diag(1,-1))
    A=(chir+sign)/2
    ck('sign',sign**2==eye(A.rows))
    ck('square',A**2==diag(*[a*a*eye(2) for a,b in labels]))
    return H,sign,A
p=(Q(3,5),Q(4,5))
q=(Q(5,13),Q(12,13))
left=[(0,1),q,p,p,(1,0)]
right=[q,p[::-1],q[::-1],p,q,p[::-1]]
H,S,A=blocks(left)
K,T,B=blocks(right)
v=Matrix([1,2,3,4,5,6])
U=eye(6)-2*v*v.T/v.dot(v)
F=kronecker_product(diag(1,Q(3,5),Q(4,5),0,1)*U[:5,:],eye(2))
E=eye(10)-F*F.T
ck('loss',E==kronecker_product(diag(0,Q(16,25),Q(9,25),1,0),eye(2)))
ck('hop',0<4*hs(A*F-F*B)==hs(S*F-F*T)<=2*hs(H*F-F*K))
for t,r in product((Q(1),Q(1,7),Q(1,2**40)),(2,3,7,29)):
    def f(s):
        return r*r*t**(r-2)*((1-s*s)/(s*s+t*(1-s*s)))**r
    for cut in (q[0],p[0],Q(1,2)):
        def matrix(labels,g):
            return diag(*[g(a)*eye(2) for a,b in labels])
        def test(labels):
            high=matrix(labels,lambda a:f(max(a,cut)))
            full=high
            ends=sorted({0,cut}|{a for a,b in labels if a<cut})
            for x,y in zip(ends,ends[1:]):
                full=full+(f(x)-f(y))*matrix(labels,lambda a:int(bool(a<=x)))
            ck('Stieltjes',full==matrix(labels,f))
            return high
        X,Y=map(test,(left,right))
        lip=2*r**3*cut**(-6)*(1+cut**2)**(2-r)
        ck('intertwine',hs(X*F-F*Y)<=lip**2*hs(A*F-F*B))
        ck('reconstruct',X-F*Y*F.T==(X*F-F*Y)*F.T+X*E)
        ck('loss_cost',hs(X*E)<=f(cut)**2*E.trace())
print(dict(c),sum(c.values()))
PY
```

```text
{'unit': 11, 'sign': 2, 'square': 2, 'loss': 1, 'hop': 1, 'Stieltjes': 72, 'intertwine': 36, 'reconstruct': 36, 'loss_cost': 36} 197
```

The independent runs give 505 checks, for 12,523 including the submitted checker. The finite calculations supplement the uniform estimates above. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
