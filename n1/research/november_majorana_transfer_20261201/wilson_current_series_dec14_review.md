# Technical review: the complete Wilson current series with all collision orders

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 at D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof consistently combines isolated temporal placements with joint relative-slice treatment of every nonisolated collision interval. The reserve lengths, thermal Schatten powers, Hilbert-chain summation, short-gap count, and factorial series majorant are algebraically valid. The submitted checker passes 106,427 exact checks; the independent diagnostic below passes 29,889,667 exact checks.

The result is conditional on the pinned two-sided-time, temporal-placement, static-multiplicity, static-frame, and sheet-roster inputs. It does not prove the physical \(a^{-7/2}\) rescaling, tuned Ward sign, or continuum hierarchy.

I wrote neither reviewed file. The static parent is treated as an external dependency; `/root/overlap_review` is separately reviewing it. I supplied no part of the static parent proof.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed commit | `ec01dc3cf2112d6ea845aab691614cf81a8eabcd` |
| Reviewed tree | `9a1ca4077f25b0b85af358f44d6e9ff60201927d` |
| Parent | `ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7` |
| Parent tree | `de0705a4c63ed0918bdae6569caeb46df3a4b6cc` |
| Input main | `dce5cbed193068201e59df987be8b00d3a56507c` |
| Input-main tree | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_current_series_dec14.md` | `9bad20a79f500ee8c433562bf0dccec5d6111cd0` | `1ba2f66bf86a15664b2b4b63f31d3e1f920294bd096cccd527135c45f4a40db1` |
| `check_wilson_current_series_dec14.py` | `d3f7b8c60a5a397a61b836ded42464bf23acfd6d` | `59550adf2b4fb5e1ef2028a3f6d4d5d2dd6415a168976ef56ad703d72f1a123b` |

## Pinned source files

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `../joint65_20261211/wilson_two_sided_time_dec12_second.md` | `1eb269bd52c98777aa073a07a9537a12ea0fdc54` | `780ad1c046f396bbb8060cf411b63b38867258125b4187ecaa1f69a0b56600e2` |
| `wilson_static_multiplicity_dec14.md` | `73ac4a4f1886bb37da757ee6214bab6a91dc2544` | `b2acaeb88ecf22c370b6213061cae2aa258bef252da7f96577e6cd1651c0674e` |
| `../joint65_20261211/wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` | `92cfd106e3bfe297824d46894ccd58dce750c02d0650321256f7e5fc62c0ac8e` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` | `82a384c440d23b46ef261c02bab270ef02d7d8621b8519d0c618eb022a43eade` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |

## Direct calculation

For an isolated center with adjacent gaps \(d_{i-1},d_i\ge3\), the reserved transfer lengths obey, for offsets \(u,v\in\{0,1,2\}\),
$$
3(2d_i+v-u)\ge4d_i,\qquad
3(2d_i-2-u)\ge2d_i,\qquad
3(2d_i-4+v)\ge2d_i\ge6.
$$
Thus each isolated placement has two valid reserved sides of length at least one. With
$$
q_i=\frac{3N}{d_{i-1}+d_i},
$$
the two reserved thermal powers are \(d_{i-1}/(3N)\) and \(d_i/(3N)\). Their sum is \(1/q_i\), so the Schatten exponent (index) is \(q_i\). If \(q_i\le\beta\), the two-sided source applies at exactly that index. If \(q_i>\beta\), the proof spends one right power \(1/N\), which is available because \(d_i\ge3\), and leaves the unused positive powers for the remaining Hölder factors. The inverse exponents sum to one.

The resulting isolated/nonisolated row bound is
$$
|A|
\le
(C_\delta\beta^{1/2+\delta/4})^a C^{k-a}
\prod_{i\ \mathrm{isolated}}
\min\left\{\sqrt\beta,\sqrt{\frac{3N}{d_{i-1}+d_i}}\right\}.
$$
No derivative crosses a relative matrix belonging to a nonisolated interval: the private temporal bond and its two half-convolutions remain on the isolated transition.

The manuscript's close-pair proof uses the Hilbert matrix, not a weighted AM–GM reduction. With normalized counting and \(x=d/N\), let
$$
(Hf)(x)=\frac1N\sum_{e=1}^N\frac{f(e/N)}{x+e/N}.
$$
For \(0<\theta<1\), the decreasing right sum and the integral give
$$
(Hx^{-\theta})(x)
\le x^{-\theta}\int_0^\infty\frac{u^{-\theta}}{1+u}\,du
=\frac{\pi}{\sin(\pi\theta)}x^{-\theta}.
$$
At \(\theta=1/2\), the symmetric weighted Schur/Cauchy–Schwarz estimate gives \(\|H\|_{2\to2}\le\pi\). Therefore a run of \(r\) consecutive variables with \(r-1\) neighboring kernels costs at most \(\pi^{r-1}\). If variable \(j\) is restricted to \(x\le\epsilon\), factor the run at \(j\):
$$
\frac1N\sum_{d\le\epsilon N}
(H^{j-1}1)(d/N)(H^{r-j}1)(d/N)
\le
\left(\frac{\pi}{\sin(\pi\theta)}\right)^{r-1}
\frac{\epsilon^{1-2\theta}}{1-2\theta}.
$$
This is the manuscript's §§3–4 long-run factorization and gives a fixed close-pair power by choosing, for example, \(\theta=1/4\), independently of \(k\). For clarity, the weighted AM–GM shortcut would instead give \(\epsilon^{1/(k-1)}\) at \(p=2\); it is insufficient and is not used as the proof of (2).

For short gaps, if \(h\) of the first \(k-1\) gaps are short, every nonisolated label is incident to a short gap and \(a\le2h\). Hence
$$
\beta^{(1+\delta/2)a}\le\beta^{(2+\delta)h}.
$$
The exact short-gap majorant is
$$
\sum_{h=1}^{k-1}\binom{k-1}{h}
 b^h(3\pi)^{k-1-h}
\le
(k-1)b(3\pi+b)^{k-2},
\qquad
b=\frac{3\beta^{2+\delta}}N.
$$
The \(\beta/\log N\) compactness makes \(b\) uniformly bounded, so the remaining \(k\)-dependence is absorbed into \(C_\delta^k\).

Finally, \(M_k(\mathrm{all})\le k!C_\delta^k\) gives
$$
\sum_{k\ge2}\frac{|z|^k}{k!}\sqrt{M_k(\mathrm{all})}
\le
\sqrt2\,e^{C_\delta|z|^2}.
$$
The fixed-order sheet-roster limit makes every nonconstant coefficient tend to zero, and this majorant supplies locally uniform convergence on bounded \(z\)-disks.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–2 | The complete color/Berezin static multiplicity and relative-slice comparison is a pinned supplier, not independently reproved by this commit. | P1 |
| G2 | G-THM | §§1–2 | The two-sided thermal Schatten endpoint, all-\(q\) moment, and temporal placement identities are inherited inputs. | P1 |
| G3 | G-SCOPE | §5 and conclusion | The result controls the bare normalized ordered series. It does not establish the physical \(a^{-7/2}\) rescaling, tuned Ward sign, or continuum hierarchy. | P1 |

No P0 algebraic contradiction was found.

## Audit coverage and spot checks

Input file: `wilson_current_series_dec14.md`. I checked all displayed equation groups in §§1–5, including the three tagged groups in §1 and the tagged groups in §§2–5. Direct finite checks cover cyclic seams, mixed intervals, all tested thermal exponents, the chain powers, labelled tuples, and the complete factorial majorant.

Highest-risk dependencies are G1 and G2. The repair order is: certify the static multiplicity donor for the complete joint word; certify the two-sided thermal/placement inputs; only then promote the final series to a physical continuum statement.

## Submitted checker replay

```sh
git show ec01dc3cf2112d6ea845aab691614cf81a8eabcd:n1/research/november_majorana_transfer_20261201/check_wilson_current_series_dec14.py | python3 -I -B -
```

```text
Wilson current series: 106,427 exact checks passed
```

## Independent diagnostic

Source: `work/independent_wilson_current_series_dec14.py`.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, product
from math import comb, factorial

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


# Exact reserve inequalities for all half-step placements and both directions.
for d in range(3, 101):
    for u, v in product(range(3), repeat=2):
        check("isolated reserve", 3 * (2 * d + v - u) >= 4 * d)
        check("left reserve", 3 * (2 * d - 2 - u) >= 2 * d)
        check("right reserve", 3 * (2 * d - 4 + v) >= 2 * d >= 6)


# Cyclic intervals around nonisolated labels: no isolated three-slice block
# is swallowed by the relative interval union, including the seam.
for k in range(2, 9):
    for gaps in product(range(1, 8), repeat=k):
        N = sum(gaps)
        if N < 4 or gaps[-1] != max(gaps):
            continue
        starts = tuple(accumulate(gaps, initial=0))[:-1]
        isolated = [min(gaps[i - 1], gaps[i]) >= 3 for i in range(k)]
        covered = {(x + j) % N for i, x in enumerate(starts)
                   if not isolated[i] for j in (-1, 0, 1)}
        check("isolated disjoint", all((starts[i] + j) % N not in covered
                                        for i in range(k) if isolated[i]
                                        for j in (-1, 0, 1)))
        check("interval budget", 3 * len(covered) +
              sum(gaps[i - 1] + gaps[i] for i in range(k) if isolated[i]) <= 3 * N)
        h = sum(g < 3 for g in gaps[:-1])
        check("short incidence", k - sum(isolated) <= 2 * h)
        check("largest gap", N <= k * gaps[-1])
        if len(covered) < N:
            for direction in (-1, 1):
                for i in range(k):
                    if not isolated[i]:
                        continue
                    edge = gaps[i if direction == 1 else i - 1]
                    nxt = (i + direction) % k
                    free = 0
                    while free < N:
                        site = (starts[i] + direction * (free + 1)) % N
                        if site in covered or site == starts[nxt]:
                            break
                        free += 1
                    check("transfer gap", free == edge - (1 if isolated[nxt] else 2))
                    check("transfer reserve", 3 * free >= edge * (1 + isolated[nxt]))


# Mixed isolated/nonisolated thermal powers. Reserved halves sum to the
# allocated gap, and a positive rho power has its reciprocal Schatten index.
for N in range(9, 65):
    for k in range(2, min(7, N + 1)):
        for gaps in product(range(1, 6), repeat=k):
            if sum(gaps) != N or gaps[-1] != max(gaps):
                continue
            isolated = [min(gaps[i - 1], gaps[i]) >= 3 for i in range(k)]
            powers = []
            for i in range(k):
                if isolated[i]:
                    powers.extend((F(gaps[i - 1], 3 * N), F(gaps[i], 3 * N)))
            check("power budget", sum(powers) <= 1)
            for p in powers:
                check("positive power", p >= F(1, N))
                q = 1 / p
                check("Schatten index", q >= 1)


# Finite rational Hilbert chains with the same pi minorant used by the proof.
pi_upper = F(157, 50)
for n in range(1, 28):
    H = [[F(1, d + e + 2) for e in range(n)] for d in range(n)]
    vectors = [[F(1)] * n]
    for _ in range(10):
        vectors.append([sum(a * b for a, b in zip(row, vectors[-1])) for row in H])
    for r in range(1, 11):
        value = sum(vectors[r - 1]) / n
        check("chain power", value <= pi_upper ** (r - 1))
        for j in range(r):
            partial = F(0)
            for b, (left, right) in enumerate(zip(vectors[j], vectors[r - j - 1]), 1):
                partial += left * right / n
                check("chain split", partial * partial <= 4 * F(b, n) * (2 * pi_upper ** 2) ** (r - 1))
            check("chain symmetry", partial == value)


# Exact labelled-tuple normalization after choosing a largest cyclic gap.
for N in (3, 4, 5, 6, 7):
    for k in range(2, 7):
        counts = Counter()
        for times in product(range(N), repeat=k):
            order = sorted(range(k), key=lambda i: (times[i], i))
            gaps = [times[b] - times[a] for a, b in zip(order, order[1:])]
            gaps.append(N + times[order[0]] - times[order[-1]])
            shift = gaps.index(max(gaps)) + 1
            gaps = gaps[shift:] + gaps[:shift]
            order = order[shift:] + order[:shift]
            starts = list(accumulate(gaps[:-1], initial=times[order[0]]))
            check("label reconstruction", all(times[a] == x % N for a, x in zip(order, starts)))
            counts[tuple(gaps[:-1])] += 1
            check("least gap", min(gaps[:-1]) == min((times[a] - times[b]) % N
                                                       for a in range(k) for b in range(k) if a != b))
        check("tuple normalization", sum(counts.values()) == N ** k)
        check("order multiplicity", max(counts.values()) <= N * factorial(k))


# Exact factorial-majorant algebra, including the short-gap binomial sum.
for k in range(2, 45):
    for b in (F(0), F(1, 127), F(7, 5), F(31)):
        x = F(66, 7)
        total = sum(comb(k - 1, h) * b ** h * x ** (k - 1 - h)
                    for h in range(1, k))
        check("short sum identity", total == (x + b) ** (k - 1) - x ** (k - 1))
        check("short sum bound", total <= (k - 1) * b * (x + b) ** (k - 2))
    check("geometric series", sum(F(1, 2 ** i) for i in range(k + 1)) == 2 - F(1, 2 ** k))
    # The Cauchy-Schwarz exponential majorant uses the exact factorial series.
    check("factorial majorant", sum(F(2 ** i, 1) / factorial(i) for i in range(k + 1)) <= 3 ** k)


print(dict(hits))
print("Independent Wilson current series:", sum(hits.values()), "exact checks passed")
```

Verbatim stdout:
```text
{'isolated reserve': 882, 'left reserve': 882, 'right reserve': 882, 'isolated disjoint': 1419757, 'interval budget': 1419757, 'short incidence': 1419757, 'largest gap': 1419757, 'transfer gap': 11844490, 'transfer reserve': 11844490, 'power budget': 5614, 'positive power': 25888, 'Schatten index': 25888, 'chain power': 270, 'chain split': 20790, 'chain symmetry': 1485, 'label reconstruction': 219299, 'least gap': 219299, 'tuple normalization': 25, 'order multiplicity': 25, 'short sum identity': 172, 'short sum bound': 172, 'geometric series': 43, 'factorial majorant': 43}
Independent Wilson current series: 29889667 exact checks passed
```

The independent diagnostic is finite rational evidence, not a proof of the infinite-volume theorem or of the pinned suppliers.

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
