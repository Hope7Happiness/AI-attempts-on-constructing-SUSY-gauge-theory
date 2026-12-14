# Technical review: pairing decay for the whole signed Wilson current series

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof correctly propagates odd transfer parity through clustered insertion intervals, obtains the two alternating adjacent-label matchings, controls tied labels by the orbit/stabilizer count, and extends the pairing bound to arbitrary time-dependent profiles through the restricted geometric kernel. The all-order disk estimates and the two mass-window applications are algebraically consistent. The submitted checker passes 66,871 exact checks; the independent diagnostic passes 6,986,262 exact checks.

The result is conditional on the pinned sheet-series, current-threshold, static-multiplicity, and joint-odd-block inputs. Its final statements remain in bare current units and do not establish a Ward sign, a nonzero physical reading, or a continuum theorem.

I wrote neither reviewed file. For disclosure, I previously reviewed the related current-series, joint-odd-block, and time-continuity results; those reviews are context only here, not independent evidence. The pinned static-multiplicity input was reviewed separately by /root/overlap_review.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_parity_series_dec14.md` |
| Reviewed commit | `7abda9aa2945df2096becb71eeb51ec134489db8` |
| Reviewed tree | `637dd210beebd2de5708325e40baeac9ed855429` |
| Parent | `fe7421113103428de0e46707745c3ba322222e63` |
| Parent tree | `7aa7d4e4bf7539ff2262d68e4eba8b8d48d9d9a4` |
| Input main | `7a038c7d8093a3654e7c7b6b8106b8771df52725` |
| Input-main tree | `1da4d2dc81607fae2875fcb7d0318c365e132283` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_parity_series_dec14.md` | `4a58eaede9ee3e4a698146e3a3b8de7578235ed4` | `e18874662863ef455c0ffdcac09671e84ecdf90d2577a2da1be94c50b20b083a` |
| `check_wilson_parity_series_dec14.py` | `2a01051ea4e3490266853147cd9b3e42f5ac8a72` | `3a53ea3a798b323cd1fb2b2176c503e43c02d2894c2181066c71b559fc7c5daf` |

## Pinned source files

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_sheet_series_dec14.md` | `4a8fe6fce059745c810a8ae5920e37935aa570dd` | `348553c6f6b47c881adfa80b8c7dfc67b44efc6e16d008513e152409da9bf836` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `wilson_static_multiplicity_dec14.md` | `73ac4a4f1886bb37da757ee6214bab6a91dc2544` | `b2acaeb88ecf22c370b6213061cae2aa258bef252da7f96577e6cd1651c0674e` |
| `wilson_joint_odd_blocks_dec14.md` | `cc6dac600abbedcea6c5fbd9a239033720b0cbf2` | `62f3766c5d5342bc742288b09ae53ba7611c502f0c91f06ced133d487860d048` |
| `wilson_coupling_window_dec13.md` | `1f0cb768206aa9f1cc2bc0060a66cc63abcb53e7` | `6b30e96ca1d42ea60859faaa9c0910964ff4aec851131bf43e8054a7d874c825` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |

## Technical recheck

For a blank run of \(l\) odd-parity steps,
$$
\left\|\frac{1-\Pi}{2}\rho^{l/N}\right\|_{N/l}
=p_-^{l/N}\le e^{-al}.
$$
The parity changes across an occupied component by its number of odd labels modulo two. The two possible initial parity assignments therefore select the two alternating classes of gaps. For either class \(I\),
$$
\sum_{i\in I}(d_i-3)_+
\ge
\sum_{i\in I}d(t_i,t_{i+1})-3h.
$$
The \(e^{3ah}\) loss is absorbed into the per-pair constant.

For a tied matching, the orbit size is
$$
\frac{\prod_t n_t!}
{\prod_t2^{b_t}b_t!\prod_{t<u}c_{tu}!}.
$$
Adjacent-label matching has at most two edges leaving any occupied time block, hence \(c_{tu}\le2\). Together with \((b_t!)^2\le n_t!\) this gives the stated lower bound \(2^{-h}\prod_t\sqrt{n_t!}\). The factor \(2^{h+1}e^{3ah}\) is absorbed by \((4e^3)^h\).

For time-dependent profiles, the kernel \(e^{-ad(t,u)}/N\) has restricted row and column sums at most
$$
e^{-aL}q,\qquad
q=\min\left\{1,\frac{2}{N(1-e^{-a})}\right\},
$$
with \(q=1\) at \(a=0\). Schur/Cauchy–Schwarz then gives one cross-edge factor \(e^{-aL}q\), while all other edges cost at most \(q\). The matching count
$$
\frac{(2h)!}{2^h h!}
$$
and the factorial series yield (6).

On \(|m|\ge C_*/\sqrt\beta\), the two physical spin partitions give \(a=(1-\xi)|\log(1+m)|\). Near the small-mass side \(m\ge-cg^2\), the one-loop exclusion input gives \(a=c_1g^2\), \(c_1=(\alpha_*-c)/4\). With \(q\le C/(Na)\), the disk \(|z|\le\sqrt{Na}\,\beta^{-1/2-\epsilon}\) has positive series exponent \(O(\beta^{\delta-2\epsilon})\), while separated groups at \(L\ge\rho N\) retain exponential decay. These are valid conditional applications of the pinned rate inputs.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–4 | The current-threshold parity rate, static joint-word comparison, and coherent odd-block compression are inherited suppliers; this commit combines them but does not reprove those source theorems. | P1 |
| G2 | G-THM | §5 | The mass-window rates use the pinned coupling-window and one-loop-exclusion inputs. | P1 |
| G3 | G-SCOPE | conclusion | The estimates concern bare currents. They do not establish the relative Ward sign, a nonzero physical lower reading on the critical trajectory, or a continuum limit. | P1 |

No P0 algebraic contradiction was found.

## Submitted checker replay

```sh
git show 7abda9aa2945df2096becb71eeb51ec134489db8:n1/research/november_majorana_transfer_20261201/check_wilson_parity_series_dec14.py | python3 -I -B -
```

```text
{'pair count': 4, 'external': 10110, 'orbit': 10110, 'labels': 10110, 'union': 6622, 'shift': 13244, 'runs': 13244, 'parity': 612, 'Schatten': 183, 'odd swaps': 1224, 'row': 704, 'pairing': 704}
total 66871
```

## Independent diagnostic

Source: `work/independent_wilson_parity_series_dec14.py`.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def matchings(labels):
    if not labels:
        yield ()
        return
    for j in range(1, len(labels)):
        for tail in matchings(labels[1:j] + labels[j + 1:]):
            yield ((labels[0], labels[j]),) + tail


def edge_pattern(times, pairs):
    return tuple(sorted(tuple(sorted((times[i], times[j]))) for i, j in pairs))


# Matching counts and tied-label orbit/stabilizer factors.
for h in range(1, 5):
    k = 2 * h
    mats = list(matchings(tuple(range(k))))
    check("perfect matching count", len(mats) * 2 ** h * factorial(h) == factorial(k))
    for n in range(2, 10):
        for times in combinations_with_replacement(range(n), k):
            occurrences = Counter(edge_pattern(times, M) for M in mats)
            numerator = 1
            for multiplicity in Counter(times).values():
                numerator *= factorial(multiplicity)
            for parity in (0, 1):
                pairs = [(i, (i + 1) % k) for i in range(parity, k, 2)]
                pattern = edge_pattern(times, pairs)
                c = Counter(pattern)
                check("adjacent external degree", all(v <= 2 for (x, y), v in c.items() if x != y))
                denominator = 1
                for (x, y), multiplicity in c.items():
                    denominator *= factorial(multiplicity) * (2 ** multiplicity if x == y else 1)
                check("orbit stabilizer", occurrences[pattern] * denominator == numerator)
                check("orbit lower bound", (occurrences[pattern] * 2 ** h) ** 2 >= numerator)


# Blank slices and the two alternating parity assignments.
for N, k in ((7, 4), (11, 6), (17, 4), (23, 2), (29, 6)):
    for times in combinations_with_replacement(range(N), k):
        gaps = [u - v for v, u in zip(times, times[1:] + (times[0] + N,))]
        blank = [max(0, d - 3) for d in gaps]
        marked = {(u + j) % N for u in times for j in (-1, 0, 1)}
        check("blank union", sum(blank) == N - len(marked))
        for parity_seed in (0, 1):
            paid = sum(blank[parity_seed::2])
            distance = sum(min(d, N - d) for d in gaps[parity_seed::2])
            check("blank pairing distance", paid + 3 * (k // 2) >= distance)
            parity = parity_seed
            odd_steps = 0
            for t in range(N):
                parity ^= times.count(t) & 1
                if t not in marked:
                    odd_steps += parity
            check("blank parity propagation", parity == parity_seed and odd_steps == paid)


# Restricted geometric kernels: exact row/column Schur bounds and bilinear
# Cauchy-Schwarz pairing bounds for separated supports.
for N in range(3, 31):
    for b in (F(1, 3), F(2, 5), F(3, 4), F(8, 9)):
        q = F(1)
        if 2 / (N * (1 - b)) < 1:
            q = F(2, N) / (1 - b)
        for L in range(1, N // 2 + 1):
            row_sums = []
            for t in range(N):
                row_sums.append(sum(b ** min((t - u) % N, (u - t) % N)
                                     for u in range(N)
                                     if min((t - u) % N, (u - t) % N) >= L) / N)
            check("restricted Schur row", max(row_sums) <= q * b ** L)
            f = [1 + (i * i) % 5 for i in range(N)]
            g = [2 + ((i + L) * 3) % 7 for i in range(N)]
            cost = sum(f[t] * g[u] * b ** min((t - u) % N, (u - t) % N)
                           for t, u in product(range(N), repeat=2)
                           if min((t - u) % N, (u - t) % N) >= L)
            check("restricted Schur pairing", cost * cost <=
                  (N * q * b ** L) ** 2 * sum(x * x for x in f) * sum(x * x for x in g))


# The factorial all-order majorant and tie-factor absorption.
for h in range(1, 32):
    check("tie factor", 2 ** (h + 1) <= 4 ** h)
    check("matching factorial", factorial(2 * h) / (2 ** h * factorial(h)) >= 1)
    check("geometric tail", sum(F(1, 2 ** i) for i in range(h + 1)) == 2 - F(1, 2 ** h))


print(dict(hits))
print("Independent Wilson parity series:", sum(hits.values()), "exact checks passed")
```

```text
{'perfect matching count': 4, 'adjacent external degree': 64386, 'orbit stabilizer': 64386, 'orbit lower bound': 64386, 'blank union': 1358243, 'blank pairing distance': 2716486, 'blank parity propagation': 2716486, 'restricted Schur row': 896, 'restricted Schur pairing': 896, 'tie factor': 31, 'matching factorial': 31, 'geometric tail': 31}
Independent Wilson parity series: 6986262 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the inherited source theorems.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
