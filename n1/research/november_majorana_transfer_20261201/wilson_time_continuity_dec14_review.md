# Technical review: updated Wilson time continuity

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01, D03 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The updated proof consistently establishes the all-\(h\) modulus estimate, the dyadic far-layer bound, boundary strips, real-cell interpolation, fractional-order summation, and locally uniform current-series majorant, conditional on the pinned sheet-roster/current-series/two-sided-time inputs. The endpoint paragraph is now correct for the Wilson class: constant single-time marginals yield the quantitative boundary-strip lower bound. The submitted checker passes 98,406 exact checks; the independent diagnostic passes 387,521 exact checks.

The result remains a bare time-coordinate statement. It does not establish the physical \(a^{-7/2}\) rescaling, contact renormalization, tuned Ward readings, or a common interacting limit.

I wrote neither reviewed file and supplied no proof step. I previously reviewed the predecessor time-continuity report; my earlier general-array objection is credited in the updated endpoint paragraph and is not a remaining Wilson-class defect. I also previously reviewed related current-series and joint odd-block reports; those are context, not evidence for this report.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_time_continuity_dec14.md` |
| Reviewed commit | `fe7421113103428de0e46707745c3ba322222e63` |
| Reviewed tree | `7aa7d4e4bf7539ff2262d68e4eba8b8d48d9d9a4` |
| Parent | `1f73a09867afd9d9f91e8cd01e459367891c2be1` |
| Parent tree | `422be3d48c2febc56a38c52e89d0b48aa127a0bb` |
| Input main | `7a038c7d8093a3654e7c7b6b8106b8771df52725` |
| Input-main tree | `1da4d2dc81607fae2875fcb7d0318c365e132283` |
| Reviewed diff | one modification to the predecessor manuscript; checker unchanged |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_time_continuity_dec14.md` | `b7fdcae40f96f597cee7109ce1b19c112adfedf9` | `bc4dd7da2c11e62af48a60d0fc1436d17846526cf67d4d9d7dcbb0ed7ff88e0e` |
| `check_wilson_time_continuity_dec14.py` | `284b58efdbbe27e7bf5bfe7012bf277d83d2266b` | `9b1ee4e1401bae5597caa7c6282d4b3a20cb8ee7ded910425da6394e87ea60f1` |

## Source pins

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `wilson_sheet_series_dec14.md` | `4a8fe6fce059745c810a8ae5920e37935aa570dd` | `348553c6f6b47c881adfa80b8c7dfc67b44efc6e16d008513e152409da9bf836` |
| `wilson_current_series_dec14.md` | `9bad20a79f500ee8c433562bf0dccec5d6111cd0` | `1ba2f66bf86a15664b2b4b63f31d3e1f920294bd096cccd527135c45f4a40db1` |
| `../joint65_20261211/wilson_two_sided_time_dec12_second.md` | `1eb269bd52c98777aa073a07a9537a12ea0fdc54` | `780ad1c046f396bbb8060cf411b63b38867258125b4187ecaa1f69a0b56600e2` |
| archived proposal `work/github_7695098052.txt` | — | `3bc921ee0408e6b9ba6f322388d2e0245e219428c5b3113995214fd04adec517` |

## Technical recheck

For an integer displacement \(H\), the near set \(d\le16|H|\) maps into \(d'\le17|H|\). The current-series close-pair estimate gives
$$
M_k(d\le vN)\le k!C^k
\left[\theta^{-(k-2)}v^{1-2\theta}+\frac{\beta^3}{N}\right].
$$
Since \(\beta\le B_0\log N\), maximizing \(x^3e^{-2\theta x}\) gives
$$
\frac{\beta^3}{N}\le C\theta^{-3}
\left(\frac{|H|}{N}\right)^{1-2\theta}.
$$

For \(d>16|H|\), the complex disk of radius \(d/16\) remains in one order chamber with positive real gaps. Imaginary thermal powers are unitary. Cauchy gives \(16|H|B/d\), with
$$
B=C^k\prod_i\sqrt{\frac{N}{d_{i-1}+d_i}}.
$$
The separated Hilbert-chain estimate on dyadic layers yields the first term of (1) after squaring and summing
$$
\sum_{l\ge0}2^{-(1+2\theta)l}\le2.
$$

The boundary strips are exact because simultaneous cyclic translation preserves the absolute squared coefficient and its supremum over the fixed readouts and masses. The real-cell interpolation identity is
$$
D_{k,j}(h)^2=(1-v)D_{k,j}(n/N)^2+vD_{k,j}((n+1)/N)^2,
\quad n=\lfloor Nh\rfloor,\quad v=Nh-n.
$$
Concavity of \(x^{1-2\theta}\) transfers the grid estimate to arbitrary real \(h\).

Taking \(\theta=1/(4L)\), \(L=\log(\mathrm e/|h|)\), gives the first line of (2). Taking \(\theta=1/(4\sqrt L)\), square roots and factorial Cauchy–Schwarz give the locally uniform series majorant. For \(0<s<1/2\), choosing \(\theta<1/2-s\) makes
$$
D(h)^2|h|^{-1-2s}\le C^k|h|^{-2(\theta+s)}
$$
integrable near zero.

## Endpoint recheck

The updated Wilson-specific statement is valid. At a fixed cutoff, simultaneous cyclic translation gives constant single-time marginals. The two boundary strips therefore give
$$
D_{k,j}(1/N)^2\ge\frac{2}{N}M_k(\mathrm{all}).
$$
For \(0<h\le1/N\), the same strips have measure \(Nh\) relative to the one-step strips, hence
$$
D_{k,j}(h)^2\ge2hM_k(\mathrm{all}).
$$
Thus the \(s=1/2\) integral diverges for every nonzero Wilson coefficient.

The independent diagnostic also retains a general-array witness \(a_t=t(N+1-t)\) showing that this quantitative lower bound requires the constant-marginal Wilson hypothesis. It does not contradict the updated proof.

## Scope and qualification table

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–3 | Complex-gap holomorphy and trace-norm convergence are inherited from the pinned sheet-roster and two-sided-time inputs. | P1 |
| G2 | G-SCOPE | conclusion | The result is for bare zero-extended time coordinates; it does not control physical \(a^{-7/2}\) factors, contact renormalization, tuned Ward readings, or a common interacting limit. | P1 |

No remaining algebraic contradiction was found.

## Submitted checker replay

```sh
git show fe7421113103428de0e46707745c3ba322222e63:n1/research/november_majorana_transfer_20261201/check_wilson_time_continuity_dec14.py | python3 -I -B -
```

```text
{'layer': 3780, 'disk': 14920, 'half': 14920, 'cyclic': 30017, 'near': 28899, 'strip': 360, 'total': 360, 'subcell': 324, 'jump': 324, 'blocks': 150, 'concavity': 4352}
total 98406
```

## Independent diagnostic

Source: `work/independent_wilson_time_continuity_dec14.py`.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


# Cyclic distance is 1-Lipschitz under an integer translation, and a near
# pair remains near after a displacement H.
for n in range(3, 24):
    def dist(x):
        return min(x % n, (-x) % n)
    for t, u, h in product(range(n), range(n), range(-n, n + 1)):
        a, b = dist(t - u), dist(t + h - u)
        check("cyclic Lipschitz", abs(a - b) <= abs(h))
        if a <= 16 * abs(h):
            check("near displacement", b <= 17 * abs(h))


# Exact disk/layer margins used by the Cauchy estimate, in sixteenth units.
for n in range(34, 161):
    for h in range(1, n // 32 + 1):
        for d in range(16 * h + 1, n // 2 + 1):
            level = ((d - 1) // (16 * h)).bit_length() - 1
            r = (16 * h) << level
            check("dyadic layer", r < d <= 2 * r and 16 * h * 2 ** level == r)
            for g in (d, n - d):
                for sign in (-1, 1):
                    lo = 16 * g + sign * 16 * h - d
                    hi = 16 * g + sign * 16 * h + d
                    check("Cauchy disk", 12 * g < lo <= hi < 20 * g)
                    check("real margin", lo >= 64 and lo - 16 >= 32)


# Concavity of the fractional power and the dyadic layer sum.
for q in range(2, 20):
    for p in range(1, q):
        for n in range(40):
            a = q * (q * n + p) - (q - p) ** 2 * n - p * p * (n + 1)
            check("fractional concavity", a >= 0 and
                  a * a >= 4 * n * (n + 1) * p * p * (q - p) ** 2)
for m in range(1, 18):
    for q in range(1, 12):
        ratio = F(1, 2) ** q
        check("layer summation", sum((ratio / 2) ** i for i in range(m)) <= 1 / (1 - ratio))


# The cell interpolation identity: each unit cell splits into fractions 1-v
# and v of the two neighboring integer shifts.
for n in range(2, 14):
    for step in range(-n, n + 1):
        for vnum in range(0, 11):
            v = F(vnum, 10)
            # A symbolic pair of squared sampled differences.
            left, right = F(step * step + 1), F((step + 1) ** 2 + 3)
            interpolated = (1 - v) * left + v * right
            check("cell interpolation", interpolated == left + v * (right - left))


# Direct counterexample to the manuscript's stronger endpoint lower bound
# D(h)^2 >= 2|h| M_all.  A smooth finite profile has positive jump energy,
# so the s=1/2 logarithmic divergence survives, but the stated coefficient
# 2 M_all is not valid.
N = 32
values = [F(t * (N + 1 - t)) for t in range(1, N + 1)]
extended = [F(0)] + values + [F(0)]
jump_energy = sum((extended[i + 1] - extended[i]) ** 2 for i in range(N + 1))
mass = sum(x * x for x in values)
check("endpoint lower-bound counterexample", N * jump_energy < 2 * mass)
check("endpoint divergence remains", jump_energy > 0)


print(dict(hits))
print("Independent Wilson time continuity:", sum(hits.values()), "exact checks passed")
```

```text
{'cyclic Lipschitz': 156653, 'near displacement': 152607, 'dyadic layer': 7680, 'Cauchy disk': 30720, 'real margin': 30720, 'fractional concavity': 6840, 'layer summation': 187, 'cell interpolation': 2112, 'endpoint lower-bound counterexample': 1, 'endpoint divergence remains': 1}
Independent Wilson time continuity: 387521 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
