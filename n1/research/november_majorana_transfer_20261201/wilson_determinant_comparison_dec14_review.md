# Technical review: first loss of the Wilson determinant and regular-zero interval

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof correctly keeps the forward and reflected spectral branches, proves the shifted low-energy comparison at fixed bare mass, retains the half-first-loss quantifiers without assuming monotonicity, and derives the negative-side gain with the correct $c-2\theta$ margin. The direct/reflected multiplier signs, compensation powers, determinant perturbations, and clock rescalings are consistent. The submitted checker passes 17,146 exact assertions; the independent diagnostic passes 30,275 exact checks.

The result is conditional on the pinned signed-clock, parity-clock, balanced-derivatives, one-loop-exclusion, shifted-winding, power-clock, and moving-clock inputs. The rate of the cumulative discrepancy, the physical determinant floor, the sign at the physical endpoint, and a regular residual at $N/3$ remain open.

I authored neither reviewed file and supplied no proof step. I previously reviewed the related balanced-derivatives, parity-clock, parity-series, joint-odd-block, time-continuity, and Ward-gram results; those reviews are context only here, not independent evidence. The saved determinant-comparison proposal is treated as external proposal input.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_determinant_comparison_dec14.md` |
| Reviewed commit | `41b5e2417fd5434b54aa1e9d21487c227447d46a` |
| Reviewed tree | `f7a1214164fea05c1e7acbb0d387cd4c2e98e28e` |
| Parent | `e7bcef36c02bb55157604691d18d1dba734d4368` |
| Parent tree | `c670da4d4d00a32254410e0c67e5c4b23158ca42` |
| Input main | `1a0a748d3c970f62291a0e917bde8c9b18f16e15` |
| Input-main tree | `28b6db2dab37b0cbbf67f2d996cd220fce09b9a9` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_determinant_comparison_dec14.md` | `d2419ee46dbbe882013e5046e1f87381a25ed111` | `3573118549bf489566ca77a6c02977be8c9f0f6d552b47dd4f86b616a3d65d0f` |
| `check_wilson_determinant_comparison_dec14.py` | `8c2616abc7770aade666be2bed4b438388788b90` | `32ea0958d0ce6b8674b298cfc1face1f31380048f817aece4529d5004b62371e` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` | `2fd47ffccad9c452625821b54b6bf8634960b7df6abdad5cbadb6895b429167f` |
| `wilson_parity_clock_dec14.md` | `8575d52db047ec1696a67c9d4a96e16cda331acc` | `bba1c8690d2bb98e58626ac455767856f5d4acbabe8143e73f8493af6bd8299b` |
| `wilson_balanced_derivatives_dec14.md` | `f41a57a5a74ffc8eea959369157cdefe5a646198` | `dde34995c73409ff338bb1a5e97ac5165a513478bd9ab2f1a696fd76c4ac4f2f` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |
| `wilson_power_clocks_dec13.md` | `1bfdf9718860d7a855370e2c22abe80be90548b1` | `196cfd8dc01b64d0a5a53620e6cb69145ac8c657de0dbd48b2e6c2e2d5a9cde9` |
| `wilson_moving_clocks_dec13.md` | `d8839aafac0c89d7cc28ad2a99c71d3a32375bea` | `a77bef40eaea376a79d5430c06d79054989517a9d27ac3e73bdf3775f39d3a2b` |

The saved proposal `work/github_7698241852.txt` has SHA-1 `9806e26a64419fc3d4c8ac7f9db5f9e5dda7b90b` and SHA-256 `58aeef703f98b91ffb9cba16605a36ae8ee9f9da21f358b992ae096f148690f9`.

## Technical recheck

### 1. Fixed-mass comparison and discrepancy floor

At separation $t$, set $A=t^{-4}e^{-tE_*}$ and $D=|m|+1/t$. The signed-clock forward lower bound

$$
cA^2D\le C_2V_2-C_1V_1\le CA^2D
$$

is retained. The cumulative signed-energy discrepancy is $\epsilon_N(m)$, including its $N^{-4}$ floor. On the range $-\theta g^2\le m\le1/2592$, the shifted odd thermal estimate gives

$$
p_-\le e^{-N(E_*+3\gamma g^2)}.
\tag{1}
$$

For $m\ge0$ this is supplied by shifted winding. For $-\theta g^2\le m<0$, choose $2\theta<c<c'<\alpha_*$; then

$$
\log(1+m+cg^2)-E_*
=\log(1+m+cg^2)+\log(1+m)
\ge(c-2\theta)g^2-Cg^4.
\tag{2}
$$

The negative-side margin is therefore positive and is not replaced by the positive-mass estimate.

The parity-conditioned odd endpoint bound and the two reference cuts give actual low-band mass at most $Ce^{-2\gamma Ng^2}$, while the balanced-derivatives lower density gives reference mass $c(\gamma g^2)^4$. Hence

$$
\epsilon_N(m)\ge c_\theta g^8.
\tag{3}
$$

This is a per-mass statement on the stated interval; it is not merely the supremum-over-mass convergence.

### 2. Direct and reflected multipliers

For $f_t(E)=e^{-tE}/(1+e^{-NE})$, both signs and both reflected orders are retained. On the low band $|E|\le E_*+\gamma g^2$, the odd endpoint gives

$$
\int_{|E|\le r}f(E)\,d\mu(E)
\le Cp_-\sup_{|E|\le r}e^{N|E|}f(E),
\qquad r=E_*+\gamma g^2.
\tag{4}
$$

The multiplier estimates on the complement use $|\sinh E|^j e^{-t|E|}$, with $j=0,1$. The lower side $|E|<E_*$ has no reference mass and is controlled by the actual low-band estimate. The upper side uses the balanced cumulative bound

$$
\mu(|E|\le E_*+u)\le C(u^4+\epsilon_N(m)).
\tag{5}
$$

Integration by parts on the two half-lines, with the common cut assigned once, gives the entry and difference errors

$$
C D^j e^{-tE_*}\epsilon_N(m).
\tag{6}
$$

This checks the direct branch, reflected branch, and the sign of the central difference separately. For $|m|\le B/t$, the whole-line variation estimate removes the shifted-threshold hypothesis with a $B$-dependent constant.

### 3. First-loss quantifiers and compensation powers

Telescope the two independent products using the forward bounds. Writing $q=t^4\epsilon_N(m)$, the determinant and numerator perturbations are respectively

$$
CA^2D(q+q^2),\qquad CA^2D^2(q+q^2).
\tag{7}
$$

For $q$ sufficiently small, the determinant keeps at least half its forward value. For the converse, put $y=tg^2$ and $G=\epsilon_N(m)/g^8$. The upper bound is

$$
C_\theta e^{-c_\theta y}(1+Gy^4)^2.
\tag{8}
$$

Choosing $y\ge C_\theta[1+\log(1+G)]$ absorbs the polynomial factor into half the forward lower constant. The first integer at which the determinant is at most half its forward value therefore obeys

$$
c_\theta\epsilon_N(m)^{-1/4}\le T(m)
\le \frac{C_\theta}{g^2}
\left[1+\log\left(1+\frac{\epsilon_N(m)}{g^8}\right)\right].
\tag{9}
$$

No monotonicity of the actual determinant is used. The first loss is defined by the first integer satisfying the inequality, and nonemptiness follows from (8). Since (3) gives $\epsilon_N^{-1/4}\le Cg^{-2}$, the later regular-zero interval is at most $C\beta$.

### 4. Regular-zero interval

For $t_0\le t\le c_0\epsilon_N^{-1/4}$ and $m\in[-B/t,B/t]$, the signed-clock quotient obeys

$$
\left|\frac{P_t}{\widehat\delta_t}
-\sinh(\log(1+m))\right|
\le C_{B,\theta}\left[\frac{|m|}{t}+t^{-4}
+D t^4\epsilon_N(m)\right].
\tag{10}
$$

The small-$m$ clause in the pinned comparison supplies the endpoints even when the interval extends outside $-\theta g^2$; this is why the endpoint argument does not silently apply (1) beyond its stated mass window. At $m=\pm B/t$, the leading term has opposite strict signs after $t_0$ is chosen large. Continuity in bare mass then gives a zero with positive determinant. Absorbing the $|m|$ terms at every zero yields

$$
|m|\le C_{B,\theta}\left(t^{-4}+t^3\epsilon_N(m)\right).
\tag{11}
$$

If additionally $t\to\infty$ and $t^7\epsilon_N\to0$, the moving-clock local expansion may be applied to obtain the stated $t^4m\to-21/2$ consequence. This is conditional on that stronger discrepancy rate.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–2 | The per-mass discrepancy, shifted winding, negative-side gain, parity endpoint, and threshold density are imported conditional suppliers. | P1 |
| G2 | G-ASSUMPTION | §§1, 3–4 | The forward determinant lower bound and the physical determinant/numerator floors are not proved by this commit. | P1 |
| G3 | G-SCOPE | §§3–4 | No monotonicity or rate for $\epsilon_N$ is claimed; the regular-zero and $t^4m$ statements require exactly the displayed ranges and extra rate. | P1 |
| G4 | G-SCOPE | conclusion | No physical endpoint sign, regular residual at $N/3$, common trajectory, continuum theorem, or score follows. | P1 |

No P0 algebraic contradiction was found.

## Submitted checker replay

```sh
git show 41b5e2417fd5434b54aa1e9d21487c227447d46a:n1/research/november_majorana_transfer_20261201/check_wilson_determinant_comparison_dec14.py | python3 -I -B -
```

```text
{'two signs': 540, 'odd endpoint': 540, 'derivative': 540, 'thermal difference': 540, 'forward or reverse': 540, 'exponential absorption': 1070, 'dyadic tail': 1070, 'gain': 200, 'determinant': 2176, 'numerator': 2176, 'before loss': 2176, 'quotient': 2176, 'time and mass': 1134, 'earlier clock': 1134, 'reference shift': 1134}
17146 exact checks passed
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


for n in range(36, 183, 3):
    for z, b in product((F(17, 16), F(8, 7), F(9, 7)), repeat=2):
        if z > b:
            continue
        odd = z ** n / (1 + z ** n)
        even = 1 / (1 + z ** n)
        for t in (8, n // 4, n // 3, n // 2):
            for w in (z, 1 / z):
                f = w ** (-t) / (1 + w ** (-n))
                x = (w - 1 / w) / 2
                check("multiplier sign", f <= z ** (-t))
                check("odd-weight endpoint",
                      f * (odd + even) <= 2 * even * b ** (n - t))
                check("derivative endpoint",
                      abs(x) * f * (odd + even)
                      <= (b - 1 / b) * even * b ** (n - t))
                check("difference identity",
                      f * x == (w ** (1 - t) - w ** (-t - 1))
                      / (2 * (1 + w ** (-n))))
                check("reflected multiplier",
                      f == (1 / w) ** t / (1 + (1 / w) ** n))


for den in range(4, 80):
    g2 = F(1, den)
    theta = F(1, 3)
    for c in (F(7, 8), F(9, 10), F(11, 10)):
        for j in (-1, 0):
            m = j * theta * g2
            ratio = ((1 + m + c * g2) * (1 + m)
                     if m < 0 else (1 + m + c * g2) / (1 + m))
            check("negative gain", ratio >= 1 + g2 / 10)


def determinant(a, b):
    return a[0] * b[1] - a[1] * b[0]


for r in range(1, 48):
    eps = F(1, 1000 + r)
    c = (F(2), F(1))
    u = (F(1), F(2))
    v = (F(1), F(3))
    d0 = determinant(c, v)
    p0 = determinant(u, v)
    for signs in product((-1, 1), repeat=6):
        x = (c[0] + eps * signs[0], c[1] + eps * signs[1])
        y = (u[0] + eps * signs[2], u[1] + eps * signs[3])
        z = (v[0] + eps * signs[4], v[1] + eps * signs[5])
        d = determinant(x, z)
        p = determinant(y, z)
        check("determinant perturbation",
              abs(d - d0) <= 10 * eps + 2 * eps * eps)
        check("numerator perturbation",
              abs(p - p0) <= 10 * eps + 2 * eps * eps)
        check("half-first loss", d > d0 / 2)
        check("quotient control",
              abs(p / d - p0 / d0) * d * d0
              <= abs(p - p0) * d0 + abs(d - d0) * abs(p0))


for r, t in product(range(2, 43), range(1, 50)):
    eps = F(1, r ** 8)
    g2 = F(1, r * r)
    check("mass-time conversion",
          1 + t ** 4 * eps
          == 1 + (t * g2) ** 4 * (eps / g2 ** 4))
    check("earlier clock scale",
          (r * r) ** 4 * eps == 1 and r ** 8 * eps == 1)
    check("reference compensation",
          (t ** 3 * eps + F(1, t ** 4)) * t ** 4
          == 1 + t ** 7 * eps)


print(dict(hits))
print("Independent determinant-comparison diagnostic:",
      sum(hits.values()), "exact checks passed")
```

```text
{'multiplier sign': 2352, 'odd-weight endpoint': 2352, 'derivative endpoint': 2352, 'difference identity': 2352, 'reflected multiplier': 2352, 'negative gain': 456, 'determinant perturbation': 3008, 'numerator perturbation': 3008, 'half-first loss': 3008, 'quotient control': 3008, 'mass-time conversion': 2009, 'earlier clock scale': 2009, 'reference compensation': 2009}
Independent determinant-comparison diagnostic: 30275 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the inherited source theorems.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
