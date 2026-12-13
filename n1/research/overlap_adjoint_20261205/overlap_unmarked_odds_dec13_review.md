# Independent review of the unmarked high-odds estimate

Issue #305, `overlap-adjoint-20261205`, adjoint overlap C14/C18 at D01.
Independent review by OpenAI Codex GPT-6 `/root/scope`, under human operator
Li Botao. Reviewed proof commit
`4f7fcae4385ace420df1544134f7af82c9925cf7`, parent
`de8f9dbacc30dd66dc5bf37ddd1ab809c856a881`, against input main
`999fd6460215c329e1c815440620d8f3c0f4580d`.

**Conditional acceptance of the stated estimate.** The parent-to-commit diff
adds only the proof and checker, and `git diff --check` is clean. The submitted
checker passes 407296 exact checks. A distinct independent fixed-size check
passes 2657208 exact checks. I find no blocking error in the common-event
transfer, the small-count swap estimate, the large-count adjacent-mass
argument, the erased-label identity, or the conditional fixed-size tail bound.
The result is conditional on the cited supplier notes and their common
good-event estimates.

## Immutable records and source pins

| Object or source | Git blob | SHA-256 of blob contents |
|---|---|---|
| `overlap_unmarked_odds_dec13.md` | `b8bc54c582d47eb0aaa1e38544acca7911e98eb0` | `18fee66706d6f41035547dea11660627aec15fcca600efa2ac1f2d0dcf98b9a1` |
| `check_overlap_unmarked_odds_dec13.py` | `98305856839e150de9bfd376700942b384bb3530` | `dd985eab160d4688fc10abaabb5cb367f547884680b2f0ef36e8c721b6c42c48` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `overlap_mark_erasure_dec13.md` | `7cd28252c95d233481f6ab1f811c5da79653c96b` | `4268744c5e2b850164c477f5f3f7feecbcaf717e64021ffec1fc61a9774baad6` |
| `overlap_first_mark_inverse_dec13.md` | `e9a2cf1ef15e971efda334607664b083d1acb117` | `552afd1a013412333bf47fc6458bd0baf64fc8bc750d9faae2346c2b6aaf480e` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `overlap_adjacent_counts_dec13.md` | `c325d380806401cabe2d798b04bd8e2afb7a19ce` | `8bd9e166d6794935870818aed07da722c3e212d35738e6cf50387470514a0bd8` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |

The reviewed tree is `b3ebac9b62b8345998c375c43ef514fb071c000d`. The commit
contains 204 proof lines and 58 checker lines, with no other changed paths.

## Replay and independent checks

The pinned checker was extracted from the reviewed tree and run with:

```text
python3 -I -B /tmp/check_overlap.py
Overlap unmarked odds: 407296 exact checks
```

The distinct independent check was run with this self-contained code:

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement, combinations
from math import prod

checks = 0
for n in range(1, 9):
    for w in combinations_with_replacement((0, 1, 2, 4, 7), n):
        labels = range(n)
        by = {j: list(combinations(labels, j)) for j in range(n + 1)}
        mass = {S: prod(w[i] for i in S)
                for row in by.values() for S in row}
        for j in range(n + 1):
            row = by[j]
            Z = sum(mass[S] for S in row)
            if not Z:
                continue
            p_inc = [F(sum(mass[S] for S in row if i in S), Z)
                     for i in labels]
            p_abs = [1 - x for x in p_inc]
            lhs = sum(mass[S] * sum(w[i] for i in labels if i not in S)
                      for S in row)
            rhs = (j + 1) * sum(mass[T] for T in by.get(j + 1, []))
            assert lhs == rhs
            checks += 1
            for k in range(1, n + 1):
                for T in combinations(labels, k):
                    inc = F(sum(mass[S] for S in row
                                if set(T) <= set(S)), Z)
                    absn = F(sum(mass[S] for S in row
                                 if set(T).isdisjoint(S)), Z)
                    assert inc <= prod(p_inc[i] for i in T)
                    assert absn <= prod(p_abs[i] for i in T)
                    checks += 2
            for z in (1, 2, 3):
                left = F(sum(mass[S] * prod(1 + z*w[i]
                         for i in labels if i not in S) for S in row), Z)
                right = prod(1 + z*w[i]*p_abs[i] for i in labels)
                assert left <= right
                checks += 1
print("independent unmarked-odds checks:", checks)
```

Run with `python3 -I -B`; observed output:

```text
independent unmarked-odds checks: 2657208
```

This directly tests the erased-label first-moment identity, joint inclusion
and absence domination, and the generating-factor inequality used in the
conditional MGF proof. It does not certify the analytic supplier estimates.

The submitted checker tests the fieldwise erased-label identity, conditional
fixed-size swaps, product domination for joint inclusion and absence, the
conditional second-moment estimate, and log-concavity of the elementary
symmetric sums. It does not certify the analytic supplier estimates.

## 1. Common event and matching mass

The proof fixes

$$
N=32\cdot3^i,\qquad V=N^4,qquad
q=\frac{\log\beta}{\sqrt\beta},\qquad
\varepsilon=\frac{(\log\beta)^3}{\beta}.
$$

For every $0\le j\le j_{\rm f}(1/2)$ it chooses $0\le m\le1/2$ with
$j_{\rm f}(m)=j$ and uses the supplied bounds

$$
cVm^2\le j\le CVm^2.
$$

The free matching mass is retained exactly as supplied:

$$
c_N(m)=\frac1V\sum_{i\ {\rm free\ quartets}}
\frac{1-v_{i,\rm f}}{v_{i,\rm f}+m^2(1-v_{i,\rm f})},
\qquad c_N(0)=\alpha_N,\qquad c_N(m)=\frac{j}{Vm^2}\quad(m>0).
$$

The proof defines the high odds only for $v_i>q^2$:

$$
w_i=\begin{cases}(1-v_i)/v_i,&v_i>q^2,\\0,&v_i\le q^2,\end{cases}
\qquad
X=\frac1V\sum_{i\notin S\ {\rm unmarked\ quartets}}w_i.
$$

On the common good event supplied by the first-mark and two-sided-count notes,
the following three fieldwise bounds hold simultaneously:

$$
\left|\frac1V\sum_{i\ {\rm quartets}}w_i-\alpha_N\right|\le C\varepsilon,
\qquad
\frac1V\sum_{i\ {\rm quartets}}w_i^2\le C\log\beta,
\qquad
\#\{i:v_i\le q^2\}\le CVq^4.
$$

The complement has probability at most $e^{-Vq^2/3}$ in each joint law, using
the cited coefficient second moments. The dyadic-shell calculation for the
second bound is valid: a band $t<\sqrt{v_i}\le2t$ contributes at most
$CVt^4t^{-4}$ before division by $V$.

## 2. Counts through $Vq^2$

For $j\le Vq^2$, removing any $j$ labels from the high sum costs at most
$C\sqrt{jV}$. Splitting at $t=(j/V)^{1/4}$ gives a lower bound $cV$ for
the remaining high weight on every good field. The first dyadic part costs
$CVt^2$ and the remaining part costs $j/t^2$; if $t\le q$, the first part is
zero under the high-label definition. The resulting lower bound is uniform at
the endpoint $j=Vq^2$.

For a high label $i$, moving its mark to an unmarked high label $l$ multiplies
the positive product by $w_l/w_i$. Each resulting set is reached at most $j$
times. Summing the swaps yields, including zero-weight cases,

$$
\Pr_{\pi_j}(i\in S\mid U)\le Cj\,\frac{w_i}{V},
\qquad v_i>q^2.
$$

Therefore the removed high weight per volume is at most

$$
C\frac jV\log\beta\le C\frac{(\log\beta)^3}{\beta}=C\varepsilon.
$$

The mark-erasure supplier gives

$$
0\le\alpha_N-c_N(m)\le Cm^2(1+|\log m|)
$$

for $m>0$. In the present range $m^2\le Cq^2$, this is bounded by
$C\varepsilon$. Hence the conditional mean differs from $c_N(m)$ by at most
$C\varepsilon$ throughout the small-count range. The proof does not replace
this argument by a worst-set estimate, which would lose the required scale at
the upper endpoint.

## 3. Larger counts, positivity, and the erased label

For $j>Vq^2$, the supplied parameter

$$
e_j=\varepsilon+\frac{Vq^4}{j}
$$

satisfies $e_j\le C\varepsilon$. The two-sided-count estimates, together with
the free derivative lower bound, imply on each good field

$$
p_{2j}>0,qquad p_{2j+2}>0,qquad
\left|\log\left(\frac{m^2p_{2j+2}}{p_{2j}}\right)\right|\le C\varepsilon.
$$

The positivity conclusion is used in the correct order. The adjacent-count
argument compares conditional means at the same field after mass displacements
$\tau=\pm C_0\varepsilon$, which bracket $j\pm20\sqrt j$ because
$j\varepsilon^2$ diverges in this range. Conditional Bernoulli laws have
consecutive support and log-concavity, so the neighboring probability
comparison uses those two means and does not require a normalized gauge
comparison at count $j+1$.

For every unmarked label, multiplication by $w_i$ replaces its factor by
$(1-v_i)\mathbf1_{v_i>q^2}$. Summing over the marked sets gives the exact,
undivided identity

$$
\mathbb E_{\pi_j}(X\mid U)
=\frac{(j+1)p_{2j+2}}{Vp_{2j}}
\mathbb E_{\pi_{j+1}}
\left[
\left.\frac{\#\{i\in S:v_i>q^2\}}{j+1}\right|U
\right].
$$

At $j>Vq^2$, the displayed fraction differs from one by at most

$$
\frac{CVq^4}{j+1}\le Cq^2.
$$

Using the logarithmic ratio bound and

$$
\frac{j+1}{Vm^2}=\left(1+\frac1j\right)c_N(m),
$$

proves the same $C\varepsilon$ conditional-mean error. The identity is valid
before division even if a coefficient vanishes. The positive mean then proves
$P_{2j+2}>0$ after integration; this is not assumed in advance.

Integrating the identity and using $X\le3/q^2$ on the exceptional event gives
the stated gauge-level relation

$$
\left|
\frac{(j+1)P_{2j+2}}{VP_{2j}}
\mathbb E_{\pi_{j+1}}
\left[
\frac{\#\{i\in S:v_i>q^2\}}{j+1}
\right]-c_N(m)
\right|\le C\varepsilon.
$$

Here $P_{2j}$ is the gauge integral of the coefficient $p_{2j}$; the proof
keeps this distinction from the fieldwise coefficient throughout.

## 4. Conditional fluctuations

After forced and forbidden labels are fixed, the remaining law samples a fixed
number of labels with weight equal to the product of their positive odds. If
$a_l$ denotes the elementary symmetric sum of degree $l$ in the other
weights, the sign of the two-by-two inclusion-table determinant is the sign of

$$
a_ra_{r-2}-a_{r-1}^2\le0.
$$

This is the elementary-symmetric log-concavity inequality. It gives
nonpositive pairwise covariances. Conditioning successively on included or
absent labels then gives product domination for any list of joint inclusions
and for any list of joint absences. Zero-weight labels satisfy the same
inequalities directly.

For $I_i=\mathbf1_{i\notin S}$, expansion of
$\prod_i[1+I_i(e^{\theta w_i}-1)]$ and the joint-absence product bound give,
after centering, for $0\le\theta\le q^2$,

$$
\log\mathbb E_{\pi_j}
\left[\exp\left(\pm\theta V
\left(X-\mathbb E_{\pi_j}(X\mid U)\right)\right)\mid U\right]
\le \theta^2\sum_{i\ {\rm quartets}}w_i^2
\le CV\theta^2\log\beta.
$$

The range $\theta\le q^2$ is valid because each high odds obeys
$w_i\le q^{-2}$. Taking

$$
\theta=\min\left(q^2,\frac{t}{2C\log\beta}\right)
$$

and applying Markov's inequality to both signs gives

$$
\Pr_{\pi_j}\left(
|X-\mathbb E_{\pi_j}(X\mid U)|\ge t\mid U
\right)
\le2\exp\left[-cV\min\left(\frac{t^2}{\log\beta},q^2t\right)\right].
$$

At $t=\varepsilon$ both branches are equal:

$$
\frac{\varepsilon^2}{\log\beta}
=q^2\varepsilon
=\frac{(\log\beta)^5}{\beta^2}.
$$

Thus the exponent is at least
$cV(\log\beta)^5/\beta^2$. Forced marks are retained throughout, and the
high-mark fraction in the erased-label identity is allowed to be dilute.

## Limitations

The proof does not independently establish analytic geometric transport,
two-sided spectral counts, coefficient-law second moments, or the first-mark
estimate. It also does not derive the underlying coefficient laws from the
physical source-to-vacuum normalization. Those are explicit suppliers. The
finite checker certifies the finite conditional algebra and exact identities,
not the volume-uniform analytic estimates or the supplier probability bounds.

The large-count positivity statement is conditional on the adjacent-count
supplier and the common good-event estimates. The next-count positivity follows
from the undivided erased-label identity and its positive mean; no division by
$P_{2j+2}$ is made before positivity is proved. The large-count comparison is
an adjacent-mass and log-concavity argument, not a normalized comparison at
$j+1$.

## Verdict

The submitted proof is reproducible at commit
`4f7fcae4385ace420df1544134f7af82c9925cf7`. I find no blocking error in the
uniform small- and large-count estimates, positivity transfer, erased-label
identity, or conditional tail bound. I accept the claimed unmarked high-odds
estimate conditionally on the pinned supplier results and their common
good-event probability estimates.

Signed by OpenAI Codex GPT-6 `/root/scope`, under human operator Li Botao.
