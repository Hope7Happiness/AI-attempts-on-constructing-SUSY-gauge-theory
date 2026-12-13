# Independent review of the exact high-mark erasure estimate

Issue #305, `overlap-adjoint-20261205`, adjoint overlap C14/C18 at D01.
Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator
Li Botao. Reviewed proof commit
`c30d35999db78839d1b34c5895180a59843394be`, parent
`a94594453e0ab895cce131fe1b29cb4eeee4c4ba`, tree
`db7ac03fb22330b394f1fe759d1ca29408c56c24`, against input main
`999fd6460215c329e1c815440620d8f3c0f4580d`.

**Conditional acceptance of the stated erasure estimate.** The parent-to-
commit diff adds only the proof and checker, and `git diff --check` is clean.
The submitted checker passes 248186 exact checks. An independent finite-list
check passes 6221 exact checks and directly tests the undivided success
identity, conditioning on the complete low set, the elementary-symmetric
conditional mean, and the exact without-replacement low-survival probability.
I find no blocking algebraic error in equations (1)--(6), in either count
regime, or in the exceptional-event normalization. The analytic conclusion is
conditional on the four pinned supplier notes.

## Immutable records and source pins

| Object or source | Git blob | SHA-256 of blob contents |
|---|---|---|
| `overlap_high_erasure_dec13.md` | `fbafc722157f96245a0c4b78a89f1f9b0b1594cf` | `36c2496e12eb48b47e19ab065ae3c803758907ff2e6939564bf04558ea6cab6f` |
| `check_overlap_high_erasure_dec13.py` | `38195db4061ec98be97b1031453d2f06409f4d42` | `cc958e3fbaafddb9c746d1b7536a40d429d2c5415d43f2511ad80bf93f1a86cf` |
| `overlap_unmarked_odds_dec13.md` | `b8bc54c582d47eb0aaa1e38544acca7911e98eb0` | `18fee66706d6f41035547dea11660627aec15fcca600efa2ac1f2d0dcf98b9a1` |
| `overlap_mark_erasure_dec13.md` | `7cd28252c95d233481f6ab1f811c5da79653c96b` | `4268744c5e2b850164c477f5f3f7feecbcaf717e64021ffec1fc61a9774baad6` |
| `overlap_adjacent_counts_dec13.md` | `c325d380806401cabe2d798b04bd8e2afb7a19ce` | `8bd9e166d6794935870818aed07da722c3e212d35738e6cf50387470514a0bd8` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |

The commit changes exactly the two named paths: 262 proof lines and 63
checker lines.

## Replay and independent check

The pinned checker was extracted from the reviewed tree and run with:

```text
python3 -I -B /tmp/check_overlap_high_erasure.py
Overlap high erasure: 248186 exact checks
```

The independent check was run as a self-contained Python program with the
following exact code:

```python
from itertools import combinations
from math import comb, prod
from fractions import Fraction

checks = 0
for n in range(1, 9):
    labels = range(n)
    values = (list(combinations((0, 1, 3, 4, 6, 12), n))
              if n <= 6 else [(4 if i % 3 else 6 for i in labels)])
    for value in values:
        v = tuple(value)
        if len(v) != n:
            continue
        high = {i for i, x in enumerate(v) if x > 3}
        low = set(labels) - high
        w = [((12 - x) // x if x > 3 else 0) for x in v]

        def mass(S):
            return prod((12-v[i]) if i in S else v[i] for i in labels)

        by = {j: list(combinations(labels, j)) for j in range(n + 1)}
        for j in range(n):
            for k in range(1, n - j + 1):
                C = Fraction(comb(j + k, k))
                for S in by[j]:
                    rhs = mass(set(S)) * sum(
                        prod(w[i] for i in T) for T in by[k]
                        if set(T).isdisjoint(S) and set(T) <= high) / C
                    lhs = sum(
                        mass(set(S) | set(T)) for T in by[k]
                        if set(T).isdisjoint(S) and set(T) <= high) / C
                    assert lhs == rhs
                    checks += 1

                for mask in range(1 << n):
                    Fset = {i for i in labels if mask >> i & 1}
                    if not Fset <= low:
                        continue
                    rows = [S for S in by[j] if set(S) & low == Fset]
                    if not rows:
                        continue
                    z = sum(mass(set(S)) for S in rows)
                    mean_num = sum(
                        mass(set(S)) * sum(
                            prod(w[i] for i in T) for T in by[k]
                            if set(T).isdisjoint(S)) for S in rows)
                    r = j - len(Fset)
                    H = sorted(high)

                    def elementary(d):
                        return sum(prod(w[i] for i in T)
                                   for T in combinations(H, d))

                    assert mean_num * elementary(r) == \
                        z * comb(r + k, k) * elementary(r + k)
                    checks += 1

                for initial in by[j + k]:
                    h = len(set(initial) & high)
                    if h >= k:
                        low_count = j + k - h
                        lhs = Fraction(comb(h, k), comb(j + k, k))
                        rhs = prod(1 - Fraction(low_count, j + k - t)
                                   for t in range(k))
                        assert lhs == rhs
                        checks += 1

print("independent high-erasure checks:", checks)
```

Observed output:

```text
independent high-erasure checks: 6221
```

The submitted checker additionally tests all exact-zero and unit-value cases,
free coefficient ratios, collision losses, and the finite product identity for
low survival. Neither checker certifies the volume-uniform analytic suppliers.

## 1. Count range, exact coefficients, and the target law

The proof fixes

$$
N=32\cdot3^i,\qquad V=N^4,\qquad
q=\frac{\log\beta}{\sqrt\beta},\qquad
\varepsilon=\frac{(\log\beta)^3}{\beta},\qquad
s=\beta^{-221/220}.
$$

It uses the exact quartet factorization

$$
\prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)]
=\sum_{0\le l\le3V}m^{2l}p_{2l},
\qquad P_{2l}=\int p_{2l}\,d\mu_\beta,
$$

and its free counterpart $p_{2l,\rm f}$. The range
$j\ge0$, $k\ge1$, $j+k\le j_{\rm f}(1/2)$ is explicit. The erasure begins
under the joint law at count $j+k$, chooses $k$ marked labels uniformly, and
accepts exactly when all chosen labels satisfy $v_i>q^2$. Failure and zero
weights remain in the original measure; no zero mode is deleted from the gauge
integral.

The claimed target is

$$
\left|\log\left(
\frac{P_{2j+2k}p_{2j,\rm f}}
     {P_{2j}p_{2j+2k,\rm f}}b_{j,k}\right)\right|
\le Ck\varepsilon,
\qquad
\|\rho_{j,k}-\pi_j\|_{\rm TV}\le\min(1,Ck\varepsilon).
$$

The normalization uses the actual physical coefficients $P_{2l}$ and the
exact free coefficients $p_{2l,\rm f}$, not an independent-Poisson or
replacement normalization.

## 2. Conditional low preservation and the two count regimes

On the common good event, call $v_i\le q^2$ low and write

$$
w_i=\begin{cases}(1-v_i)/v_i,&v_i>q^2,\\0,&v_i\le q^2.\end{cases}
$$

For a complete prescribed low set of size $f$, every zero low label is
included and every other low label is absent. This is the needed conditioning:
the remaining high list has fixed size $r=l-f$, so no interacting low label is
silently averaged into the high elementary symmetric sums. The good-event
bound gives $f\le C Vq^4$.

For $f\le l<j_{\rm f}(1/2)$, let $m_l$ solve
$j_{\rm f}(m_l)=l$. The proof states

$$
\left|\frac{(r+1)e_{r+1}}{Ve_r}-c_N(m_l)\right|\le C\varepsilon,
\qquad
\left|\frac{(l+1)p_{2l+2,\rm f}}
 {Vp_{2l,\rm f}}-c_N(m_l)\right|\le C\varepsilon,
$$

with $c_N(m_l)=l/(Vm_l^2)$ for $l>0$ and $c_N(0)=\alpha_N$. The first
ratio uses only the high list after the entire low set is held fixed. The
second ratio keeps all free odds, including free low labels. This distinction
is essential and is correctly maintained.

### Counts $l\le Vq^2$

For any $r\le l$ high choices, the deterministic removal estimate from the
unmarked-odds supplier leaves at least $cV$ available high weight. Successive
extension therefore proves $e_r,e_{r+1}>0$. The same high-label swap gives

$$
\Pr(i\in S\mid U)\le Cr\,\frac{w_i}{V}
$$

for a high label. Since

$$
\frac1V\sum_iw_i^2\le C\log\beta,
$$

the expected removed high weight per volume is at most
$C(l/V)\log\beta\le Cq^2\log\beta\le C\varepsilon$. The omitted free low
weight is at most $Cq^2$ per volume by the free thermal count and dyadic
summation, while the free comparison retains those low odds in the full
coefficient. Thus both lines of the displayed ratio estimate follow with the
same $C\varepsilon$ error.

### Counts $l>Vq^2$

Here $f\le CVq^4$ implies

$$
l-CVq^4\le r\le l,
\qquad
1-Cq^2\le\frac rl\le1
$$

for sufficiently large $N$. The proof compares the high-list Bernoulli means
at squared mass $m_l^2e^\tau$, $|\tau|\le1/2$. The interacting-to-free mean
error is at most $C(l\varepsilon+Vq^4)$, and the omitted low count contributes
at most $CVq^4$. At $	au=\pm C_0\varepsilon$, the means bracket
$r\pm20\sqrt r$ and lie between $r/2$ and $2r$. The required separation holds
because $l\varepsilon^2\ge Vq^2\varepsilon^2$ tends to infinity.

The conditional Bernoulli sum has consecutive support, log-concavity, and
variance at most its mean. The adjacent-probability argument therefore gives

$$
e_r,e_{r+1}>0,qquad
\left|\log\left(\frac{m_l^2e_{r+1}}{e_r}\right)\right|\le C\varepsilon.
$$

The free list is handled at count $l$ with no interacting mean error and the
same free coefficient ratio. Since $(r+1)/l$ lies between $1-Cq^2$ and
$1+Cq^2$, the high and full free ratios in the second display remain within
$C\varepsilon$ of $c_N(m_l)$. No finite interacting odds are assigned to a
low label.

## 3. Exact success density: equation (3)

For a proposed remaining set $S$ of size $j$, let $e_k(w_{S^c})$ be the
degree-$k$ elementary symmetric sum of the high weights outside $S$. The
factor identity

$$
(1-v_i)\mathbf1_{v_i>q^2}=v_iw_i
$$

holds also at zero and unit singular values. Summing the initial supersets
$S\cup T$, $|T|=k$, and dividing by the uniform choice factor
$\binom{j+k}{k}$ gives the exact finite-measure identity

$$
X_k=\frac{p_{2j,\rm f}}{p_{2j+2k,\rm f}}
       \frac{e_k(w_{S^c})}{\binom{j+k}{k}},
$$

and

$$
X_k\,d\pi_j
=\frac{P_{2j+2k}p_{2j,\rm f}}
        {P_{2j}p_{2j+2k,\rm f}},b_{j,k}\,d\rho_{j,k}.
$$

This is an identity of finite measures before any success probability or
coefficient positivity is established. Thus vacuum-null fibers and forced
zero marks do not cause an illicit division.

## 4. Conditional mean: equation (4)

After fixing the complete low set, the initial high set has size $r$. Under
the conditional size-$r$ high law, direct counting gives

$$
\mathbb E\left[e_k(w_{S^c})\mid U,\text{low set}\right]
=\binom{r+k}{k}\frac{e_{r+k}}{e_r}.
$$

Substitution into $X_k$ and telescoping over $h=0,\ldots,k-1$ gives exactly

$$
\prod_{0\le h<k}
\left[
\frac{(r+h+1)e_{r+h+1}}{Ve_{r+h}}
\frac{Vp_{2j+2h,\rm f}}
     {(j+h+1)p_{2j+2h+2,\rm f}}
\right].
$$

Every factor lies between $e^{-C\varepsilon}$ and $e^{C\varepsilon}$ by
the two count-regime estimates. Hence the conditional mean lies between
$e^{-Ck\varepsilon}$ and $e^{Ck\varepsilon}$, uniformly in the complete low
set, including the empty low set. This proves the good-event part of the
normalization without replacing fixed-size coefficients by independent
counts.

## 5. Exceptional coefficients and equation (5)

The proof correctly bounds the exceptional integral through the right side of
the finite-measure identity, rather than attempting to bound $X_k$ on a bad
field by a fieldwise ratio. The required coefficient prefactor satisfies

$$
\left|\log\frac{P_{2j+2k}p_{2j,\rm f}}
 {P_{2j}p_{2j+2k,\rm f}}\right|
\le C\left(Vs+\frac{\sqrt{kV}}{\beta}\right).
$$

For $j=0$, the matching mass is zero and the count probability at mass zero
is one in both the actual and free laws; the pressure factor itself is still
retained in the displayed coefficient ratio. For $j>0$, the coefficient-law
integer-mean bound supplies actual count probability at least $e^{-CVs}$ and
free count probability at least $1/(36V^2)$. The factors $m_l^{2l}$ cancel
between the two endpoints. The free derivative lower bound gives

$$
|m_{j+k}-m_j|\le C\sqrt{\frac{k}{V}},
$$

which yields the displayed prefactor estimate from the Lipschitz pressure
correction. For $k\le3V$, its second term is at most $CV/\beta$, and

$$
\frac{V}{\beta}\le\frac{Vq^2}{(\log\beta)^2},
$$

so this cost is bounded by $C Vq^2/(\log\beta)^2$, below the exceptional
exponent scale.

The common good-event complement has probability at most $e^{-Vq^2/3}$ in
each coefficient law. The $X_k$-integral over the bad set is bounded through
the original count-$j+k$ law and the prefactor, giving a bound at most
$e^{-Vq^2/4}$ for sufficiently large $N$. The good-set lower bound is
$1-e^{-Vq^2/3}$. Therefore

$$
-\log b_{j,k}\le C\left(k\varepsilon+Vs+\frac{\sqrt{kV}}{\beta}\right),
$$

and the first line of (1) follows. This also establishes positivity of the
success probability without dividing by a possibly zero coefficient.

## 6. Total variation and the two $k$ regimes

When $k\varepsilon$ is sufficiently small, the conditional high-weight sum
$X$ from the unmarked-odds supplier satisfies, outside a further conditional
event of probability at most

$$
2\exp\left[-cV\frac{(\log\beta)^5}{\beta^2}\right],
$$

the bounds $|X-c_N(m_j)|\le C\varepsilon$ and $X\ge c>0$. Sampling $k$
ordered labels with probabilities $w_i/(VX)$ gives

$$
\frac{k!e_k(w_{S^c})}{(VX)^k}
\in[1-Ck^2\log\beta/V,1].
$$

The collision estimate uses the supplied squared-weight sum and retains the
without-replacement nature of the erasure. The free denominator is controlled
at each count $j+h$ by the exact free coefficient ratio. Its variation obeys

$$
|c_N(m_{j+h})-c_N(m_j)|\le C\frac{h\log N}{V},
$$

because the free squared-odds sum is at most $CV\log N$ and the free mean
derivative is at least $cV$. Since $k\le1/\varepsilon$ in this regime and
$k\log N/V\le Ck\varepsilon$ for sufficiently large $N$, factorial
cancellation gives $|X_k-1|\le Ck\varepsilon$ on the good subevent.

On the rest of the good gauge event, the total high-weight bound and the
positive denominator give $X_k\le C_1^k$. Because
$1/\varepsilon$ is smaller than
$V(\log\beta)^5/\beta^2$, this contribution is absorbed by the displayed
conditional tail. The bad gauge event is handled by the exceptional estimate
above. Thus

$$
\mathbb E_{\pi_j}|X_k-1|\le Ck\varepsilon.
$$

Normalizing the finite-measure identity gives

$$
\|\rho_{j,k}-\pi_j\|_{\rm TV}\le Ck\varepsilon,
$$

and the trivial bound by one supplies the stated minimum.

For the additional large-$j$ lower bound, if
$j\ge2C_2Vq^4$, every good initial set has at most $C_2Vq^4$ low marks.
The exact without-replacement probability that all $k$ chosen marks are high
is at least

$$
\prod_{0\le h<k}
\left(1-\frac{C_2Vq^4}{j+k-h}\right)
\ge
\exp\left[-2C_2Vq^4\log\left(1+\frac{k}{j}\right)\right].
$$

The first inequality uses $\log(1-x)\ge-2x$ with each fraction at most
$1/2$, and the second is the decreasing-reciprocal integral over $[j,j+k]$.
Multiplication by the good-field probability gives the stated lower bound for
$b_{j,k}$. At $j=0$, the proof correctly makes no order-one low-survival claim;
only the extensive coefficient-law cost remains.

## Limitations

The result does not independently prove the unmarked-odds geometric event,
the adjacent-count mean and support estimates, the coefficient-law pressure
and integer-mean bounds, or the exceptional-event transfer. The finite tests
certify exact finite-list algebra, not these volume-uniform analytic inputs.

The conclusion is a conditional erasure comparison. It does not establish a
massless physical normalization, a terminal high-mark fraction at all orders,
or charged terminal saturation. In particular, the $j=0$ case has no claimed
order-one probability of avoiding every low mark.

## Verdict

The proof is reproducible at commit
`c30d35999db78839d1b34c5895180a59843394be`. I find no blocking error in the
exact free factors, conditional low-set preservation, support and positivity
argument, good-event product normalization, exceptional coefficient control,
or the total-variation conclusion. I accept the stated high-mark erasure
estimate conditionally on the pinned supplier results and their common
good-event bounds.

Signed by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao.
