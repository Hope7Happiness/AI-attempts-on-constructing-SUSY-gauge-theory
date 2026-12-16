# Technical review of Wilson propagation and the conditional mass interval

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** I found no blocking defect in (1)–(5) given the pinned signed mesh under separate review and the spectral and moving exclusion results specified below. The mass interval is necessary under either floor. Existence of a floor, the retained sign of the Ward quotient, a common physical trajectory and a two-sided one-loop asymptotic law remain open.

I authored neither addition. I previously reviewed the upstream cell seminorm, inner propagation, spectral rate and moving exclusion results. This is internal AI review without Lean elaboration. The submitted checker passed 56,491 exact checks. The independent diagnostic passed 8,100.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_root_scale_dec15.md` |
| Reviewed commit | `057235d39b16c83e4a13cfa824228cd58bb40fef` |
| Reviewed tree | `db5670236a3c3a9ca918de05b6e95972ae7b0dd9` |
| Parent | `dcebacc4c214a4879bdc5a1496d151adf6a9ef52` |
| Parent tree | `61e40ac92d60100816698e970d26bdaa27fd9861` |
| Full cells | `cf48772f298e0c4227896b15fbbacc322b0e086c` |
| Full cells tree | `19c324fa93cda1356ada305afd669dec8f6ecd5e` |
| Input main | `e44ad93339fb660ee185daee73dc0e9892415fd5` |
| Input-main tree | `fa27c2c80d49aba14b9c208c439d94dc134ccfa0` |
| Reviewed diff | Two additions against the sole parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_root_scale_dec15.md` | `d96aab5bf4458125b79e466254d1495469ef5fe0` | `8e07b386dfee790dfa90defb5c67ef3f64cbdd1eb6ab2d27159b912969e742bc` |
| `check_wilson_root_scale_dec15.py` | `842c11a663cd1734d9878122dde0c84d7d4e4ee1` | `5674d5ddc787db0fb388731d9accb7ffd3efb244ea91bba05de826331143a6f5` |

## Pinned inputs

Signed mesh is from the parent, full cells from its parent, and the remaining inputs from input main. Each raw payload is identical at the reviewed commit. Paths below are relative to the subject directory.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_signed_mesh_dec15.md` | `c6c5ce14092f01d00033f3553f538102f446d31a` | `af248e90f867b9290a0442de8edef6d17646a6d90a3d416af7fbb5a75f5c21c7` |
| `wilson_onsite_propagation_dec13.md` | `53926e898560127caa892216830ed95bde90a012` | `830490c9569f62966591298848281a6f24774f43fdb0106e26fa0d3d096e80db` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `wilson_inner_propagation_dec15.md` | `580ce258c6600b0fe9d6e758fd974064726990ad` | `409614bc915a801488fc3b64746e6158d475a3096b4130deba866134a7ca67f0` |
| `wilson_balanced_derivatives_dec14.md` | `f41a57a5a74ffc8eea959369157cdefe5a646198` | `dde34995c73409ff338bb1a5e97ac5165a513478bd9ab2f1a696fd76c4ac4f2f` |
| `wilson_spectral_rate_dec15.md` | `c5f9acd7ae0dde98a537873ceb39a8d85fe0964b` | `38c9c3ab880c9a15f19375d881f70a8c999514af6ebefc0d27a5e38113cf84ee` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |
| `wilson_moving_exclusion_dec15.md` | `1404a44f59046f1b6c84db17166b9c9de54104bd` | `860037d04e61c180707c440a82393984f3efbfa56f3b22522c5400fdd1fc470f` |
| `wilson_full_cells_dec15.md` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `wilson_charged_orders_dec13.md` | `c767084bce627318464c6d635c9e4ca95cdbe3b5` | `4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` | `2fd47ffccad9c452625821b54b6bf8634960b7df6abdad5cbadb6895b429167f` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` | `fcd9611c61d845a1fbaae34d346371b71d781503a2219ec7dabf4823815ee81a` |

I ran the following commands from the repository root to verify the revisions, diffs and raw payloads.

```sh
git log -n 6 --format='%H %T %P %s' 057235d39b16c83e4a13cfa824228cd58bb40fef
git diff --name-status dcebacc4c214a4879bdc5a1496d151adf6a9ef52 057235d39b16c83e4a13cfa824228cd58bb40fef
git diff --name-status e44ad93339fb660ee185daee73dc0e9892415fd5 057235d39b16c83e4a13cfa824228cd58bb40fef
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
rev = "057235d39b16c83e4a13cfa824228cd58bb40fef"
parent = "dcebacc4c214a4879bdc5a1496d151adf6a9ef52"
cells = "cf48772f298e0c4227896b15fbbacc322b0e086c"
base = "e44ad93339fb660ee185daee73dc0e9892415fd5"
files = [
    "wilson_root_scale_dec15.md",
    "check_wilson_root_scale_dec15.py",
    "wilson_signed_mesh_dec15.md",
    "wilson_onsite_propagation_dec13.md",
    "wilson_sparse_steps_dec13.md",
    "wilson_inner_propagation_dec15.md",
    "wilson_balanced_derivatives_dec14.md",
    "wilson_spectral_rate_dec15.md",
    "wilson_one_loop_exclusion_dec13.md",
    "wilson_moving_exclusion_dec15.md",
    "wilson_full_cells_dec15.md",
    "wilson_onsite_gap_dec13.md",
    "wilson_restricted_sign_dec12.md",
    "wilson_charged_orders_dec13.md",
    "wilson_signed_clock_window_dec13.md",
    "wilson_current_threshold_dec12.md",
    "wilson_spin_winding_dec12.md",
]
for i,name in enumerate(files):
    path = "n1/research/november_majorana_transfer_20261201/"+name
    pin = rev if i<2 else parent if i==2 else cells if i==10 else base
    blob = git("rev-parse",pin+":"+path).decode().strip()
    assert blob==git("rev-parse",rev+":"+path).decode().strip()
    payload = git("cat-file","blob",blob)
    print(name,blob,sha256(payload).hexdigest())
PY
```

## Technical recheck

### 1. Input range and exact restoration, lines 10–156

Keep $V=N^4$, every sufficiently large integer side $N$, periodic fundamental links, the original signed Wilson integral $I^\eta$ for each real spin seam $\eta$, negative quadratic exponent and charge divisor $\operatorname{Pf}(C)$. Write $Z_\eta=I^\eta[1]$, with $Z_4$ all antiperiodic and $Z_1$ antiperiodic only in time. For $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, let $\ell=1+\log\beta$, $u=|m|$, $E_*=|\log(1+m)|$. At fixed $0<\xi<1/2$, $\sigma=\xi/16<1/20$. The choice $A\ge\max(10^8,1000/\sigma)$ is admissible in signed mesh §1.

Signed mesh lines 252–285 give the same real site potential $q$ for all seams. For the charge $C$, chirality $\mathrm{chir}$ and $J=C\,\mathrm{chir}$, set $B^\eta(t)=CD_W^\eta(m)+\mathrm iJ(q+t1)$, $G_\eta(t)=B^\eta(t)^{-1}$ and $F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)$ as in restoration (3). The auxiliary variable is $t\ge0$. The shifted gap $u(1+t)/512$ permits

$$
\frac{F_\eta'(t)}{F_\eta(t)}
=\tfrac12\operatorname{Tr}(G_\eta(t)\,\mathrm iJ),\qquad
\frac{F_\eta(0)}{F_{\eta'}(0)}
=\exp\left(-\tfrac12\int_0^\infty
\operatorname{Tr}[(G_\eta(t)-G_{\eta'}(t))\,\mathrm iJ]\,dt\right).
$$

Both leading coefficients at infinity coincide. The scalar differential equation fixes the phase without choosing a logarithm branch.

Apply one unitary congruence to numerator, divisor and external rows, giving six ordered pairs per site with $J_{12}=1$ on each pair. For the two Grassmann generators $\lambda_1,\lambda_2$ of one pair,

$$
e^{-\mathrm i q_x\lambda_1\lambda_2}
=1-\mathrm i q_x\lambda_1\lambda_2,\qquad
(1-\mathrm i q_x\lambda_1\lambda_2)(1+\mathrm i q_x\lambda_1\lambda_2)=1 .
$$

The two-generator Gaussian with upper entry $b\ne0$ has coefficient ratio $1/(-b)=(B^{-1})_{12}$ for the ordered insertion, fixing the covariance sign. The positive insertion restores a shifted pair. The negative insertion leaves that pair shifted in the original integral. Neither operation divides by the unshifted Pfaffian.

The shifted covariance is skew. Orient each Wick edge before expanding its inverse, using skewness for a reversed edge. Reversing individual terms of a truncated inverse series is unnecessary. Whole two-slot blocks commute. For a closed cycle $\gamma$, the relative seam sign $s_\gamma$ is the product of the relative signs to the winding numbers. Expanding $s_\gamma=1+(s_\gamma-1)$ and summing the unmarked cycles leaves exactly the marked pairs shifted by restoration (3)–(4). Subtracting the reference partition removes the term with no marked cycle and no trace. Every remaining term has at least one winding.

For the ordered external rows, all onsite pairs are initially available even when their coordinates occur in the rows. Wick pairings together with onsite edges split into open paths and cycles. Moving cycle blocks to the end is even. Summing those cycles gives restoration (6) with just the internal pairs of the open paths shifted. Each actual path system visits a pair at most once. Including possible negative reinsertions leaves at most $2\cdot6=12$ listed potentials per site. The trace factors are matrix elements with their own auxiliary variables. Apply the signed mesh once to each complete product before dropping any disjointness constraints.

### 2. Lift, overlap and summation, lines 158–271

For $K_*\sqrt{\ell/\beta}\le u\le1/2592$, $u/2\le E_*\le2u$. Signed mesh §1 gives

$$
R=2\lceil 16 A\cdot16\cdot512\,u^{-1}\log\beta\rceil+8,\qquad
S=\lceil A\log\beta/E_*\rceil,\quad
w=\lceil1/u\rceil,\qquad L=8\lceil R\ell^5/8\rceil .
$$

Hence $R/(S+1)\le 524288+10$ eventually and $R/N\to0$ uniformly, with the overlap bound independent of $K_*\ge1$. In the dilation polynomial the real seam follows every hop including reverse hops. Onsite coefficients have no seam. By the hop count in onsite gap lines 241–255, truncation at $S$ and multiplication by one more stencil preserve a unique short lift. In particular the identity contribution to the residual has zero lift.

For $b$ inverse sequences on one path consider a signed projection reaching displacement $d_*\le N$. A residual $1-Q_SB^\eta(t)$ has range $S+1$ and a final step $Q_S$ range $S$. First passages of distinct levels $j(S+1)$ use distinct steps. At most $b$ are inverse final steps. Select all residual first passages, two further residuals if available, and the last $Q_S$. If any residual remains unselected, at least

$$
\lfloor d_* /(S+1)\rfloor-b+2+(b-1)=\lfloor d_* /(S+1)\rfloor+1
$$

steps receive the full length $S+1$. If none remains, the triangle inequality with the actual last distance suffices. This covers a last level crossed by $Q_S$. Each projected level start lies in the interval of length $S+1$ immediately below that level, inside a lift of length at most $N$. A projected arc of length $6R$ meets starts from at most $C(1+R/(S+1))$ levels including wraparound. The three extra choices add at most three cubes. Only one winding, or at most $h$ fixed open paths, needs this selection.

Use $\tau=1-8\sigma$ on assigned lengths and $\gamma_{\rm ord}=1/200000$ on ordinary distances. Since $e^{E_*(S+1)}\le e^{2E_*}\beta^A$ and $C(S+1)^4\le\beta^3$, both residual labels together, with the factors two in mesh (1), cost at most

$$
C\beta^{3-5\sigma A}+C\beta^{3-3A/200000}\le\beta^{-100}
$$

per starting coordinate after summing ends. This includes unweighted residuals on selected paths and allows selection after the walk is known. The ordinary matrix bounds hold pointwise by signed mesh lines 335–361. Thus the residual series converges absolutely before signed integration. The small price for a listed $q_x$ is used only after integration.

The selected last step at fixed ends costs $C_\sigma/u$ since $1-2\sigma-\tau=6\sigma$. A full sum over ends including a nonfinal $Q_S$ at length $S+1$ costs at most $C u^{-1}\beta^{3+A}\le\beta^{2A}$. The onsite pair following such a step costs

$$
2\beta^{-30A}(1+2\beta^{-30A}C^2\beta)\le4\beta^{-30A}.
$$

Its incoming coordinate determines the outgoing one. Summing geometric residual counts bounds the weighted path by $(C_\sigma/u)(C\beta^{-28A})^{b-1}$ at fixed ends. For $b=1$ the part with at least one residual gains $C\beta^{-100}$.

At $t>\beta^2$, $Q_S=(\mathrm i t)^{-1}J^{-1}$ is onsite and the residual has range one with weighted row sum at most $C/t$. The zero-residual trace cancels and the remaining row sum is at most $C/t^2$. At each fixed cutoff all ensuing trace series admit absolute integration. On $[0,\beta^2]$ the trace-start cost is at most $C\beta^{2+2A}$ per coordinate. There are at most $12V$ starts. Marked cycles of $j$ pairs cost at most $24V(C\beta^{-28A})^j$ after weighting.

An ordered list of disjoint cycles of size $j$ overcounts its collection by $j!$. The exponential series of traces already carries its factorial. Choosing one distinguished winding cancels one index against the corresponding factorial. Summing all others with ordinary weights gives

$$
\left|Z_\eta/Z_4-1\right|
\le CV\beta^{3A}e^{-\tau E_*N}
\exp(CV\beta^{3A}e^{-\gamma_{\rm ord}E_*N})
\le e^{-(1-\xi)E_*N}.
$$

Indeed $\tau-(1-\xi)=\xi/2$ and $E_*N/\log N\to\infty$ uniformly. The charge congruence in restricted sign lines 114–140 gives a real oriented Pfaffian by even spectral multiplicities. The empty-list bound in signed mesh (1) gives $|Z_\eta|\le Z_4$. Thus (1) holds with both inequalities and eventually $Z_4/Z_\eta\le2$.

### 3. External supports, lines 273–318

For $2h$ external rows the matching distance $D$ is the least sum of paired support distances, using the maximum cyclic coordinate distance on sites and the minimum over two sets. At fixed $h$ the direct two-block $Q_S$ contribution keeps its full matrix element. The first test column conjugates the coefficients so the covariance pairing is bilinear. The endpoint polynomials are allowed by signed mesh lines 100–104. A constant onsite basis change may equivalently be absorbed into the tested matrix, leaving the original endpoint lists intact. Other terms permit coordinate expansion at cost $Cw^4\le C\beta^2$ per pair, absorbed by the internal pair or residual gain. Their two endpoint polynomials have a fixed ordinary scalar cost. This gives $C_\sigma u^{-1} e^{-\tau E_* d(X,Y)}$ between normalized restrictions on sets $X,Y$ of radius at most $w$.

For arbitrary supports use intervals of $w$ or $w+1$ sites. There are $\lfloor N/w\rfloor$ intervals per axis and the remainder is smaller than their number since $w^2<N$. For each matched pair remove the full-support exponential at rate $(1-\xi)E_*$. The remaining kernel between boxes $T,T'$ is bounded by $e^{-\xi E_*d(T,T')/2}$. Since $E_*w\ge1/2$ its row and column sums are bounded by

$$
C\sum_{\substack{j\ge0\\\mathrm{box\ shells}}}(1+j)^3
e^{-\xi\max(j-1,0)/4}<\infty .
$$

Weighted Cauchy–Schwarz gives $C_\xi\|r_i\|_2\|r_j\|_2$ for each matched pair of rows. Each label occurs once. Summing $(2h)!/(2^h h!)$ matchings and including the once-only mesh cost $e^{\epsilon k+C(p+\Lambda/L)}$ for the $k$ ordinary scalars and $p$ transport entries of total length $\Lambda$ yields (2).

For arbitrary $h$ on single sites, expansion costs at most $\sqrt{12}$ per unit row. Terms with repeated external coordinates vanish before restoration. From the first unused coordinate sum the ordinary weighted final step over distinct remaining endpoints. Each endpoint identifies its label, and with $1/40000-\gamma_{\rm ord}=1/50000$ the bound is

$$
\frac C u\sum_{\substack{j\ge0\\\mathrm{site\ shells}}}(1+j)^3
 e^{-E_* j/50000}\le C u^{-5}.
$$

Iterating on unused coordinates thus already sums the matchings. No overlap constant depends on $h$. This gives (3) including the single denominator factor two. Odd degree vanishes by Grassmann parity.

### 4. Physical parity, products and mass range, lines 320–420

Use $3\mid N$, $\beta=4\log N$, physical separation $t=N/3$ and $Z_N=Z_1$. The physical odd thermal probability $p_-$ is positive by charged orders lines 190–202. By the transfer parity insertion, $2p_-=1-Z_{\rm periodic}/Z_1$ with periodic spatial spin in both traces. For $x=e^{-(1-\xi)E_*N}$, (1) gives

$$
0<2p_-\le\frac{x}{1-x},\qquad
\frac{1-p_-}{p_-}\ge\frac{2-3x}{x}\ge\frac1x
$$

eventually, since $x\le1/3$. Thus the smaller parity is odd and the energy $a=N^{-1}\log((1-p_-)/p_-)$ obeys $a\ge(1-\xi)E_*$. For $v\ge0$,

$$
\frac{d}{dv}e^{-tv}=-t e^{-tv},\qquad
\frac{d}{dv}[(v+1/t)e^{-tv}]=-tv e^{-tv}.
$$

Balanced derivatives (6) at orders zero and one therefore gives, for the eight-output matrix $M(t)$ with rows divided by $g$ and centered unit difference $\partial_0^c$,

$$
\|(\partial_0^c)^jM(t)\|
\le C(E_*+1/t)^j e^{-(1-\xi)E_*t}
\left[t^{-4}+\left(\frac{\ell}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4}\right],
\qquad j=0,1 .
$$

Here spectral rate (1) controls the two conditional spectral errors. The original point probe and summed sink are recovered by translation of the two spatial profiles $N^{-3/2}$, retaining both temporal placements. The full and electric readouts $c_i,e_i$ each carry $g^2$ relative to the matrix. Signed clock window (1) and current threshold (8) agree on the crossed electric derivatives. With the two independent histories,

$$
\begin{aligned}
\widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
-(\partial_0^c c_2)(\partial_0^c e_1).
\end{aligned}
$$

The first product uses orders zero and one, the second orders one and one. This gives precisely the respective factors $E_*+1/t$ and $(E_*+1/t)^2$, the common $Z_N^2g^4$ and the doubled exponential in (4). No division by the determinant occurs.

At $\xi=1/4$ the exponential is $e^{-E_*N/2}$, which beats $N^{10}$ uniformly on the stated mass range. Hence a fixed positive floor on either normalized product in (5) forces $|m|<K_*\sqrt{\ell/\beta}$. Moving exclusion (2) supplies the upper endpoint $-\alpha_*g^2+C_\kappa g^{2+1/100}$ for the identical maximum on the whole cap, with $\alpha_*=2G_0+4I_W$ from one-loop exclusion §1. Neither argument requires the same alternative at each $N$. Relative to inner propagation (6) the ratio of scales is $\beta^{-333/2000}\ell^{-19/6}\to0$. The conditional statement $\beta^\alpha|m|\to0$ holds for every fixed $\alpha<1/2$.

## Submitted checker rerun

I ran the committed checker from the repository root.

```sh
git show 057235d39b16c83e4a13cfa824228cd58bb40fef:n1/research/november_majorana_transfer_20261201/check_wilson_root_scale_dec15.py | python3 -I -B -
```

```text
{'kernel': 3, 'reinsert': 210, 'restore': 210, 'alternation': 84, 'mark': 45, 'sign': 10000, 'length': 8001, 'extra': 4518, 'level': 5053, 'distinct': 4433, 'overlap': 14586, 'loss': 5, 'selected': 5, 'ordinary': 5, 'ends': 5, 'exponent': 5, 'log_power': 5, 'partition': 112, 'box': 5330, 'seams': 1848, 'parity': 1848, 'derivative': 180}
56491 exact checks passed
```

## Independent exact diagnostic

I used a ring of four skew pairs with one seam edge. One unshifted matrix has an exact kernel. For the shifted Pfaffian its degree in the auxiliary variable is at most four, so the centered five-point derivative is exact. For each marked cycle the difference of its two oriented products sums the seam changes on that cycle. For open systems I discard all closed components after retaining the partially shifted Pfaffian. The independent answer for a skew matrix $A$ and $2h$ ordered rows in $U$ is the bordered Pfaffian

$$
(-1)^h\operatorname{Pf}
\begin{pmatrix}
-A&U^T\\-U&0
\end{pmatrix}.
$$

For invertible $A$ this follows by triangular congruence and the Schur complement $-UA^{-1}U^T$. Polynomial continuation includes singular $A$. The last checks minimize the number of selected steps over projected walks with fixed step types, sum weighted matchings recursively and compare the two readout formulas on an exact two-eigenvalue transfer. These are finite algebraic diagnostics. The block runs with `python3 -I -B -` on standard input.

```python
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import prod
from sympy import I, QQ_I, Matrix, eye, zeros

tests = Counter()
def check(label,ok):
    assert ok,label
    tests[label] += 1

# Four ordered pairs, a ring with one sign-changing edge.
n = 8
sites = tuple(range(n//2))
sets = [s for k in range(5) for s in combinations(sites,k)]
J = zeros(n)
for j in sites:
    J[2*j,2*j+1],J[2*j+1,2*j] = 1,-1
def matrix(sign,kept=(),t=0):
    A = J.copy()
    for j in sites:
        x,y = 2*j+1,(2*j+2)%n
        A[x,y] = sign if y==0 else 1
        A[y,x] = -A[x,y]
        z = I*(t+(j+1 if j in kept else 0))
        A[x-1,x] += z
        A[x,x-1] -= z
    return A
def field(M):
    return [[QQ_I.convert(x) for x in row] for row in M.tolist()]
def pf(M):
    a = field(M)
    @lru_cache(None)
    def rec(ids):
        if not ids:
            return QQ_I.one
        return sum(((-1)**(i-1)*a[ids[0]][ids[i]]*rec(ids[1:i]+ids[i+1:])
                    for i in range(1,len(ids)) if a[ids[0]][ids[i]]),QQ_I.zero)
    return rec(tuple(range(M.rows)))
@lru_cache(None)
def P(s,S,t=0):
    return pf(-matrix(s,S,t))
G = {s:matrix(s,sites).inv() for s in (-1,1)}
check("kernel",matrix(1).rank()==6 and not P(1,()) and P(-1,())!=0)
for s in (-1,1):
    for t in (0,1,3):
        # Exact derivative of a polynomial of degree at most four.
        f = lambda a:P(s,sites,t+a)
        num = f(-2)-8*f(-1)+8*f(1)-f(2)
        tr = QQ_I.convert((matrix(s,sites,t).inv()*(I*J)).trace().expand())
        check("trace derivative",num==6*f(0)*tr)

def pairings(ids):
    if not ids:
        yield 1,()
        return
    for j in range(1,len(ids)):
        for sign,edges in pairings(ids[1:j]+ids[j+1:]):
            yield (-1)**(j-1)*sign,((ids[0],ids[j]),)+edges

def closed(edges,h):
    # Open components end on two of the first 2*h slots.
    byslot = {a:i for i,e in enumerate(edges) for a in e}
    left = set(range(len(edges)))
    loops = []
    while left:
        queue = [min(left)]
        comp = []
        external = False
        while queue:
            i = queue.pop()
            if i not in left:
                continue
            left.remove(i)
            comp.append(i)
            for a in edges[i]:
                if a<2*h:
                    external = True
                else:
                    queue.append(byslot[a^1])
        if not external:
            loops.append(comp)
    return loops
def slots(S):
    return [2*i+j for i in S for j in range(2)]
def shifts(S):
    return prod((QQ_I.convert(I*(j+1)) for j in S),start=QQ_I.one)

# Mark every closed component that survives the subtraction.
for s in (-1,1):
    g,r = field(G[s]),field(G[-s])
    total = QQ_I.zero
    many = 0
    for S in sets:
        idx = slots(S)
        for sign,edges in pairings(tuple(range(len(idx)))):
            loops = closed(edges,0)
            term = sign*shifts(S)*P(-s,S)
            for loop in loops:
                pairs = [(idx[edges[j][0]],idx[edges[j][1]]) for j in loop]
                term *= (prod(g[a][b] for a,b in pairs)
                         -prod(r[a][b] for a,b in pairs))
            if term and len(loops)>=2:
                many += 1
            total += term
    check("multiple loops",many>0)
    check("marked identity",total*P(s,sites)==P(s,())*P(-s,sites))

@lru_cache(None)
def open_only(h,k):
    return [(sgn,edges) for sgn,edges in pairings(tuple(range(2*h+2*k)))
            if not closed(edges,h)]
# Bordered skew matrices provide the unshifted answer at exact kernels.
e = eye(n)
v = Matrix([[1,I,2,-3,0,4,0,1]])
w = Matrix([[0,2,1,0,I,0,1,0]])
rows = [(e[0,:],e[1,:]),(v,w),(w,v),(v,v),
        (v,e[4,:],w,e[1,:]),(e[1,:],e[4,:],w,v)]
for s in (-1,1):
    for row in rows:
        U = Matrix.vstack(*row)
        h = U.rows//2
        bordered = (-matrix(s)).row_join(U.T).col_join(U.row_join(zeros(2*h))*(-1))
        expected = (-1)**h*pf(bordered)
        full = U.col_join(e)
        cov = field((full*G[s]*full.T).applyfunc(lambda z:z.expand()))
        total = QQ_I.zero
        for S in sets:
            idx = list(range(2*h))+[2*h+i for i in slots(S)]
            p = QQ_I.zero
            for sign,edges in open_only(h,len(S)):
                term = QQ_I.convert(sign)
                for a,b in edges:
                    term *= cov[idx[a]][idx[b]]
                    if not term:
                        break
                p += term
            total += P(s,S)*shifts(S)*p
        check("open identity",total==expected)
        if s==1 and row==rows[0]:
            check("surviving minor",bool(expected))

# Minimum selected count over every projected walk reaching each state.
for B in (3,5):
    for target in (4*B-1,6*B,6*B+1):
        for kinds in ("RRRRQ"*4,"RQRQ"*5,"RR"*9+"Q"):
            dp = {(0,0):0}
            for kind in kinds[:-1]:
                new = {}
                radius = B-int(kind=="Q")
                for (x,high),used in dp.items():
                    for y in range(x-radius,x+radius+1):
                        top = max(high,min(target//B,y//B))
                        key = (y,top)
                        cost = used+int(top>high and kind=="R")
                        new[key] = min(new.get(key,100),cost)
                dp = new
            for (x,high),used in dp.items():
                for last in range(1-B,B):
                    if x+last<target:
                        continue
                    chosen = min(kinds.count("R"),used+2)
                    check("lift",0<=target//B-high<=1 and
                          B*(chosen+kinds.count("Q")-1)+abs(last)>=target)

# Weighted matching recursion with distinct coordinates.
for n in range(4,16,2):
    def dist(i,j):
        d = abs((i*i+3*i)%17-(j*j+3*j)%17)
        return min(d,17-d)
    @lru_cache(None)
    def match(ids):
        if not ids:
            return 0,Q(1)
        i = ids[0]
        choices = [(dist(i,j),match(ids[1:k]+ids[k+1:]))
                   for k,j in enumerate(ids[1:],1)]
        d = min(l+w for l,(w,z) in choices)
        z = sum(Q(1,4)**l*p for l,(w,p) in choices)
        c = max(sum(Q(1,2)**dist(a,b) for b in ids if b!=a) for a in ids)
        check("matching",z*2**d<=c**(len(ids)//2))
        return d,z
    match(tuple(range(n)))

# Two positive transfer eigenvalues, both time orientations.
for N in range(18,43,3):
    t = N//3
    for r in (Q(2,5),Q(1,2),Q(2,3),Q(4,5)):
        Z,Zp,Z4 = 1+r**N,1-r**N,1+2*r**N
        p,x = r**N/Z,((1+r)/2)**N
        check("seam",1-x<=Zp/Z4<=Z/Z4<=1 and 2*p==1-Zp/Z)
        check("odds",(1-p)/p>=(2-3*x)/x>=1/x)
        def readings(s):
            return [(a*r**s+b*r**(N-s))/Z
                    for a,b in ((3,1),(2,5),(2,-3),(-1,4))]
        fp,fm,bp,bm = readings(t)
        rp,rm,wp,wm = [(a-b)/2 for a,b in zip(readings(t-1),readings(t+1))]
        for g in (Q(1,3),Q(2,7)):
            def raw(s):
                f,h,b,d = readings(s)
                return [Z*g*g*z for z in (f-h,f+h,b-d,b+d)]
            c1,c2,_,_ = raw(t)
            d1,d2,e1,e2 = [(a-b)/2 for a,b in zip(raw(t+1),raw(t-1))]
            check("determinant",c1*e1-c2*e2==2*Z**2*g**4*(fp*wm+fm*wp))
            check("numerator",d1*e2-d2*e1==2*Z**2*g**4*(rp*wm-rm*wp))
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'kernel': 1, 'trace derivative': 6, 'multiple loops': 2, 'marked identity': 2, 'open identity': 12, 'surviving minor': 1, 'lift': 6882, 'matching': 978, 'seam': 36, 'odds': 36, 'determinant': 72, 'numerator': 72}
8100 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
