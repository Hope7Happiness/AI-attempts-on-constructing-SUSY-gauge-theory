# Technical review: Wilson Ward Gram and Wronskian bounds

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof preserves the two independent transfer histories, derives the reflected mixed signs with the original orientation, proves the positive two-energy kernel bound, and applies the vector Cauchy–Schwarz estimate to both determinant products. The diagonal equal-energy terms are correctly set to zero. The argument also handles both parity columns, rather than using only the odd thermal probability, and the clock interpolation has the required domination. The submitted checker passes 20,698 exact assertions; the independent diagnostic passes 31,510 exact checks.

The result is conditional on the pinned Ward-secant, original Ward-geometry, sheet-limit, parity-clock, charged-spectrum, and charged-orders inputs. The two diagonal upper bounds, either physical determinant floor, the Ward sign, a regular physical root, a common trajectory, and a continuum conclusion remain open. No score change follows.

I authored neither reviewed file and supplied no proof step. I previously reviewed the related parity-clock, parity-series, joint-odd-block, and time-continuity results; those reviews are context only here, not independent evidence. The source proposal and the determinant-floor premises remain external assumptions.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_ward_gram_dec14.md` |
| Reviewed commit | `4a4d5dfca8c89221c894d7b03471c7ed35e80d8e` |
| Reviewed tree | `9b80c41d739c268c6c6d6fb32ca6585889e2fc63` |
| Parent | `770af5856a5d05897e59e04bb1691cc5857099b0` |
| Parent tree | `a50dba2e1d0f94919b155061a0dd51d70380c023` |
| Input main | `6fd28f3af25777c433c325f7bbaa1538a0fc91b9` |
| Input-main tree | `757db6bdd56353d786b89c8bc3a8e07c3eb36ba3` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_ward_gram_dec14.md` | `1075468f60b03889e0ea8332514c6aca279911af` | `affdf56e248f266da4a73a0a8eb51beae6cb5ee26f0667f66d027753e9986275` |
| `check_wilson_ward_gram_dec14.py` | `3d2d1c97006994b2f4e3e3750d743b4866ccb154` | `ecb6007441887cb21004574284c810a931228c6a0af99f44bef9be13b8a37a63` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_ward_secants_dec13.md` | `4d4076ae3516b42ea1f5d877a5e11deb2d3a573e` | `d53a98a1658ac4a88caab0ceda8ab691d1c5cf07f468297d431ab96627400ff6` |
| `original_ward_common_zero_geometry.md` | `878b4443251dbf02417eccb338b9781de718b051` | `acd66485703e2d4f2982a25d0f12f99d20a39f3c8066bb224a266f18043739ef` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `wilson_parity_clock_dec14.md` | `8575d52db047ec1696a67c9d4a96e16cda331acc` | `bba1c8690d2bb98e58626ac455767856f5d4acbabe8143e73f8493af6bd8299b` |
| `wilson_charged_spectrum_dec13.md` | `2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9` | `c335918faa9dd1d3cf8f0628526a0755d6c50bc833e7afa362be8b299620cb6f` |
| `wilson_charged_orders_dec13.md` | `c767084bce627318464c6d635c9e4ca95cdbe3b5` | `4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521` |
| `team_20261124/b08/README.md` | `d816ea77ee0583dfcd8c400ff978b31adf7b27d1` | `4a4ef4451d67302acd0459a3a5a7083e6d8e35c72a7d69c22b1edf696b361f38` |

## Technical recheck

### 1. Independent histories and the pre-division inequality

The proof retains the original positive Wronskian

$$
W=c_1\partial_0^c c_1-c_2\partial_0^c c_2>0
$$

and the two independent products

$$
\widehat\delta/Z_N^2=c_1\tau_2-c_2\tau_1,\qquad
P/Z_N^2=(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2.
$$

For $f_s(E)=e^{-sE}/(1+e^{-NE})$, $s=\lfloor N/6\rfloor$, and the positive-half two-weight measures, the claimed bound

$$
\left(\frac{N\widehat\delta}{Z_N^2g^4}\right)^2+
\left(\frac{N^2P}{Z_N^2g^4}\right)^2
\le C\frac{NW}{g^4}
\int[f_s(E)+f_s(-E)]\,d\mu_{\rm E}(E)
\int[f_s(E)+f_s(-E)]\,d\mu(E)
$$

is intended multiplicatively between the two integrals, as in the submitted manuscript:

$$
\left(\frac{N\widehat\delta}{Z_N^2g^4}\right)^2+
\left(\frac{N^2P}{Z_N^2g^4}\right)^2
\le C\frac{NW}{g^4}
\left(\int[f_s(E)+f_s(-E)]\,d\mu_{\rm E}\right)
\left(\int[f_s(E)+f_s(-E)]\,d\mu\right).
\tag{1}
$$

The source display has the two integrals as separate factors on the right; the recheck below uses that product. The mixed density obeys

$$
\left|\frac{d\omega}{d\mu}\right|^2d\mu\le d\mu_{\rm E},
$$

because it is the real full–electric inner product in the same two-weight Hilbert space. This remains valid on zero-full-norm atoms by setting the density to zero.

### 2. Signs, orientation, and the positive kernel

Put $x=\sinh E$, $y=\sinh E'$ and

$$
K=f_t(E)f_t(-E')-f_t(-E)f_t(E'),\qquad t=N/3.
$$

The reflected forms give

$$
\frac{NW}{g^4}=\iint N(x-y)K\,d\mu(E)d\mu(E'),
$$

$$
\frac{N}{Z_N^2g^4}
\binom{\widehat\delta}{NP}
=2\iint Nx\binom{1}{Ny}K\,d\omega(E)d\mu(E').
\tag{2}
$$

Expanding $F_\pm$, $R_\pm$, and the mixed $W_\pm$ gives the same signs:

$$
\widehat\delta=2Z_N^2(F_-W_++F_+W_-),\qquad
P=2Z_N^2(R_+W_--R_-W_+).
$$

The ratio of the two products in $K$ is $e^{N(E-E')/3}$, hence

$$
\frac{K}{N(x-y)}
=\left[f_t(E)f_t(-E')+f_t(-E)f_t(E')\right]
\frac{\tanh(N(E-E')/6)}{N(x-y)}
\in[0,\tfrac16].
\tag{3}
$$

The diagonal $E=E'$ has $K=0$ and is correctly assigned zero quotient. Since $|\sinh E-\sinh E'|\ge|E-E'|$, the upper bound in (3) has the stated orientation and no inverse small-spacing assumption.

### 3. Exponential domination and the Gram bound

For either sign and $N\ge36$,

$$
(1+N^2\sinh^2E)f_t(\pm E)
\le C e^{-N|E|/12}[f_s(E)+f_s(-E)].
\tag{4}
$$

The polynomial is absorbed because $t-s-2-N/12\ge N/36$. Applying Cauchy–Schwarz to the vector with components $Nx$ and $Nxy$ gives exactly the two terms on the left of (1). The mixed density estimate replaces $d\omega$ by $d\mu_{\rm E}$, and (3) plus (4) gives the product of the two earlier-time diagonal signals. This checks both the $N$ and $N^2$ factors in (1).

If the determinant floor is assumed, (1) implies $N^{17}W/g^4\to\infty$ because the two diagonal signals tend to zero by sheet limit (9). This is only a necessary consequence of the floor.

### 4. Separated spectral intervals

Under diagonal upper bounds $I_{\rm E},I\le C_0N^{-4}$, (3) and (4) give $N^9W/g^4\le CC_0^2$. Truncating to $|NE|,|NE'|\le L$ costs $CC_0^2e^{-L/12}$. On this square, $f_s(E)+f_s(-E)\ge e^{-L/6}/2$, while the strip $|NE-NE'|\le3d$ contributes $O_L(C_0^2d^2)$ after the $N^9$ rescaling. Thus a positive $N^9W/g^4$ lower bound leaves two separated bounded intervals, each with $\mu$-mass at least $c'N^{-4}$. Conversely, two such intervals give a positive lower bound because (3) is strictly positive off the diagonal.

Consequently either

$$
\frac{N^9|\widehat\delta|}{Z_N^2g^4}\ge\kappa
\quad\text{or}\quad
\frac{N^{10}|P|}{Z_N^2g^4}\ge\kappa
\tag{5}
$$

combined with the diagonal upper bounds supplies the separated-interval conclusion. The converse is only for the Wronskian, not for either determinant alone.

### 5. Both parity probabilities

For an incoming parity column, charged-spectrum input gives

$$
\frac1{p_\pm}
\sum_{\substack{i,j\ {\rm states},\ j\ {\rm chosen\ parity}\\
|NE_{ij}|\le L}}
w_j\left(|R_{ij}|^2+|R_{ji}|^2\right)\longrightarrow0.
\tag{6}
$$

Every current row reverses parity. On this band, the two weights differ by at most $e^L$, so summing (6) for either chosen parity makes the full low-band $\mu$ mass $o(p_\pm)$. The separated-interval lower bound is $c'N^{-4}$; therefore

$$
N^4\min(p_+,p_-)\longrightarrow\infty.
\tag{7}
$$

This is stronger than an odd-sector-only statement. It uses the charged-orders input for positivity and the charged-spectrum input for both direct and adjoint orders. No parity probability is silently replaced by $p_-$.

### 6. Mixing and clock interpolation

With $s_1=\partial_0^c c_2-2\tau_1$ and $s_2=\partial_0^c c_1-2\tau_2$,

$$
s_1c_2-s_2c_1=2\widehat\delta/Z_N^2-W.
$$

Hence the physical fit obeys

$$
2-A=\frac{Z_N^2W}{\widehat\delta},\qquad
\mathfrak m=\frac{P}{\widehat\delta}.
\tag{8}
$$

The determinant floor and diagonal upper bounds imply matching upper and lower bounds on $|2-A|$ and $N|\mathfrak m|$. The spectral derivative with respect to a real clock $v$ is dominated because $|v-t|\le N/24$ gives $v-s\ge N/8$ and $N-v\ge v$. The same two diagonal signals dominate factors $(1+N|E|)(1+N|\sinh E|)$, including the mixed density through $2|d\omega|\le d\mu+d\mu_{\rm E}$. The quotient rule then gives the stated Lipschitz estimate (8) on the integer clocks in the macroscopic interval.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–2 | Positivity of $W$, reflected Ward formulas, and the mixed-density estimate are inherited from the pinned Ward-secant and original Ward-geometry inputs. | P1 |
| G2 | G-ASSUMPTION | §§3–6 | The two diagonal upper bounds and either physical determinant floor are assumptions; the conclusion is conditional on them. | P1 |
| G3 | G-THM | §5 | The two-parity conclusion depends on the pinned charged-spectrum and charged-orders theorems, including their direct/adjoint domain hypotheses. | P1 |
| G4 | G-SCOPE | conclusion | No Ward sign, regular root, common trajectory, continuum limit, or score follows. | P1 |

No P0 algebraic contradiction was found.

## Submitted checker replay

```sh
git show 4a4d5dfca8c89221c894d7b03471c7ed35e80d8e:n1/research/november_majorana_transfer_20261201/check_wilson_ward_gram_dec14.py | python3 -I -B -
```

```text
{'slack': 22, 'displacement': 22, 'central': 1782, 'reflection': 1782, 'mixed atom': 2450, 'mixing': 700, 'equal energy': 3150, 'full': 700, 'electric': 700, 'order': 700, 'vector': 700, 'fit1': 525, 'fit2': 525, 'kernel': 6300, 'opposite endpoints': 320, 'conditional': 320}
20698 exact checks passed
```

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
print("Independent Ward-gram diagnostic:", sum(hits.values()),
      "exact checks passed")
```

```text
{'atom Cauchy': 2772, 'fit identity': 594, 'equal energy K': 3168, 'K positivity': 9900, 'K majorant': 9900, 'mixed determinant orientation': 594, 'mixed numerator orientation': 594, 'Gram Cauchy': 594, 'kernel majorant': 594, 'central sign': 504, 'reflected energy': 504, 'parity endpoint inclusion': 896, 'conditional endpoint finite': 896}
Independent Ward-gram diagnostic: 31510 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the inherited source theorems.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
