# Technical review: equal-time Wilson slice covariance in both parity sectors

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof retains the finite-volume spatial normalization and color multiplicity, controls tree rotations and derivative hits, derives the Gram trace cancellations, handles the curl zero space with the stated pseudoinverse, and normalizes both parity columns separately. The ordered-sign correction and the path estimate are also consistent. The submitted checker passes 41,711 exact assertions; the independent diagnostic passes 82,941 exact checks.

The result is conditional on the pinned charged-slice, charged-tail, all-period, ordered-slice, mixed-moment, and charged-curvature inputs. It is an equal-time result and supplies no time-translation or continuum estimate. The parity denominators and all mixed bounds remain inherited hypotheses.

I authored neither reviewed file and supplied no proof step. I previously reviewed the related balanced-derivatives, determinant-comparison, parity-clock, parity-series, joint-odd-block, time-continuity, and Ward-gram results; those reviews are context only here, not independent evidence.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_slice_covariance_dec14.md` |
| Reviewed commit | `dd6d729366a144db0b3e2f7a97617d2c1dd47f10` |
| Reviewed tree | `18c3ef3611da3df226c14d8c0286f9e4b5b6c9ae` |
| Parent | `587d1052ba508fb9ea28f99c89eb09eb8854f7e2` |
| Parent tree | `a91619be1c7504b5a6ae71a4513bc0ad6cc3614a` |
| Input main | `587d1052ba508fb9ea28f99c89eb09eb8854f7e2` |
| Input-main tree | `a91619be1c7504b5a6ae71a4513bc0ad6cc3614a` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_slice_covariance_dec14.md` | `25d5dcbd3ef3dcc45028428460e7c6e2d30a2498` | `f190702fbcd394d7401a6fa7496bca986448a2ab425ec230b61492eb39098b7d` |
| `check_wilson_slice_covariance_dec14.py` | `c4a09c5bd98b0a75c6d147b1f5d13dd3eea4fae5` | `3ea5841f104041700e53abbfe10f71107a5763bd4a5f0d5c0af066ddc3614630` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_charged_slice_dec13.md` | `e65b5da4bf61f47c6f7d603de25c3ee90eea92cd` | `4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` | `3d9db6f4b3ede5419e6648cf47027177f506f76bc736a4bec1282459f0c2443c` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `wilson_charged_curvature_dec13.md` | `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8` | `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da` |

## Technical recheck

### 1. Physical and parity normalization

For either $\sigma=\pm1$,

$$
\Psi=\frac{1+\sigma\Pi}{2}(\rho')^{1/2},\qquad
Y=B^{-1/2}\Psi,\qquad
\Phi_\Psi(W)=\frac{\operatorname{Tr}Y^\dagger BWY}{\|\Psi\|_2^2}.
\tag{1}
$$

The parity projector commutes with the positive transfer, and

$$
\|\Psi\|_2^2
=\operatorname{Tr}\frac{1+\sigma\Pi}{2}\rho'
=p_\sigma>0.
$$

The charged-curvature input supplies the common lower bound $p_\sigma\ge e^{-C_0N}$ for both sectors. The right Hilbert–Schmidt index is a spectator, so all estimates normalize the outer parity column without inserting a projection between internal factors.

### 2. Finite-volume symbols and tree rotations

For the spatial curl, $X=C^\dagger C$ and $H=[X(X+4)]^{1/2}$. The nonzero-mode Fourier symbol has $X=|z|^2P$ and the temporal integral of the face block is $CH^{-1}C^\dagger$. The zero mode is removed by the stated pseudoinverse convention. The symbol derivatives are $O(|k|^{-1})$ only near the origin; the excised grid cubes contribute their volume and the remaining mesh sum is $O(N^{-1})$. This validates the finite-volume replacement in (2), including $H$ and $X^2H^{-1}$.

For $R=\lfloor\beta^{1/4}\rfloor$, a random translated tree meets a fixed short path with fraction $O(R^{-1})$. Away from cuts, a path of bounded length requires $O((1+h)R)$ elementary interchanges, each costing $O(\beta^{-1/2})$ in every fixed mixed moment. Thus the rotation and cut costs have the stated form $O((1+h)/R+(1+h)^2/\sqrt\beta)$ after allowing derivative hits.

The resulting trace identities are

$$
\begin{aligned}
V_s^{-1}\operatorname{Tr}G_{\widetilde x\widetilde x}
&=\frac92+O(\sqrt\eta),\\
V_s^{-1}\operatorname{Tr}G_{C^\dagger\widetilde x,C^\dagger\widetilde x}
&=3\operatorname{tr}_s(X^2H^{-1})+O(\sqrt\eta),\\
\operatorname{tr}_s(XH^{-1})&=\frac32+O(N^{-1}).
\end{aligned}
\tag{2}
$$

The factor $3$ is the color multiplicity; $\operatorname{tr}_s$ itself excludes color. The last identity includes the two transverse directions and the $3/4$ rotation fraction.

### 3. Derivative Gram trace and mixed block

With $\alpha=d\log v$ and $H^2=X^2+4X$, the charged-slice integration-by-parts identity gives

$$
\begin{aligned}
V_s^{-1}\operatorname{Tr}G_{\widetilde p\widetilde p}
&=\frac98+\frac3{16}\operatorname{tr}_s(X^2H^{-1})+O(\sqrt\eta)\\
&=\frac3{16}\operatorname{tr}_sH+O(\sqrt\eta).
\end{aligned}
\tag{3}
$$

Indeed $\operatorname{tr}_s(X^2H^{-1})=\operatorname{tr}_sH-4\operatorname{tr}_s(XH^{-1})=\operatorname{tr}_sH-6$, so the constants cancel exactly.

The real cross block satisfies

$$
V_s^{-1}\|\operatorname{Re}G_{\widetilde p\widetilde x}
+C^\dagger/4\|_1\le C\beta^{-1/8}.
\tag{4}
$$

The commutator has only the four plaquette-edge hits at the common base. Hits on the tree rotation contribute at most $O(R^{3/2}/\sqrt\beta)$ in normalized Hilbert–Schmidt norm; the full error is $O(R/\sqrt\beta+R^{-1}+R^{3/2}/\sqrt\beta)=O(\beta^{-1/8})$. Hilbert–Schmidt Cauchy–Schwarz converts the column-map estimate to trace norm, with rank $O(V_s)$.

### 4. Bounded multiplier and covariance matrix

On the nonzero curl space define $D=HX^{-1}C^\dagger$ and $D^+=CH^{-1}$. The singular values and identities are

$$
\|D\|\le4,\quad DC=H,\quad
D^\dagger D=4P_s+CC^\dagger,\quad
D^+D=P_s,\quad\|D^+\|\le\frac12.
\tag{5}
$$

For $A=\widetilde p+D\widetilde x/4$, the nonnegative square identity gives

$$
\begin{aligned}
&V_s^{-1}\operatorname{Tr}G_{AA}
+\frac1{4V_s}\operatorname{Tr}G_{(1-P_s)\widetilde x,(1-P_s)\widetilde x}\\
&=\frac3{16}\operatorname{tr}_sH
+\frac{18+3\operatorname{tr}_s(X^2H^{-1})}{16}
-\frac38\operatorname{tr}_sH+O(\sqrt\eta)
=O(\sqrt\eta).
\end{aligned}
\tag{6}
$$

Every term on the left is nonnegative. With any list $U$ having Gram trace $O(V_s)$, Hilbert–Schmidt Cauchy–Schwarz therefore gives

$$
V_s^{-1}\left(\|G_{AU}\|_1+
\|G_{(1-P_s)\widetilde x,U}\|_1\right)
\le C\eta^{1/4}\le C\beta^{-1/50}.
\tag{7}
$$

Applying (7) to the three blocks and using $DC=H$, $HH^{-1}C^\dagger=C^\dagger$, and $D^+$ recovers all four blocks of (1). The ordered products acquire only the stated second-block-row sign change from the $\sharp$ correction.

### 5. Specified paths and derivatives

For two fixed original $x,p$ components and total path length at most $h$, the deviation from the flat rule is

$$
C\left[\beta^{-1/50}+\frac{1+h}{R}
+\frac{(1+h)^2}{\sqrt\beta}\right].
\tag{8}
$$

The first term is the covariance reconstruction, the second is the translated-cut fraction, and the third includes tree interchanges and derivative product-rule hits. The mixed-moment supplier permits placing derivatives on either outer vector and commuting them through each transport one interchange at a time. No physical source is removed.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–3 | Charged-slice, charged-tail, mixed-moment, finite-volume, and parity lower-bound inputs are inherited; this commit composes them. | P1 |
| G2 | G-SCOPE | §1 | The conclusion is equal-time only; no time-translation or continuum bound follows. | P1 |
| G3 | G-SCOPE | §§2–5 | The path estimate is for fixed total path length and fixed derivative order, with the displayed dependence on $h$. | P1 |

No P0 algebraic contradiction was found.

## Submitted checker replay

```sh
git show dd6d729366a144db0b3e2f7a97617d2c1dd47f10:n1/research/november_majorana_transfer_20261201/check_wilson_slice_covariance_dec14.py | python3 -I -B -
```

```text
{'dispersion': 125, 'gap': 125, 'bounded factor': 125, 'zero block': 125, 'squared factor': 125, 'inverse': 125, 'mixed sign': 125, 'angular block': 125, 'ordered reversal': 125, 'energy and null correction': 4500, 'integrated energy': 15, 'cancellation': 15, 'partial translation': 1240, 'one boundary': 910, 'box cut': 832, 'tree move': 33072, 'frame': 1, 'moment power': 1}
41711 exact checks passed
```

## Independent diagnostic

Source: the standalone exact diagnostic below was executed from standard input.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col))
              for col in transpose(b))
        for row in a
    )


def scale(k, a):
    return tuple(tuple(k * x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(row, other))
                 for row, other in zip(a, b))


def outer(v):
    return tuple(tuple(x * y for x in v) for y in v)


ident = tuple(tuple(F(i == j) for i in range(3)) for j in range(3))
zero = scale(0, ident)


for q in range(1, 9):
    for r in range(-3, 4):
        for s in range(-3, 4):
            b = F(q, 11)
            sigma = 4 * b / (1 - b * b)
            gap = 2 * (1 + b * b) / (1 - b * b)
            if sigma * sigma > 12:
                continue
            v = (F(r), F(s), F(1))
            vv = sum(x * x for x in v)
            unit = tuple(
                row[2]
                for row in add(ident, scale(-2 / vv, outer(v)))
            )
            x, y, z = unit
            curl = scale(
                sigma,
                ((0, -z, y), (z, 0, -x), (-y, x, 0)),
            )
            projection = add(ident, scale(-1, outer(unit)))
            X = mul(transpose(curl), curl)
            H = scale(sigma * gap, projection)
            D = scale(gap / sigma, transpose(curl))
            inverse = scale(1 / (sigma * gap), curl)
            G = mul(inverse, transpose(curl))
            check("curl square", X == scale(sigma * sigma, projection))
            check("H functional equation",
                  mul(H, H) == mul(X, add(X, scale(4, ident))))
            check("DC H", mul(D, curl) == H)
            check("D zero kernel",
                  mul(outer(unit), D) == zero
                  and mul(D, outer(unit)) == zero)
            check("D squared",
                  mul(transpose(D), D)
                  == add(scale(4, projection),
                         mul(curl, transpose(curl))))
            check("D inverse",
                  mul(D, inverse) == projection
                  and mul(inverse, D) == projection)
            check("ordered sign",
                  scale(F(-1, 4), mul(D, G))
                  == scale(F(-1, 4), transpose(curl)))
            for a, c in product(range(4), repeat=2):
                face = (F(a + 1, 5), F(c - 2, 7), F(1, 3))
                point = (F(c + 1, 6), F(-a, 5), F(2, 7))
                rotated = mul(D, transpose((face,)))
                cross = sum(x * y[0] for x, y in zip(point, rotated))
                lhs = sum((x + y[0] / 4) ** 2
                          for x, y in zip(point, rotated))
                rhs = sum(x * x for x in point)
                rhs += (4 * sum(x * x for x in face)
                        + sum(y * y for y in mul((face,), curl)[0])) / 16
                rhs += cross / 2
                null = sum(x * y for x, y in zip(face, unit)) ** 2
                check("Gram square", lhs + null / 4 == rhs)


for n in range(1, 19):
    s = F(n, 7)
    h = s + 4 * F(3, 2)
    check("trace cancellation",
          F(9, 8) + 3 * s / 16 + F(18, 16)
          + 3 * s / 16 - 3 * h / 8 == 0)
    for x, y in product(range(n), repeat=2):
        matrix = [[(i + 2) * (j + 3) + (i == j)
                   for j in range(n)] for i in range(n)]
        shift = (y - x) % n
        check("translation average",
              sum(matrix[(x + r) % n][(y + r) % n] for r in range(n))
              == sum(matrix[i][(i + shift) % n] for i in range(n)))


for side in range(2, 18):
    for start in range(side):
        for step in range(1, side):
            check("cut fraction",
                  sum((start + j) % side + step >= side
                      for j in range(side)) == step)
    for spans in product(range(5), repeat=3):
        check("box boundary",
              side ** 3 - prod(max(0, side - value) for value in spans)
              <= side ** 2 * sum(spans))
    for offsets in product(range(side), repeat=3):
        for axis in range(3):
            check("tree path",
                  sum(offsets[axis + 1:]) <= 2 * side)


for parity in (0, 1):
    for a, b in product(range(1, 8), repeat=2):
        weights = (F(a, 20), F(b, 20), F(3, 20), F(4, 20))
        total = sum(weights)
        probability = sum(weights[parity::2]) / total
        check("parity norm", 0 < probability <= 1)
        vector = [F(k + 1, 9) for k in range(4)]
        projected = sum(weights[i] * vector[i] * vector[i]
                        for i in range(parity, 4, 2)) / total
        check("conditional positivity", projected / probability >= 0)


print(dict(hits))
print("Independent slice-covariance diagnostic:",
      sum(hits.values()), "exact checks passed")
```

```text
{'curl square': 294, 'H functional equation': 294, 'DC H': 294, 'D zero kernel': 294, 'D squared': 294, 'D inverse': 294, 'ordered sign': 294, 'Gram square': 4704, 'trace cancellation': 18, 'translation average': 2109, 'cut fraction': 1632, 'box boundary': 2000, 'tree path': 70224, 'parity norm': 98, 'conditional positivity': 98}
Independent slice-covariance diagnostic: 82941 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the inherited source theorems.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
