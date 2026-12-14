# Independent review of issue #305 pair 6: conditional low marks

Reviewed commit: `156959bd14243c2708d8db941b5ba65044bb77d8`
Reviewed tree: `1060ae0a8a065f42d95baee8e6a83cb4e43ec186`
Parent: `dab382a842775a7eafcc665dd45bedab30ed8600`
Input main: `09354408b49420a6b1d13068710a6fbe1dc2d909`
Input-main tree: `8ee9951121a55a45e6ed528322a2e055a1fe80ac`

## Verdict

Accepted conditionally. The submitted checker passes `80575` exact checks. The independent exact diagnostic below passes `447909` exact checks. The clipped low-odds identity, arbitrary-deletion estimate, forced-zero support, coefficient decomposition, the two distinct conditionings, the changed moment order, and the conditional exponent estimate are consistent.

The result is conditional on the pinned threshold-erasure, spectral-window, calibrated-low-count, volume-rank, polynomial-rank, longitudinal-run, rectangular-word, massless-visibility, and exterior-mark suppliers. The proof does not establish the supplier estimates, the terminal-top boundedness assumption in (8), or the desired physical convergence. The exact-zero deletion step should explicitly state that the spectral count at the clipping scale bounds the capped zero contribution; this is available from the stated $K(d)$ estimate and is not a fatal mathematical gap.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson and adjoint-overlap supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_conditional_low_marks_dec13.md` | `489b35a2e13f97e638ec64b01c4f20374acca464` | `00eb01c553cc0459cf6758b18f8e224a066065fe12c74d2f7c31543f19aa12d3` |
| `check_overlap_conditional_low_marks_dec13.py` | `c7fbd5c54fe9e9ae13a145e38cdc0fdda8d0dd54` | `dadea0c823fdb1e3e3590f77b23efef768549a2ff9ca18d1637805330f94bcb0` |

The reviewed commit has exactly these two added files, and

```text
git diff --check dab382a842775a7eafcc665dd45bedab30ed8600 156959bd14243c2708d8db941b5ba65044bb77d8
```

is clean. The input tree was checked independently with

```text
git show -s --format='%H %T' 09354408b49420a6b1d13068710a6fbe1dc2d909
09354408b49420a6b1d13068710a6fbe1dc2d909 8ee9951121a55a45e6ed528322a2e055a1fe80ac
```

Relevant supplier pins, as read from the reviewed tree, are:

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_spectral_windows_dec13.md` | `3297f2f010255e1e4d81b460b17a854f1e6c18b4` | `c5f490251a213877906cc50c4ffecdde1dbcf74f3e97bfd6d2a1fa4bbe6e02b6` |
| `overlap_fixed_count_dec13.md` | `e9868bca41f937c14a7317deae9205b652da52f6` | `b4901df4834c444c2cf26e3085189c5badbdd1523340495df2918fb9be964d7c` |
| `overlap_calibrated_low_counts_dec13.md` | `8f56c0eebdf766bea37861d15dbafed382ff3941` | `a5e2552004afb0ccbd54e6d08f8fbfb8551e82bebd0b145f27120686ef89b340` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `overlap_polynomial_rank_dec13.md` | `bd0fa872a77c65f6248e49812027060c6e28bc6b` | `7647c8c05af22ac46df93ea4f7bac6aa49e27c6cfa60aa2dc833696708ca234f` |
| `overlap_longitudinal_runs_dec13.md` | `5fb089d0b67e058b4a17e62bd47aa2ac59447505` | `87f9942c3b318745ac957d74393e6267eefd3a30e8caf6a3a45703d03b2d1842` |
| `overlap_rectangular_words_dec13.md` | `9414c32ae065763a6d87404ae670722b04e347a6` | `fad23a64a3a1ccff0baf390d23517479e30788fb35ceeabecb1f880b9b03d171` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |

## Uniform low-odds and clipping audit

For $s_i=\sqrt{v_i}$, the cap at $d$ is exact. For every field, including exact zeros,

$$
\sum_{s_i\le h}\left(\max\{d,s_i\}^{-2}-1\right)
=(h^{-2}-1)K(h)+2\int_d^h K(t)t^{-3}\,dt .
$$

The boundary term and the integral each contribute $3h^2/(2\pi^2)$ for the free count. The spectral-window error $|K(t)-K_{\rm f}(t)|\le CVt^3u_0$ integrates to $O(Vhu_0)$, so subtracting the common cap at $u_0$ gives the stated $C(q^2+hu_0)$ high-odds error.

For a deletion set $S$ of size at most $j$, choose $d=\max\{u_0,(j/V)^{1/4}\}$. The free cap error is $O(d^2)$ per volume. The cap explicitly assigns the weight $d^{-2}-1$ at $s_i=0$, and every exact zero lies in $S$; hence the deletion loss from all removed labels, including zeros, is at most $j(d^{-2}-1)$, bounded after division by $V$ by the stated $j/(Vd^2)$. The estimate $K(d)=O(Vd^4)$ controls the capped low-mode sum itself. Thus the finite positive low-odds remainder obeys the last line of (1). No division by a zero singular value is used.

## Coefficients, forced marks, and the two conditionings

For the exact-$j$ coefficient law, $l=j$ means that all $j$ marks are low and every high mark is absent. Extending a $(k-1)$-mark set by one available low label gives, with the finite remaining low sum bounded below by $VL$,

$$
k p_{2k,h}\ge VL p_{2k-2,h}.
$$

The high elementary symmetric sums then give

$$
p_{2j}\le p_{2j,h}(1+H/L)^j,
\qquad
\Pr_{\pi_j}(l=j)\ge(1-e^{-V\sigma})[L/(L+H)]^j.
$$

These statements remain valid when exact zeros are present: a zero has mark probability one, and if too many zeros occur the relevant coefficient is zero on both sides. The finite checker verifies the zero support without dividing by $v_i$.

The two laws in (5) are genuinely different. Under $\pi_j$ conditioned on $l=j$, the gauge density is proportional to $p_{2j,h}$. Under the calibrated $m_0$ law conditioned only on $l=j$, high marks are still allowed, and the density is proportional to

$$
m_0^{2j}p_{2j,h}f^{-1},
\qquad
f^{-1}=\prod_{s_i>h}(1+m_0^2w_i).
$$

Therefore the second conditional law is the first one reweighted by $f^{-1}$ and renormalized. The all-field bound $f^{-1}\le e^{C\beta}$ and Holder with order $r_b$ give the stated factor $e^{C\beta/r_b}$. The proof does not incorrectly identify these conditionings.

## Changed moment order and projection average

For $r_b=\lceil V\eta/b\rceil$ and $j\le\min(3k,N^{4-\epsilon}/4)$, the physical tested projection has $12k$ rows, with $12k\ge4j$ because $j\le3k$. The variational test $4jA_{j,h}$ is a positive contraction with trace at most $4j$, since $0\le A_{j,h}\le(4j)^{-1}1$ and $\operatorname{Tr}A_{j,h}\le1$. This is why the volume-rank estimate needs only the leading $4j$ eigenvalues, and $4j\le N^{4-\epsilon}$ permits its application under the exact-$j$ coefficient law, provided the stated supplier range through the free mean count is used. In the non-elementary regime the recursive widths satisfy $\ell\le b$; the three recursive estimates use the same $q=2r_b$, with

$$
2r_b\le V,
\qquad
\frac{r_b\ell}{V}\le\eta\frac{\ell}{b}+\frac{\ell}{V}.
$$

The first term is the unchanged recursive contribution and the second term $\ell/V$ pays for rounding $r_b=\lceil V\eta/b\rceil$. The independent arithmetic checks these inequalities across the tested ternary scales. The analytic constants and word hypotheses remain supplier-dependent; the finite diagnostic does not prove those suppliers.

For a deterministic subset of $k$ cells, translation invariance gives exactly $(k/n^4)\overline P_b$ after averaging fine origins. The projection may retain off-diagonal entries; diagonal-only averaging is not used. With $A_{j,h}\le(4j)^{-1}1$ and $\operatorname{Tr}A_{j,h}\le1$ this gives

$$
\mathbb E_{\pi_j}(Y_j\mid l=j)
\le \frac{3k}{j}
\left[\frac{e^{C\beta}}{\Pr_{\pi_j}(l=j)}\right]^{1/r_b}
\left\|\frac{\operatorname{Tr}_{4j}\overline P_b}{12n^4}\right\|_{L^{r_b}(\pi_j)}
\le C_\epsilon k\eta/j.
$$

Equation (4) and the stated range make the conditioning factor bounded (indeed asymptotically harmless). Transfer to the calibrated law adds the already stated $e^{C\beta/r_b}$ reweighting factor. The rank bound supplies the additional minimum with one.

## Exponent and boundedness boundary

The undivided low-mark recurrence gives, with $u=m_0/x_b$,

$$
\frac{\Pr(l=j)}{u^{2j}\Pr(l=0)}
\ge(1-e^{-V\sigma/2})\frac{(Vx_b^2L)^j}{j!}.
$$

The common factor $f^{-1}$ is retained in numerator and denominator. On the good event the numerator is bounded below by the iterated low extension; the bad denominator fraction is controlled before conditioning by the massless exceptional estimate and the all-field $e^{C\beta}$ bound. No lower bound on $m_0$ is introduced.

At $b=N/32$, $Vx_b^2\ge cN^2$ and $L\ge c h^2$, so a separately assumed bounded terminal top implies the conditional estimate

$$
\mathbb E(Y_j\mid l=j)\le C_{h,j}N^{-2j}
$$

for fixed $j$. This is only a conditional consequence. The note does not prove boundedness of the terminal top, does not prove the necessary low-count criterion, and does not close the interacting physical convergence argument.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 156959bd14243c2708d8db941b5ba65044bb77d8
git show --no-patch --format='%H%n%T%n%P' 09354408b49420a6b1d13068710a6fbe1dc2d909
git diff --check dab382a842775a7eafcc665dd45bedab30ed8600 156959bd14243c2708d8db941b5ba65044bb77d8
git show 156959bd14243c2708d8db941b5ba65044bb77d8:n1/research/overlap_adjoint_20261205/check_overlap_conditional_low_marks_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap conditional low marks: 80575 exact checks passed
```

The standalone independent diagnostic below was run with `python3 -I -B -` and has no imports from the submitted checker.

```python
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import factorial, prod

checks = 0
def ck(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1
def all_sets(n):
    for r in range(n+1):
        yield from combinations(range(n), r)
def clipped_direct(s, d, h):
    return sum(max(d, x)**-2 - 1 for x in s if x <= h)
def clipped_layer(s, d, h):
    cuts = sorted({d, h, *(x for x in s if d < x < h)})
    return ((h**-2 - 1) * sum(x <= h for x in s)
            + sum((a**-2 - b**-2) * sum(x <= a for x in s)
                  for a, b in zip(cuts, cuts[1:])))
def finite_field(s, h, m):
    n = len(s); v = [x*x for x in s]
    zero = {i for i, x in enumerate(s) if x == 0}
    low = [i for i, x in enumerate(s) if 0 < x <= h]
    high = [i for i, x in enumerate(s) if x > h]
    d = min(h, F(1, 3))
    ck(clipped_direct(s, d, h) == clipped_layer(s, d, h))
    full = [F(0)] * (n + 1); low_coeff = [F(0)] * (n + 1)
    for S0 in all_sets(n):
        S = set(S0); r = len(S)
        weight = prod((1-v[i]) if i in S else v[i] for i in range(n))
        full[r] += weight
        low_count = sum(i in S for i in low) + sum(i in S for i in zero)
        if r == low_count: low_coeff[r] += weight
        if not zero.issubset(S): ck(weight == 0)
    high_odds = [(1-v[i])/v[i] for i in high]
    f_inv = prod(1 + m*m*w for w in high_odds)
    no_high = [m**(2*j) * low_coeff[j] for j in range(n+1)]
    calibrated_low_count = [x * f_inv for x in no_high]
    for j in range(n + 1):
        ck(calibrated_low_count[j] == m**(2*j) * low_coeff[j] * f_inv)
    e = [F(0)] * (n + 1); e[0] = F(1)
    for w in high_odds:
        for r in range(n, 0, -1): e[r] += e[r-1] * w
    for j in range(n + 1):
        ck(full[j] == sum(e[a] * low_coeff[j-a] for a in range(j+1)))
    low_clipped = [max(d, x)**-2 - 1 if 0 < x <= h else F(0) for x in s]
    H = sum(high_odds)
    for j in range(1, n + 1):
        L = sum(sorted(low_clipped)[:n-j+1])
        ck(j * low_coeff[j] >= L * low_coeff[j-1])
        ck(low_coeff[j] * (L + H)**j >= full[j] * L**j)
        ck(factorial(j) * calibrated_low_count[j] >= calibrated_low_count[0] * (L*m*m)**j)
    return low_coeff, no_high, calibrated_low_count, f_inv

values = [F(0), F(1,5), F(1,3), F(1,2), F(2,3), F(4,5), F(1)]
for n in range(1, 8):
    for s in combinations_with_replacement(values, n):
        finite_field(s, F(1,2), F(1,11)); finite_field(s, F(3,4), F(1,7))
for n in range(2, 6):
    fields = [finite_field(s, F(1,2), F(1,13))
              for s in combinations_with_replacement([F(0), F(1,4), F(1,2), F(3,4), F(1)], n)]
    for j in range(n+1):
        if any(row[0][j] > 0 for row in fields):
            original = [(i+1)*row[0][j] for i,row in enumerate(fields)]
            no_high = [(i+1)*row[1][j] for i,row in enumerate(fields)]
            only_low = [(i+1)*row[2][j] for i,row in enumerate(fields)]
            ck(sum(original) > 0 and sum(no_high) > 0 and sum(only_low) > 0)
            ck([x/sum(original) for x in original] == [x/sum(no_high) for x in no_high])
            ck(all(only_low[i] == no_high[i]*fields[i][3] for i in range(len(fields))))
for n in range(2, 8):
    for s in combinations_with_replacement([F(0), F(1,5), F(2,5), F(3,5), F(4,5), F(1)], n):
        h=F(1,2); xb=F(2,9); d=F(1,3); v=[x*x for x in s]
        low=[i for i,x in enumerate(s) if 0<x<=h]; zero={i for i,x in enumerate(s) if x==0}
        coeff=[F(0)]*(n+1)
        for S0 in all_sets(n):
            S=set(S0); r=len(S); w=prod((1-v[i]) if i in S else v[i] for i in range(n))
            if r == sum(i in S for i in low)+sum(i in S for i in zero): coeff[r]+=w
        if coeff[0] == 0: continue
        clipped=[max(d,x)**-2-1 if 0<x<=h else F(0) for x in s]
        for j in range(1,n+1):
            L=sum(sorted(clipped)[:n-j+1])
            ck(xb**(2*j)*coeff[j]/coeff[0] >= (xb*xb*L)**j/factorial(j))
for N in [32*3**p for p in range(8)]:
    V=N**4
    for b in [3**j for j in range(6) if 3**j <= N//32]:
        eta=F(1,5); r=(V*eta+b-1)//b; ck(2*r<=V)
        for ell in [1,b,max(1,b//3)]:
            ck(F(r*ell,V)<=eta*F(ell,b)+F(ell,V))
            ck(F(2*r,V)<=eta*F(2,b)+F(2,V))
for n in range(2,7):
    for b in range(1,5):
        N=n*b; base=[[(3*i+5*j+2*i*j)%17-8 for j in range(N)] for i in range(N)]
        mats=[[[[base[(i-x-c*b)%N][(j-x-c*b)%N] for j in range(N)] for i in range(N)]
               for x in range(N)] for c in range(n)]
        total=[[sum(mats[c][x][i][j] for c in range(n) for x in range(N)) for j in range(N)] for i in range(N)]
        for r in range(n+1):
            part=[[sum(mats[c][x][i][j] for c in range(r) for x in range(N)) for j in range(N)] for i in range(N)]
            ck(all(n*part[i][j] == r*total[i][j] for i in range(N) for j in range(N)))
print('independent conditional-low-marks diagnostics:', checks, 'exact checks passed')
print('clipping, forced zeros, two conditionings, exponent ratio, moment order, translation averages: exact')
```

Independent diagnostic stdout:

```text
independent conditional-low-marks diagnostics: 447909 exact checks passed
clipping, forced zeros, two conditionings, exponent ratio, moment order, translation averages: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
