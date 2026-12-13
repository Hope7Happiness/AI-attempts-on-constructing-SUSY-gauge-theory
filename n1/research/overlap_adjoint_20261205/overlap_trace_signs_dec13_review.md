# Independent technical review of the trace bound for gauge-dependent subspaces

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1) and (2) with the cited centered-product input.** No blocking, major or minor issue remains at the reviewed commit. The earlier checker choice $C_2=64$ with $C_1=4$ fails at the fourth radius. The committed choice $96$ works at every radius. The proof requires only a finite absolute constant.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `d835acd92f2a99c03047687a6575687e7d0065c0` | `2441cdcfff1e82c0cc10da17c2843f706a783c5b` |
| Sole direct parent | `19d1ce3a06297a6b099c38316f2b445058e122bc` | `18845cb97fbaef9991e8d8237a87ed53774a4e92` |
| Trace signs | `fe0edd3f22da41079474439bf592cbc0f03a870e` | `1486f150654486c5eee606032325911c18886511` |

The input main is an ancestor. The sole parent differs from the reviewed tree by precisely the first two added files below. All other listed blobs agree at all three revisions. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_trace_signs_dec13.md` | `1e03771a36a76d845320f71224e99c9e764d6a64` | `6204528fff727d7f21b7a9bdd8bc309f12d01c82caa91136a8234e03533343ce` |
| `check_overlap_trace_signs_dec13.py` | `8195ed15b53248a1405cd980cc0557f04c4a2c0c` | `d670cc6de71061fbea65ad26db057aa07d43122cd07f610a4bfc7b9bae6018f8` |
| `overlap_sign_variance_dec13.md` | `e6f834fd697e2ae401ebe5343cc22cca387a9234` | `a89480f6a8f857af4ff2d79655f45b44d0f69cdc229f8f9618aeef6269874cb8` |
| `check_overlap_sign_variance_dec13.py` | `07a67e2107b304942d1216ba26a15b01cbaacbb9` | `37144074a1c734202b183e4152bd75e1ce2d32b6219c5d77df40603adc3c565a` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `check_overlap_coefficient_laws_dec13.py` | `e8940130eb5904e2a52df430dcd64de81ea8a48d` | `5029f0502ef77cfb3f9c8d21984aa300e75b72110f108933bf7482ede36160da` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `check_overlap_translated_frames_dec13.py` | `bb9cf8a19ac0ba5c6740c9ad66c2c436e4398156` | `38d0fddd5bb26dc84c9949d6cd40bf7d5c127cc22af29cda39f472f04b0b61e8` |
| `many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` | `2da43ed45a42fae8202c439ae4babbb7ef711bc93cb30d63cfb63871d3a7664f` |
| `check_many_line_cancellation_dec12.py` | `d79344d4aadc505acc677dff4aa7d0fc429ea0ab` | `4daedef21bbedfbc988915d016db16e8f7e056084070ba1de74e847dd75e96a4` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` | `b4adecd40c42ff93936b2cf83eb5a8cf2dd64791d07043701588ccc318872145` |
| `check_full_terminal_haar_dec12.py` | `e87c7176620a1dc06c89a4bc783ad63df8abd37c` | `e3e08db31132bf22caa26ed11002688f1403f45b87ad4e03270bcde8a3b83e4b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` | `af304604c0ae723fc9bbd39eea9d8d38bef52a9d4f8b3978ecc51389c72526c4` |

Both direct citations match their stated blob IDs. I used the other files to check the hypotheses, law normalizations and relevant prior diagnostics.

## 1. Laws and conditioning

Keep the original adjoint half overlap $D$, positive Majorana exponent, periodic gauge and spatial spin fields, antiperiodic time spin and original gauge collar. For $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, $s=\beta^{-221/220}$ and $\eta=\beta s$, use the following densities against the original gauge measure $d\mu_\beta$ for sufficiently large $N$.

* For $0\le m\le1$, $D_m=D+m(1-D)$, $p(m1)=\operatorname{Pf}(C D_m)$ with the original charge conjugation $C$, and $Z_m=\int p(m1)d\mu_\beta$, the density is $p(m1)/Z_m$.
* The coefficient density is $p_{2j}/P_{2j}$, the ratio of the coefficients of $m^{2j}$ in $p(m1)$ and $Z_m$. The integer $j$ runs from $0$ through the free expected quartet count $j_{\rm f}(1/2)$ of the coefficient proof. Its (1) provides the normalization and (7) supplies the centered-product estimate.
* The density for the fixed-origin massless terminal top $T_b$, $b=N/32$, is $T_b/\int T_b\,d\mu_\beta$. With $r=12\cdot32^4$ original terminal coordinates, §3 of `massless_terminal_transport_dec12.md` gives

$$
 T_b\ge ((1-b^{-1})/2)^{r/2}p_0,\qquad
 \frac{Z_0}{\int T_b\,d\mu_\beta}\le 3^{r/2}\qquad (b\ge3).
$$

The fixed factor is absorbed into $\exp(CVs)$ in the many-line bound. This use requires no upper bound on the top integral divided by $Z_0$.

For $M\le Vs$ words $W_j$ of the stipulated type, each has $L\ge C\beta$ distinct selected positive links used once. All selected sets are disjoint, no two selected links share a plaquette and every other factor depends only on the exterior $\mathcal F$ of unselected links. The real $G_j(W_j,\mathcal F)$ have modulus at most one and are centered in Haar measure on their own word. They may be correlated under each of the three laws. For a nonempty subset $S$ of words the unused selected links can join the exterior. The product test with any exterior multiplier $f$ of modulus at most one retains separate Haar centering, so the cited inputs yield

$$
 \left|\mathbb E f(\mathcal F)\prod_{j\in S}G_j\right|
 \le e^{CVs-c|S|L/\beta}.
$$

Here $c,C$ in bounds are positive constants. For $M=0$ the conclusion is immediate. Otherwise $k_0=\lceil A V\eta/L\rceil\ge1$ for the prescribed sufficiently large fixed $A$.

## 2. Gaussian rotation and fair signs

Fix $\mathcal F$. The Hermitian $A_j$ are then fixed and their trace norms are at most deterministic $c_j$. For $0\le F\le1$ and $\operatorname{Tr}F\le K$, $K\ge1$, cyclicity and trace norm duality give

$$
 \overline{a_j(F)}=\operatorname{Tr}(A_j F)=\operatorname{Tr}(F A_j)=a_j(F),
 \qquad |a_j(F)|\le c_j,\qquad
 \|F\|_{\rm HS}^2=\operatorname{Tr}(F^2)\le K .
$$

The Hilbert–Schmidt norm squared is the sum of squared singular values. In particular $\|A_j\|_{\rm HS}\le c_j$. On the compact set of these contractions restricted by $\|a(F)\|\le v$ in Euclidean norm, zero remains feasible. The support function $f_v(x)=\sup_F x\cdot a(F)$ is convex, positively homogeneous and $v$-Lipschitz. For independent standard real Gaussian coordinates $g_j$, trace Cauchy–Schwarz followed by their covariance gives

$$
 (\mathbb E_g f_v(g))^2
 \le K\mathbb E_g\left\|\sum_{j\ {\rm words}}g_j A_j\right\|_{\rm HS}^2
 =K\sum_{j\ {\rm words}}\operatorname{Tr}(A_j^2)
 \le K\sum_{j\ {\rm words}}c_j^2 .
$$

No commutation assumption occurs. For an independent copy $g'$ the arc $g'\cos t+g\sin t$ and its derivative $g\cos t-g'\sin t$ have identity marginal covariances and zero cross covariance. Joint Gaussianity gives independence. For a smooth $v$-Lipschitz $f$, Jensen in $g'$ and the uniform measure on $[0,\pi/2]$, then conditional integration in the derivative, give

$$
 \mathbb E_g e^{\lambda(f(g)-\mathbb E_g f(g))}
 \le \frac2\pi\int_0^{\pi/2}
 \mathbb E_{g,g'}\exp\left(
 \frac{\pi^2\lambda^2}{8}
 \|\nabla f(g'\cos t+g\sin t)\|^2\right)dt
 \le e^{\pi^2\lambda^2v^2/8}.
$$

Gaussian convolution by noise of standard deviation $\delta$ preserves the Lipschitz bound and changes $f_v$ uniformly by at most $\delta v\mathbb E\|g\|$. This tends to zero at every fixed number of words. For the coordinate signs $\epsilon$ of $g$,

$$
 \mathbb E[g\mid\epsilon]=\sqrt{2/\pi}\,\epsilon,\qquad
 \mathbb E_{\rm fair}e^{\lambda\sqrt{2/\pi}f_v(\epsilon)}
 \le\mathbb E_g e^{\lambda f_v(g)}\quad(\lambda>0)
$$

by convexity and homogeneity. For $v>0$ and $\sqrt{2/\pi}\,z>\sqrt{K\sum_{j\ {\rm words}}c_j^2}$, exponential Markov optimization gives

$$
 \Pr_{\rm fair}(f_v(\epsilon)>z)
 \le\exp\left(-\frac{2}{\pi^2v^2}
 \left[\sqrt{2/\pi}\,z-\sqrt{K\sum_{j\ {\rm words}}c_j^2}\right]^2\right).
$$

Since $4\sqrt{2/\pi}\ge\max(1,\pi/\sqrt2)$ by $\pi<4$, (2) holds with $C_1=4$. At $v=0$ the support function vanishes. Replacing every $A_j$ by $-A_j$ proves the other sign.

## 3. Unbounded sequence of radii

For $u\ge1$ and fixed $\theta>0$, take $v_l=2^l\sqrt u/\theta$ with tail parameter $u+l$. The countable union costs $e^{-u}/(1-e^{-1})<2e^{-u}$. Beyond the common term $4\sqrt{K\sum_{j\ {\rm words}}c_j^2}$, the first ball costs $4u/\theta$. On $v_{l-1}<\|a(F)\|\le v_l$, $l\ge1$, the remainder is bounded by

$$
 4 v_l\sqrt{u+l}-\theta v_{l-1}^2
 \le\frac{u}{\theta}\left[4\cdot2^l\sqrt{1+l}-4^{l-1}\right].
$$

For $1\le l\le5$ the left and right sides of $16\cdot4^l(1+l)\le(96+4^{l-1})^2$ are respectively

$$
 (128,768,4096,20480,98304),\qquad
 (9409,10000,12544,25600,123904).
$$

At $l=4$ the earlier choice $64$ would give $(64+64)^2=16384<20480$. At $l=6$, $16\cdot4^6\cdot7=458752\le16^5=1048576$. The ratio of $16\cdot4^l(1+l)$ to $16^{l-1}$ changes by a factor $(l+2)/(4(l+1))<1$ at each subsequent step. Thus the bracket is nonpositive from $l=6$ onwards. This covers every radius with $C_2=96$.

Use just the event that the complete penalized supremum exceeds $4\sqrt{K\sum_{j\ {\rm words}}c_j^2}+96u/\theta$. It has fair probability at most $2e^{-u}$ at every exterior. It is measurable because the supremum of the continuous penalized objective can use one fixed countable dense family in the compact contraction set. The feasible set for this last supremum is independent of the exterior. No measurable choice of a maximizing $F$ or a localized net is required.

## 4. Walsh comparison with exterior dependence

Take $\xi_j$ independent conditional on **all** links, of conditional mean $G_j$. Relative to the fair signs at fixed $\mathcal F$, the density $w$ and the coefficient of each Walsh monomial $\prod_{j\in S}\epsilon_j$ are

$$
 w(\epsilon)=\mathbb E\left[\prod_{j\ {\rm words}}(1+\epsilon_j G_j)
 \,\middle|\,\mathcal F\right],\qquad
 \widehat w(S)=\mathbb E\left[\prod_{j\in S}G_j\,\middle|\,\mathcal F\right].
$$

Choosing $f=\operatorname{sgn}\widehat w(S)$ in §1 gives $\mathbb E|\widehat w(S)|\le e^{CVs-c|S|L/\beta}$ for $S\ne\varnothing$. In the notation of the centered sign proof, split $w=u+v$ at degree $k_0$, with $v$ containing degrees at least $k_0$. Sign norms below are in fair probability. Since $k_0 L/\beta\ge A Vs$ and $M\le Vs$,

$$
 \mathbb E\|v\|_\infty\le2^M e^{CVs-c k_0L/\beta}\le e^{-Vs}
 \qquad(cA\ge C+\log2+1).
$$

If $k_0>M$, $v=0$. The low part has $\|u\|_1\le1+\|v\|_\infty$ by positivity and normalization of $w$. In (4) of the centered sign proof, expanding the fourth power after separating the last sign gives the cross coefficient $6$. The lower degree of the odd part contributes $3^{-1}$ there and $3^{-2}$ to its fourth moment. This yields $\|u\|_4\le3^{k_0/2}\|u\|_2$. Interpolation with $\|u\|_1$ then gives $\|u\|_2\le3^{k_0}\|u\|_1$.

For any exterior-dependent event $E$ with fair probability bounded by $p$ at every exterior, Cauchy–Schwarz at fixed exterior and subsequent averaging give

$$
 \begin{aligned}
 \Pr_\xi(E)
 &=\mathbb E\,\mathbb E_{\rm fair}[\mathbf1_E w]\\
 &\le 3^{k_0}\sqrt p\,(1+\mathbb E\|v\|_\infty)+\mathbb E\|v\|_\infty\\
 &\le 2\cdot3^{k_0}\sqrt p+e^{-Vs}.
 \end{aligned}
$$

The proof needs only the integrated high-degree estimate. Applying this once after §3 prevents repeated charges of $e^{-Vs}$.

## 5. Moment bound and return to the original law

Return to the tail parameter $u$ of §3. At $u=8(k_0+y)$ with $y\ge0$, $p=2e^{-u}$, the first probability term is

$$
 2\sqrt2\,3^{k_0}e^{-4(k_0+y)}\le e^{-y}
$$

since $k_0\ge1$ and $2\sqrt2\cdot3<9<e^4$. The penalized supremum for $\xi$ lies between zero and $\sum_{j\ {\rm words}}c_j$. Its tail above

$$
 4\sqrt{K\sum_{j\ {\rm words}}c_j^2}+768(k_0+y)/\theta
$$

is bounded by $e^{-y}+e^{-Vs}$. Integrating against $qt^{q-1}dt$ at threshold $t\ge0$, the first contribution is bounded by the $q$th moment of this affine threshold with $y$ an exponential variable of mean one. Integrate the constant error only up to $\sum_{j\ {\rm words}}c_j$. Its resulting contribution before taking the root is at most $e^{-Vs}(\sum_{j\ {\rm words}}c_j)^q$. Monotonicity of moment norms gives

$$
 \Gamma(1+q)^{1/q}\le(\lceil q\rceil !)^{1/\lceil q\rceil}
 \le\lceil q\rceil\le2q.
$$

Taking the root and using the triangle inequality therefore gives the following upper bound for the left side of (1) with $\xi$,

$$
 4\sqrt{K\sum_{j\ {\rm words}}c_j^2}
 +\frac{768(k_0+2q)}{\theta}
 +e^{-Vs/q}\sum_{j\ {\rm words}}c_j .
$$

The penalized supremum is nonnegative and convex in the signs as a supremum of affine functions including zero. Its $q$th power is convex for $1\le q\le V$. Jensen conditional on all links replaces $\xi$ by $G$ on the left. This proves (1) with one charge of $k_0/\theta$ independent of the trace budget.

## 6. Pinned checker replay

From the repository root in Bash, the following commands read the pinned blobs directly.

```sh
rev=fe0edd3f22da41079474439bf592cbc0f03a870e
sub=n1/research/overlap_adjoint_20261205
base=d835acd92f2a99c03047687a6575687e7d0065c0
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = 19d1ce3a06297a6b099c38316f2b445058e122bc
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{trace_signs,sign_variance,coefficient_laws,translated_frames}_dec13.py "$sub"/check_{many_line_cancellation,full_terminal_haar}_dec12.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_trace_signs_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_trace_signs_dec13.md
Overlap trace signs: 2566 exact checks
16513 exact assertions
50423 exact assertions
336562 exact assertions
37455 finite assertions passed
77492 finite assertions passed
```

The submitted checker counts $1880+286+400=2566$ assertions for trace and conditional sign tests, the radius constant, and the scaling of the penalty, respectively. With the two direct checkers the count is $69502$. With the other three it is $521011$. These are replay totals including suppliers.

## 7. Independent finite checks

The four real entries $(a,b,c,d)$ below represent the Hermitian matrix with diagonal $(a,b)$ and upper off-diagonal entry $c+id$. The tests include complex off-diagonal entries, a fractional trace budget and exterior-dependent maximizing sign events. The fair exterior $e$ and latent fair sign $h$ produce conditional means $(eh/2,h/3,eh/4)$. The first two signs have conditional product mean $e/6$ after integrating $h$. This Walsh coefficient has exterior mean zero and mean absolute value $1/6$. The tests use both values of $e$ explicitly. They test sign comparison algebra on a finite probability space only.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as Q
from itertools import product
from math import prod
n = 0
def check(ok):
    global n
    assert ok
    n += 1
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def tr(x,y):
    return dot(x[:2],y[:2])+2*dot(x[2:],y[2:])
def psd(x):
    return min(x[:2]) >= 0 and x[0]*x[1] >= dot(x[2:],x[2:])
family = []
K = Q(3,2)
for x in product([Q(t,4) for t in range(-2,5)], repeat=4):
    a,b,c,d = x
    if a+b <= K and psd(x) and psd((1-a,1-b,-c,-d)):
        check(tr(x,x) <= K)
        family.append(x)
signs = list(product([-1,1], repeat=3))
def fair(f):
    return sum(f(z) for z in signs)*Q(1,8)
events, coeffs = [], []
for e in (-1,1):
    A = [(e,0,e,e),(-2,1,2,-1),(0,2,-1,1)]
    coeff = [tuple(tr(x,m) for m in A) for x in family]
    def hs2(z):
        h = [dot(z,v) for v in zip(*A)]
        return tr(h,h)
    check(fair(hs2) == sum(tr(m,m) for m in A))
    for z in signs:
        check(max(dot(z,t) for t in coeff)**2 <= K*hs2(z))
    def test(z):
        return max(dot(z,t)-Q(1,3)*dot(t,t) for t in coeff)
    values = {z:test(z) for z in signs}
    event = {z for z in signs if values[z] == max(values.values())}
    events.append(event)
    w = dict.fromkeys(signs,0)
    for h in (-1,1):
        g = (Q(e*h,2),Q(h,3),Q(e*h,4))
        raw = {z:prod(1+a*b for a,b in zip(z,g)) for z in signs}
        check(fair(raw.get) == 1)
        for q in (1,2,3):
            check(0 <= test(g)**q <= fair(lambda z:raw[z]*values[z]**q))
        for z in signs:
            w[z] += raw[z]/2
    def chi(z,S):
        return prod(x for x,t in zip(z,S) if t == 1)
    a = {S: fair(lambda z:w[z]*chi(z,S)) for S in signs}
    coeffs.append(a[(1,1,-1)])
    check(a[(1,1,-1)] == Q(e,6))
    for k in range(1,5):
        v = {z:sum(a[S]*chi(z,S) for S in signs if S.count(1) >= k)
             for z in signs}
        u = {z:w[z]-v[z] for z in signs}
        t = max(abs(x) for x in v.values())
        check(fair(lambda z:u[z]**2) <= 9**(k-1)*fair(lambda z:abs(u[z]))**2)
        p = Q(len(event),8)
        check(max(0,fair(lambda z:w[z]*(z in event))-t)**2
              <= p*9**(k-1)*(1+t)**2)
        if k == 4:
            check(t == 0)
check(events[0] != events[1] and len(events[0]) == len(events[1]))
check(sum(coeffs) == 0 and sum(map(abs,coeffs)) == Q(1,3))
check((64+4**3)**2 < 16*4**4*5 <= (96+4**3)**2)
for l in range(1,6):
    check(16*4**l*(1+l) <= (96+4**(l-1))**2)
check(16*4**6*7 <= 16**5)
print(len(family), "contractions,", list(map(len,events)), "maximizers,", n, "checks")
PY
```

```text
90 contractions, [1, 1] maximizers, 153 checks
```

The 153 additional assertions give 521,164 including the six pinned runs. The analytic argument supplies the infinite-radius estimate and the physical-law implication.

## Scope

The conclusion holds separately for either sign, deterministic $K\ge1$, $\theta>0$ and $1\le q\le V$. The supremum can select a contraction depending on every link and the full spectrum. The matrices $A_j$ must still be exterior measurable with deterministic trace norm bounds. The estimate does not give a simultaneous event over all penalties. It retains the cited many-line input, gives no uniform upper bound for the terminal ratio and leaves the full physical C14 and C18 claims open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
