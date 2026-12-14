# Technical review: conditional Wilson parity clock and physical products

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof correctly conditions the all-period slab estimates on the odd thermal sector, carries the conditional fixed moments through the mixed-moment argument, and uses the two-weight low-energy split to obtain (1). The projected endpoint estimate (4), the central-clock bounds (5), the determinant consequences (2) and (6), and the separated-group estimate (7) are algebraically consistent. The submitted checker passes 21,902 exact assertions; the independent diagnostic passes 506,304 exact checks.

The result is conditional on the pinned all-period, threshold, sheet-spectrum, static-iteration, mixed-moment, odd-spectrum, parity-series, joint-odd-block, one-loop-exclusion, and coupling-window inputs. The physical determinant floor, the Ward sign, a common regular small-residual trajectory, and any continuum or nonzero physical-current conclusion remain open. The engineering estimate in §4 is stated only in the supplied sampled units and does not include unproved wavefunction or mixing factors.

I authored neither reviewed file and supplied no step of the proof. For disclosure, I previously reviewed the related parity-series, joint-odd-block, and time-continuity results; those reviews are context only here, not independent evidence. The saved GitHub proposal is treated as an external proposal input and is not evidence for its own determinant-floor premise.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_parity_clock_dec14.md` |
| Reviewed commit | `770af5856a5d05897e59e04bb1691cc5857099b0` |
| Reviewed tree | `a50dba2e1d0f94919b155061a0dd51d70380c023` |
| Parent | `6fd28f3af25777c433c325f7bbaa1538a0fc91b9` |
| Parent tree | `757db6bdd56353d786b89c8bc3a8e07c3eb36ba3` |
| Input main | `6fd28f3af25777c433c325f7bbaa1538a0fc91b9` |
| Input-main tree | `757db6bdd56353d786b89c8bc3a8e07c3eb36ba3` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_parity_clock_dec14.md` | `8575d52db047ec1696a67c9d4a96e16cda331acc` | `bba1c8690d2bb98e58626ac455767856f5d4acbabe8143e73f8493af6bd8299b` |
| `check_wilson_parity_clock_dec14.py` | `3d7177eabb4a03135eb6180d5080b54d172e67eb` | `6abaa00a0564777e2b81849955553df460bb9df3571bfa3458b2e5a089961c45` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` | `2fd47ffccad9c452625821b54b6bf8634960b7df6abdad5cbadb6895b429167f` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` | `a89eacdc163e8125dc9c05ccc87998dfebe307ba19fc9e0f128609ad042c4b44` |
| `wilson_parity_series_dec14.md` | `4a58eaede9ee3e4a698146e3a3b8de7578235ed4` | `e18874662863ef455c0ffdcac09671e84ecdf90d2577a2da1be94c50b20b083a` |
| `wilson_joint_odd_blocks_dec14.md` | `cc6dac600abbedcea6c5fbd9a239033720b0cbf2` | `62f3766c5d5342bc742288b09ae53ba7611c502f0c91f06ced133d487860d048` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |
| `wilson_coupling_window_dec13.md` | `1f0cb768206aa9f1cc2bc0060a66cc63abcb53e7` | `6b30e96ca1d42ea60859faaa9c0910964ff4aec851131bf43e8054a7d874c825` |

The saved proposal `work/github_7696885031.txt` has SHA-1 `d60a7a8bb05f29f61ea60b348eb5de7022b576a2` and SHA-256 `d7b7add3bf5131e87464594fea7cda46a7ec8f377d272dd9fa106ef152c7369f`.

## Technical recheck

### 1. Odd-sector projection and conditional endpoints

With `n=2\lfloor N/8\rfloor` and `M=Nn^3`, the marked-layer event projections commute with fermion parity. Therefore the tilted odd trace

$$
 Z_-(s)=\operatorname{Tr}P_-
       \left(e^{\log(1+s)H_0/2}T_*e^{\log(1+s)H_0/2}\right)^N
$$

has derivative at zero equal to `M` times the conditional event probability. Convexity and the unrestricted slab estimate give

$$
 \Pr(\mathrm{event}\mid-)\log(1+s)
 \le \log(1+Csp)+\frac{C}{N}+
       \frac{\log(1/p_-)}{M}.
$$

The threshold input gives `-\log p_-=N(|\log(1+m)|+o(1))\le N` on the cap, while `M\ge N^4/125` for `N\ge36`. Thus the last term is `O(N^{-3})`. The spatial and crossing tails therefore remain valid after conditioning on odd parity. The high-spin static iteration is applied before the odd restriction and then restricted by positivity; its Schatten ratio contributes only `p_-^{-1/(2N)}\le e^{1/2}`.

The conditional versions of the mixed moments follow by repeating the integration-by-parts argument with the outer eigenvector sum restricted to `P_-`. Every derivative, spatial weight, Casimir, and coherent pair is parity even, so the argument never leaves the odd sector. Hölder at the two endpoints and the conditional moments just obtained give, for each current row `R`,

$$
 \sum_{\substack{i\ {\rm odd}\\j\ {\rm even}}}
 w_i\left(|R_{ji}|^2+|R_{ij}|^2\right)\le C p_- .                 \tag{A}
$$

This is the needed conditional endpoint, not an inference from an unrestricted average alone.

### 2. Two-weight clock split

For `E=\log(\lambda_i/\lambda_j)` and `t=N/3`,

$$
 w_i e^{-tE}=w_i^{2/3}w_j^{1/3}.
$$

On `|E|\le H=96\log N/N`, the two-weight mass is `U`; the central difference costs `O(U/N)` by the exact bound `|E|e^{-(t-1)|E|}\le (e(t-1))^{-1}`. The odd/even Holder pairing of (A) gives

$$
 \|(\partial_0^c)^jM(t)\|
 \le C N^{-j}
 \min\left\{U,(\log N)^jU^{2/3}p_-^{1/3}\right\}
 + C N^{-24},\qquad j=0,1.                                  \tag{B}
$$

For `|E|>H`, both orientations are bounded by `e^{-(t-1)|E|}\le N^{-24}`; `t-1\ge N/4`. The use of both terms in (A) is essential because the adjoint reverses the odd input.

### 3. Determinant consequences

Multiplying the fixed current rows in (B) gives

$$
 \frac{|\widehat\delta|}{Z_N^2g^4}
 \le \frac{C}{N}\min\{U^2,U^{4/3}p_-^{2/3}\log N\}+CN^{-24},
$$

$$
 \frac{|P|}{Z_N^2g^4}
 \le \frac{C}{N^2}
 \min\{U^2,U^{4/3}p_-^{2/3}(\log N)^2\}+CN^{-24}.
$$

Under the assumed determinant floor `|\widehat\delta|/(Z_N^2g^4)\ge\kappa N^{-9}`, the first bound gives `U\ge c_\kappa N^{-4}`; the second branch gives

$$
 p_-U^2\ge c_\kappa N^{-12}(\log N)^{-3/2}.                  \tag{C}
$$

The sheet estimate gives `U\to0` uniformly. Hence (C) implies `p_-N^{12}(\log N)^{3/2}\to\infty`, and in particular `-\log p_-=o(Ng^2)` at `g^2=1/\log N`. This is a necessary thermal estimate; it does not establish the determinant floor.

### 4. Optional physical-size interpolation

For the additional assumption `\|M(s)\|\le C_0N^{-4}` with `s=\lfloor N/6\rfloor`, retain only even-input/odd-output pairs and use `R` and `R^\dagger` at `t` and `N-t`. At `N`, the weight is on the odd output and is bounded by (A). For `u=\lfloor N/12\rfloor`,

$$
 N|\sinh E|e^{-vE}
 \le C\left(e^{-(v-u)E}+e^{-(v+u)E}\right),
 \qquad v=t,N-t,
$$

and every interpolation fraction `(w-s)/(N-s)`, `w=v,v\pm u`, lies in `[1/12,1]`. Holder interpolation then yields

$$
 \|M(t)\|+N\|\partial_0^cM(t)\|
 \le C(1+C_0)N^{-4}(N^4p_-)^{1/12}
$$

when `p_-\le N^{-4}`; the complementary case already gives `p_-\ge N^{-4}`. Substitution in the determinant floor proves (6). No current-contact identity at `N` is used.

### 5. Low-window applications and separated groups

The pinned parity-series rates have `a=c_1g^2` on the small-mass side and `a=(1-\xi)|\log(1+m)|` on the large-mass side. At `\beta=4\log N`, both satisfy `a\ge c_1/\beta` on their fixed excluded subdomains. Therefore the bare current determinant and numerator are superpolynomially small there, and a determinant-floor sequence must obey

$$
 c g^2<-m<C_*/\sqrt\beta
$$

for every fixed `0<c<\alpha_*`, eventually. This is only a necessary mass-window restriction.

For `2r` pairwise separated odd groups, every perfect matching has at least `r` edges crossing between separated groups. Each such edge receives `qe^{-aL}`; every other edge receives `q`. The factorial series therefore gives

$$
 e^{-arL}\frac{(2h)!}{2^hh!}
       \left(C_\delta\beta^{1+\delta}qN^4\right)^h.                 \tag{D}
$$

The factor `N^4` is exactly the stated engineering conversion `N^{7/2}N^{-3}N^{3/2}` for the supplied `N^{-4}\sum|f|^2\le1` sampling. If `h\le arL/(10\log N)`, then `2rL\le N`, so `h\le N`; with `q\le4/(Na)`, the positive factor in (D) is at most `N^{5h}` eventually. This leaves `e^{-arL/2}`. The estimate is not an all-order physical normalization theorem.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§2–3 | The conditional endpoint (A) depends on the pinned all-period tilt, conditional mixed moments, static iteration, and odd-spectrum inputs; this commit composes them and does not reprove their source theorems. | P1 |
| G2 | G-ASSUMPTION | §§1, 3, 4 | The determinant floor and, for (6), the physical-size bound on all eight outputs are assumptions. | P1 |
| G3 | G-SCOPE | §4 | The engineering estimate uses the supplied sampled units only and explicitly omits wavefunction and mixing factors. | P1 |
| G4 | G-SCOPE | conclusion | No Ward sign, regular small-residual trajectory, nonzero physical current, continuum limit, or score follows. | P1 |

No P0 algebraic contradiction was found.

## Submitted checker replay

```sh
git show 770af5856a5d05897e59e04bb1691cc5857099b0:n1/research/november_majorana_transfer_20261201/check_wilson_parity_clock_dec14.py | python3 -I -B -
```

```text
{'far exponent': 189, 'surface cost': 189, 'two clocks': 1134, 'derivative cost': 567, 'necessary power': 1701, 'odd endpoints': 144, 'thermal Holder': 1152, 'restricted sector': 1152, 'both sectors': 576, 'derivative band': 576, 'adjoint return': 576, 'odd groups': 13946}
21902 exact assertions passed
```

## Independent diagnostic

Source: the standalone exact diagnostic below was executed from standard input.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


for N in range(36, 604, 3):
    t, s, u = N // 3, N // 6, N // 12
    check("tail exponent", 96 * (t - 1) >= 24 * N)
    for v in (t, N - t):
        for w in (v, v - u, v + u):
            fraction = F(w - s, N - s)
            check("interpolation interval", F(1, 12) <= fraction <= 1)
    for j in range(1, 8):
        ratio = F(N, N + j)
        check("central derivative tail",
              N * (1 / ratio - ratio)
              <= 40 * (ratio ** u + ratio ** (-u)))


for N, seed in product(range(36, 90, 3), range(5)):
    eigenvalues = [
        F(N - ((i + 2 * seed + 1) ** 2 % 17), N)
        for i in range(8)
    ]
    partition = sum(value ** N for value in eigenvalues)
    weights = [value ** N / partition for value in eigenvalues]
    for parity in (0, 1):
        entries = []
        for i, j in product(range(8), repeat=2):
            if (i + j) % 2:
                coefficient = F(
                    ((5 * i + 7 * j + seed) % 13 + 1) ** 2, 400
                )
                entries.append((i, j, coefficient))
        two_weight_mass = sum(
            (weights[i] + weights[j]) * coefficient
            for i, j, coefficient in entries
        )
        odd_endpoint_mass = sum(
            (weights[i] if i % 2 else weights[j]) * coefficient
            for i, j, coefficient in entries
        )
        sector = [
            (i, j, coefficient)
            for i, j, coefficient in entries
            if i % 2 == parity
        ]
        thermal_sum = sum(
            weights[i] * (eigenvalues[j] / eigenvalues[i]) ** (N // 3)
            * coefficient
            for i, j, coefficient in sector
        )
        check("projected Holder",
              thermal_sum ** 3 <= two_weight_mass ** 2
              * odd_endpoint_mass)
        mixed_sum = sum(
            weights[i] ** F(2, 3) * weights[j] ** F(1, 3) * coefficient
            for i, j, coefficient in sector
        )
        check("mixed Holder",
              mixed_sum ** 3 <= two_weight_mass ** 2
              * odd_endpoint_mass)
    for i, j in product(range(8), repeat=2):
        if i == j:
            continue
        ratio = eigenvalues[j] / eigenvalues[i]
        difference = (
            weights[i] * ratio ** (N // 3)
            * abs(1 / ratio - ratio) / 2
        )
        check("difference over N",
              difference <= F(3, N) * (weights[i] + weights[j]))


def match(ids):
    if not ids:
        yield ()
        return
    for k in range(1, len(ids)):
        for tail in match(ids[1:k] + ids[k + 1:]):
            yield ((ids[0], ids[k]),) + tail


for h in range(1, 6):
    for bits in product((0, 1), repeat=2 * h - 1):
        groups = [0]
        for bit in bits:
            groups.append(groups[-1] + bit)
        odd_groups = {
            group for group, count in Counter(groups).items()
            if count % 2
        }
        for pairs in match(tuple(range(2 * h))):
            outgoing = sum(
                groups[i] != groups[j]
                and (groups[i] in odd_groups or groups[j] in odd_groups)
                for i, j in pairs
            )
            check("odd-group matching",
                  2 * outgoing >= len(odd_groups))


for h in range(1, 40):
    check("matching count", factorial(2 * h) >= 2 ** h * factorial(h))
    check(
        "pair power",
        (2 * h) ** h >= factorial(2 * h) // (2 ** h * factorial(h)),
    )


for N in range(36, 604, 3):
    n = 2 * (N // 8)
    marks = N * n ** 3
    check("slab marks", marks * 125 >= N ** 4)
    check("conditional tilt cost",
          F(N, marks) <= F(125, N ** 3))


print(dict(hits))
print("Independent parity-clock diagnostic:",
      sum(hits.values()), "exact checks passed")
```

```text
{'tail exponent': 190, 'interpolation interval': 1140, 'central derivative tail': 1330, 'projected Holder': 180, 'mixed Holder': 180, 'difference over N': 5040, 'odd-group matching': 497786, 'matching count': 39, 'pair power': 39, 'slab marks': 190, 'conditional tilt cost': 190}
Independent parity-clock diagnostic: 506304 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the inherited source theorems.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
