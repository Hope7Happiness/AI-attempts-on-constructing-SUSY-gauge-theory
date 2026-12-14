# Technical review: balanced Wilson derivatives and exact parity weights

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof keeps the original full sink and point probe through the translation identity, retains both parity-conditioned transfer laws, obtains the direct/reflected orientation exactly, proves the threshold density upper and lower bounds needed for cumulative convergence, and derives the compensated derivative powers and determinant floors with the stated constants. The submitted checker replay passes 28,993 exact assertions. This differs from the task-cover count of 20,698; the executable checker output is the authoritative replay. The independent diagnostic passes 31,510 exact checks.

The result is conditional on the pinned current-threshold, parity-clock, parity-series, sheet-limit, signed-clock, charged-spectrum, and charged-orders inputs. No rate for the conditional discrepancy $\eta_N$ is proved. The physical determinant floor, numerator sign, common regular trajectory, and continuum conclusion remain open.

I authored neither reviewed file and supplied no proof step. I previously reviewed the related parity-clock, parity-series, joint-odd-block, time-continuity, and Ward-gram results; those reviews are context only here, not independent evidence. The saved derivative proposal is treated as an external proposal input.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_balanced_derivatives_dec14.md` |
| Reviewed commit | `e7bcef36c02bb55157604691d18d1dba734d4368` |
| Reviewed tree | `c670da4d4d00a32254410e0c67e5c4b23158ca42` |
| Parent | `1a0a748d3c970f62291a0e917bde8c9b18f16e15` |
| Parent tree | `28b6db2dab37b0cbbf67f2d996cd220fce09b9a9` |
| Input main | `1a0a748d3c970f62291a0e917bde8c9b18f16e15` |
| Input-main tree | `28b6db2dab37b0cbbf67f2d996cd220fce09b9a9` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_balanced_derivatives_dec14.md` | `f41a57a5a74ffc8eea959369157cdefe5a646198` | `dde34995c73409ff338bb1a5e97ac5165a513478bd9ab2f1a696fd76c4ac4f2f` |
| `check_wilson_balanced_derivatives_dec14.py` | `f6b63ff7f09a69dabdc57df674c8705644cd877d` | `50f143906ab409be00bfdb904b8bc65c99b86a403b5b04519205ab72ab4d7aa3` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `wilson_parity_clock_dec14.md` | `8575d52db047ec1696a67c9d4a96e16cda331acc` | `bba1c8690d2bb98e58626ac455767856f5d4acbabe8143e73f8493af6bd8299b` |
| `wilson_parity_series_dec14.md` | `4a58eaede9ee3e4a698146e3a3b8de7578235ed4` | `e18874662863ef455c0ffdcac09671e84ecdf90d2577a2da1be94c50b20b083a` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` | `2fd47ffccad9c452625821b54b6bf8634960b7df6abdad5cbadb6895b429167f` |
| `wilson_charged_spectrum_dec13.md` | `2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9` | `c335918faa9dd1d3cf8f0628526a0755d6c50bc833e7afa362be8b299620cb6f` |
| `wilson_charged_orders_dec13.md` | `c767084bce627318464c6d635c9e4ca95cdbe3b5` | `4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521` |

The saved proposal `work/github_7698241852.txt` has SHA-1 `9806e26a64419fc3d4c8ac7f9db5f9e5dda7b90b` and SHA-256 `58aeef703f98b91ffb9cba16605a36ae8ee9f9da21f358b992ae096f148690f9`.

## Technical recheck

### 1. Exact parity balance and reflected branch

For a transfer eigenvalue pair define

$$
E=\log(\lambda_i/\lambda_j),\qquad
a_\sigma=\frac1N\log(p_\sigma/p_{-\sigma}).
$$

The conditional direct measure has input state $i$ of parity $\sigma$ and weight $w_i/p_\sigma$. Since the reflected adjoint has input $j$ of parity $-\sigma$,

$$
\frac{w_j/p_{-\sigma}}{w_i/p_\sigma}
=e^{-NE}\frac{p_\sigma}{p_{-\sigma}}
=e^{-N(E-a_\sigma)}.
\tag{1}
$$

This proves the reflected identity with $-E$ and the exact sector shift. The normalized sector matrix is

$$
\frac{z^\dagger M_\sigma(t)z}
{p_\sigma^{1-t/N}p_{-\sigma}^{t/N}}
=\int e^{-t(E-a_\sigma)}\,d\mu_{\sigma,R}(E).
\tag{2}
$$

No parity probability is replaced by $p_-$; both $p_+$ and $p_-$ are retained.

### 2. Cumulative convergence and the threshold density

The charged-spectrum and charged-orders inputs separate the direct branch $r>1$ from the reflected adjoint branch $r<1$, after the parity-column choice $c=0$. Compactified weak convergence plus the atomless free dispersion gives uniform CDF discrepancy $\eta_N(m)\to0$ over signs, masses, and unit lists. The threshold reference has no zero atom, including at $m=0$.

For the fixed $c_2$ list, the free positive branch starts at $E_*$ and has density bounded above and below by the phase-space estimate

$$
c s^4\le \sup_{\|z\|=1}\nu_R^+([E_*,E_*+s])
\le C s^4,\qquad 0<s\le s_0.
\tag{3}
$$

The lower estimate follows from the retained electric and magnetic terms in the signed-clock $c_2$ density: near zero momentum its numerator is bounded below by a constant times $|k|^3$ and the two hyperbolic denominators by a constant times $|k|^2$, while the energy lies in $[E_*,E_*+C|k|]$. Thus the momentum ball contributes $s^4$. This keeps the lower-density argument at the actual full current and does not drop a magnetic term.

Choose the parity with $a_\sigma=|a_\sigma|$. On $0<E\le a_\sigma$, (1) compares the direct measure with the opposite reflected adjoint measure, whose undesired branch has mass at most $\eta_N$. Equation (3) then gives

$$
a_\sigma\le E_*+C\eta_N^{1/4},\qquad
\mu_{\sigma,R}(|E-a_\sigma|\le u)
\le C(u^4+\eta_N).
\tag{4}
$$

This is the required upper and lower threshold control. No convergence rate for $\eta_N$ is used.

### 3. Compensated derivatives and direct/reflected tails

The central difference applied before sector normalization inserts $\sinh a_\sigma-\sinh E$. Splitting at $E=a_\sigma$, using (1) on the lower side, and using the opposite reflected distance gives

$$
\frac{d^j\|(\partial_0^c+\sinh a_\sigma)^jM_\sigma(t)\|}
{p_\sigma^{1-t/N}p_{-\sigma}^{t/N}}
\le C_j(d^{-4}+\eta_N),\qquad d=\min(t,N-t).
\tag{5}
$$

The factor $d^{-4}$ is the integral of $u^4$ against the scaled kernel $d e^{-du/4}$; the discrepancy contributes $\eta_N$. Hermiticity converts the form estimate to operator norm. This handles both direct and reflected branches and does not infer holomorphy from integer-time data.

With $p=\min(p_+,p_-)$ and $X=\log((1-p)/p)=Na$, the two sector weights are $(1-p)e^{-at}$ and $(1-p)e^{-a(N-t)}$. Therefore

$$
\|(\partial_0^c)^jM(t)\|
\le C_j(a+1/t)^j e^{-at}(t^{-4}+\eta_N).
\tag{6}
$$

For $t\le N/3$, the compensated full derivative has $t^{-j}$ in place of $(a+1/t)^j$: the minority sector is controlled by $(1+ta)^j e^{-(N-2t)a}\le C_j$. The complex-time statement is a separate positive-transfer functional-calculus argument on $0<\operatorname{Re}t<N$.

### 4. Physical products and compensation powers

At $t=N/3$ each un-differentiated row contributes $e^{-at}(t^{-4}+\eta_N)$, while $N/(1+X)$ times one derivative contributes the same scale and $N^2/(1+X)^2$ times two derivatives does likewise. Hence

$$
\frac{1}{Z_N^2g^4}
\left(\frac{N|\widehat\delta|}{1+X}
+\frac{N^2|P|}{(1+X)^2}\right)
\le C p^{2/3}[N^{-4}+\eta_N]^2.
\tag{7}
$$

The original two independent integrations remain in both products. A determinant floor $\left|\widehat\delta\right|/(Z_N^2g^4)\ge\kappa N^{-9}$ gives

$$
p[N^{-4}+\eta_N]^3
\ge c_\kappa N^{-12}(1+X)^{-3/2}.
\tag{8}
$$

Since $\eta_N$ is bounded and $p\le e^{-X}$, this yields

$$
X\le12\log N+\frac32\log\log N+C_\kappa.
\tag{9}
$$

The numerator floor $|P|/(Z_N^2g^4)\ge\kappa N^{-10}$ replaces the exponent $3/2$ in (8) by $3$ and gives the same logarithmic conclusion. The algebra does not require a convergence rate for $\eta_N$.

With the additional diagonal upper bounds at $\lfloor N/6\rfloor$, the fixed low-energy full two-weight mass and (4) give

$$
p[N^{-4}+\eta_N]\ge c_{\kappa,C_0}N^{-4}.
\tag{10}
$$

### 5. Scope

The exclusion domains from parity series still apply because their rate satisfies $a\ge c_1/\beta$ on each fixed excluded subdomain. The derivative factors in (6) do not restore a physical determinant floor there. The proof establishes necessary constraints only; it does not prove the floor, its sign, a regular tuning path, or a continuum limit.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–3 | Conditional balance, CDF convergence, density bounds, and charged direct/reflected separation are inherited from the pinned threshold, sheet, charged-spectrum, and charged-orders inputs. | P1 |
| G2 | G-ASSUMPTION | §4 | The physical determinant or numerator floors and the optional diagonal upper bounds are assumptions, not consequences of this commit. | P1 |
| G3 | G-SCOPE | §§2–4 | No rate for $\eta_N$ is claimed; the logarithmic floor consequence uses only bounded discrepancy. | P1 |
| G4 | G-SCOPE | conclusion | No Ward sign, regular root, common trajectory, continuum theorem, or score follows. | P1 |

No P0 algebraic contradiction was found.

## Submitted checker replay

```sh
git show e7bcef36c02bb55157604691d18d1dba734d4368:n1/research/november_majorana_transfer_20261201/check_wilson_balanced_derivatives_dec14.py | python3 -I -B -
```

```text
{'root': 650, 'reflected weights': 2600, 'smaller side': 2600, 'split': 2600, 'periodic endpoints': 2600, 'forward': 650, 'adjoint': 650, 'compensated': 3250, 'unshifted': 3250, 'orientation': 650, 'two powers': 650, 'penalty': 650, 'spatial': 273, 'floor power': 7920}
28993 exact assertions passed
```

The task cover stated 20,698 assertions; replaying the immutable checker produced 28,993. This report records the executable result.

## Independent diagnostic

Source: the standalone exact diagnostic below was executed from standard input.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def build(n, ratios, seed):
    t = n // 3
    x = [(r - 1 / r) / 2 for r in ratios]
    forward = [r ** (n - t) / (1 + r ** n) for r in ratios]
    backward = [r ** t / (1 + r ** n) for r in ratios]
    full = [(3 * i + seed - 4, i - 2 * seed, (i + seed) % 4 - 2)
            for i in range(len(ratios))]
    electric = [(i - 2 * seed, 2 * i + seed - 3,
                 (2 * i + seed) % 5 - 2) for i in range(len(ratios))]
    if seed % 3 == 0:
        full[(seed + 1) % len(full)] = (0, 0, 0)
    mu = [sum(q * q for q in row) for row in full]
    mu_e = [sum(q * q for q in row) for row in electric]
    cross = [sum(a * b for a, b in zip(a_row, b_row))
             for a_row, b_row in zip(electric, full)]
    for a, b, c in zip(mu, mu_e, cross):
        check("atom Cauchy", c * c <= a * b)
    fp = sum(a * b for a, b in zip(mu, forward))
    fm = sum(a * b for a, b in zip(mu, backward))
    rp = sum(a * b * q for a, b, q in zip(mu, forward, x))
    rm = -sum(a * b * q for a, b, q in zip(mu, backward, x))
    wp = sum(a * b * q for a, b, q in zip(cross, forward, x))
    wm = -sum(a * b * q for a, b, q in zip(cross, backward, x))
    c1, c2 = fp - fm, fp + fm
    dc1, dc2 = rm - rp, -rp - rm
    tau1, tau2 = -wp - wm, wm - wp
    delta = n * (c1 * tau2 - c2 * tau1)
    numerator = n * n * (dc1 * tau1 - dc2 * tau2)
    wronskian = n * (c1 * dc1 - c2 * dc2)
    s1, s2 = dc2 - 2 * tau1, dc1 - 2 * tau2
    check("fit identity", n * (s1 * c2 - s2 * c1) == 2 * delta - wronskian)
    for i, j in product(range(len(x)), repeat=2):
        A = forward[i] * backward[j]
        B = backward[i] * forward[j]
        K = A - B
        dx = x[i] - x[j]
        if dx == 0:
            check("equal energy K", K == 0)
            continue
        check("K positivity", K * dx >= 0)
        check("K majorant", 0 <= 6 * K / (n * dx) <= A + B)
    mixed_delta = 2 * sum(
        x[i] * (forward[i] * backward[j] - backward[i] * forward[j])
        * cross[i] * mu[j]
        for i, j in product(range(len(x)), repeat=2)
    )
    mixed_num = 2 * sum(
        x[i] * x[j] * (forward[i] * backward[j] - backward[i] * forward[j])
        * cross[i] * mu[j]
        for i, j in product(range(len(x)), repeat=2)
    )
    check("mixed determinant orientation", delta == n * mixed_delta)
    check("mixed numerator orientation", numerator == n * n * mixed_num)
    gram = F(0)
    majorant = F(0)
    for i, j in product(range(len(x)), repeat=2):
        K = forward[i] * backward[j] - backward[i] * forward[j]
        dx = x[i] - x[j]
        if dx == 0:
            continue
        gram += (
            n * n * x[i] * x[i] * (1 + n * n * x[j] * x[j])
            * K / (n * dx) * mu_e[i] * mu[j]
        )
        majorant += (
            n * n * x[i] * x[i] * (1 + n * n * x[j] * x[j])
            * (forward[i] * backward[j] + backward[i] * forward[j])
            / 6 * mu_e[i] * mu[j]
        )
    check("Gram Cauchy", delta * delta + numerator * numerator
          <= 4 * wronskian * gram)
    check("kernel majorant", gram <= majorant)


for n in range(36, 102, 3):
    for ratios in (
        [F(1, 3), F(2, 3), F(5, 4), F(7, 4)],
        [F(1, 2), F(3, 4), F(4, 3), F(3, 2), F(2)],
        [F(3, 5), F(1), F(1), F(6, 5), F(9, 5)],
    ):
        for seed in range(9):
            build(n, ratios, seed)


for n in range(36, 120, 3):
    t = n // 3
    for r in (F(1, 12), F(1, 3), F(2, 3), F(5, 4), F(7, 3), F(11, 2)):
        f = lambda h: r ** (n - h) / (1 + r ** n)
        x = (r - 1 / r) / 2
        for h in (t - 1, t, t + 1):
            check("central sign",
                  (f(h + 1) - f(h - 1)) / 2 == -x * f(h))
            check("reflected energy",
                  f(h) == (1 / r) ** h / (1 + (1 / r) ** n))


for n, seed in product(range(36, 84, 3), range(7)):
    ratios = [F(1, 2), F(3, 4), F(1), F(5, 4), F(3, 2), F(2)]
    alpha = [r ** n for r in ratios]
    amplitudes = [
        [((2 * i + 5 * j + seed) % 7 - 3) if (i + j) % 2 else 0
         for j in range(len(ratios))]
        for i in range(len(ratios))
    ]
    for band in (F(1), F(4, 3), F(2), F(3)):
        def member(i, j):
            return F(1) / band <= ratios[i] / ratios[j] <= band
        low = [(i, j) for i, j in product(range(len(ratios)), repeat=2)
               if member(i, j)]
        for chosen in (0, 1):
            p = sum(alpha[j] for j in range(chosen, len(ratios), 2))
            endpoint = sum(
                alpha[j] * (amplitudes[i][j] ** 2 + amplitudes[j][i] ** 2)
                for i, j in low if j % 2 == chosen
            )
            total = sum(
                (alpha[i] + alpha[j]) * amplitudes[i][j] ** 2
                for i, j in low
            )
            check("parity endpoint inclusion", endpoint <= total)
            check("conditional endpoint finite", endpoint <= 128 * p)


print(dict(hits))
print("Independent balanced-derivatives diagnostic:", sum(hits.values()),
      "exact checks passed")
```

```text
{'atom Cauchy': 2772, 'fit identity': 594, 'equal energy K': 3168, 'K positivity': 9900, 'K majorant': 9900, 'mixed determinant orientation': 594, 'mixed numerator orientation': 594, 'Gram Cauchy': 594, 'kernel majorant': 594, 'central sign': 504, 'reflected energy': 504, 'parity endpoint inclusion': 896, 'conditional endpoint finite': 896}
Independent balanced-derivatives diagnostic: 31510 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the inherited source theorems.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
