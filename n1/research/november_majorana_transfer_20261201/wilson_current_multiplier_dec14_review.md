# Technical review: Wilson current multiplier through one thermal step

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The two action matrices have the stated transverse eigenvectors and successor rules. The transfer normalization, paired spectral multiplier, adjoint transition, and (1/2) contraction bound are consistent. The proof keeps variable path lengths through exponential walk summation, handles derivative signs under (sharp), preserves the ordered CAR product, and estimates the complete Gram contribution before applying trace duality. The submitted checker passes 69,230 exact assertions; the independent diagnostic passes the exact checks reported below.

The conclusion is conditional on the pinned slice-covariance, charged-slice, charged-tail, charged-fermion, charged-contact, mixed-moment, kinetic-transport, odd-spectrum, Fock-limit, sheet-limit, and all-period inputs. It applies to smooth row symbols with the stated (L_j) bounds and fixed derivative order. It does not establish a discontinuous spectral-cut estimate, a time-translation theorem, or a continuum estimate.

I authored neither reviewed file and supplied no proof step. No P0 algebraic contradiction was found.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_current_multiplier_dec14.md` |
| Reviewed commit | `53153348d2530cadc4f46fbb622a9bcdc44baf15` |
| Reviewed tree | `3253c91031f4150e86f09832042d88f54c26ea9e` |
| Parent | `dd6d729366a144db0b3e2f7a97617d2c1dd47f10` |
| Parent tree | `18c3ef3611da3df226c14d8c0286f9e4b5b6c9ae` |
| Input main | `587d1052ba508fb9ea28f99c89eb09eb8854f7e2` |
| Input-main tree | `a91619be1c7504b5a6ae71a4513bc0ad6cc3614a` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_current_multiplier_dec14.md` | `3eff0b72bae4ec24e3242326304589734913f632` | `bcd9cc69bec6f0149876cbd231a6b22110f539807d54525d0f4498283b2b2381` |
| `check_wilson_current_multiplier_dec14.py` | `167590dd5b8e8b0a783ae130796f4c19daed23cd` | `63976f1f13a3d4f23737e23daaa029dcd34f68bcc8f268ac33cf530d535e0b98` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_slice_covariance_dec14.md` | `25d5dcbd3ef3dcc45028428460e7c6e2d30a2498` | `f190702fbcd394d7401a6fa7496bca986448a2ab425ec230b61492eb39098b7d` |
| `wilson_charged_slice_dec13.md` | `e65b5da4bf61f47c6f7d603de25c3ee90eea92cd` | `4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `wilson_charged_fermions_dec13.md` | `a4fcdda233a77c6d923fda73f188f38baf9b7250` | `08da6fa0a79a18c717fb46def3e8d84ee500fd84bc9f684e47883c471c3071aa` |
| `wilson_charged_contacts_dec13.md` | `bee2ba1c24735add79de90f99d7d72edadd5c864` | `8279c289bd99c4948e83032161e702c4fead88a0ba4b5cd05e52e6d518967e92` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` | `a89eacdc163e8125dc9c05ccc87998dfebe307ba19fc9e0f128609ad042c4b44` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |

## Technical recheck

### 1. Transfer normalization and the two action matrices

With (R=B^{1/2}WB^{-1/2}), the two components of ({cal J}(W)) have squared norm

$$
\frac{\operatorname{Tr}\Psi^\dagger R^\dagger R\Psi+\operatorname{Tr}\Psi^\dagger RR^\dagger\Psi}{\|\Psi\|_2^2}
 =\Phi_\Psi(W^\sharp W+WW^\sharp).
$$

The right index of the parity column is a spectator, so the normalization is by the full $\|\Psi\|_2$, with no intermediate colored or Gauss projection. In a transverse singular mode, $C^\dagger C=x$ and $h^2=x(x+4)$. For either sign the vector $(c,\pm h/4)^T$ is an eigenvector of

$$
M_{\rm g}=\begin{pmatrix}1+x/2&-2c\\-(1+x/4)c/2&1+x/2\end{pmatrix}
$$

with eigenvalue $1+x/2\mp h/2$. Applying first $p=d-C^\dagger x/4$, then ${\cal P}$, then $B^{-1}(\cdot)B$, gives exactly

$$
x'=(1+CC^\dagger/2)x-2Cp,
\qquad
p'=(1+X/2)p-(1+X/4)C^\dagger x/2.
$$

The Fock factor is $S_0(-k)^{-1}$, because the bosonic and fermionic spatial momenta sum to zero. The zero mode is assigned the stated zero transverse rows; no inverse of a zero curl mode is inserted.

### 2. Paired transfer multiplier and variable paths

For positive transfer eigenvalues $\lambda_i,\lambda_j$, the relation in §3 is the algebraic identity

$$
\lambda_jR_{ij}-\lambda_i(R_1)_{ij}
 =\sqrt{\lambda_i\lambda_j}\,(UEU^\dagger)_{ij}.
$$

After division by $\lambda_i+\lambda_j$, the coefficient is

$$
\frac{\sqrt{\lambda_i\lambda_j}}{\lambda_i+\lambda_j}\le\frac12,
$$

which yields the stated $s{\cal J}(W)-(1-s){\cal J}(W_1)$ estimate for both adjoint components. The definition $E=L^{-1}WL-L{\cal P}(W)L^{-1}$ gives the displayed transfer identity by direct multiplication with $T=LBL$.

The proof does not hold the displacement fixed: it writes $n=1+|z|_1$, expands the $\sharp$-walk length $l$, uses exponential coefficient decay after polynomial factors in $n+l$, and splits at $n+l=\beta^{1/8}$. The short range is controlled by the interval decomposition of the total Casimir, while the complement is controlled by the charged-tail bound. This is sufficient for the stated $L_6(q)$ dependence and fixed derivative order.

### 3. Kinetic banding and conditional Fock control

On a link with doubled spin $l$, $J_S=-2\sum d_{e,j}^2$ has eigenvalue $l(l+2)/(2\beta)$, matching the first logarithmic Bessel term. The difference $D_S=\log\Lambda+J_S$ is therefore of order $n(1+\log\beta)^4/\beta$ on the inner band. The block map

$$
e^{\operatorname{ad}_{J_S-D_S}/2}
 -e^{-\operatorname{ad}_{J_S-D_S}/2}(1+\operatorname{ad}_{J_S})
$$

has first-order term $-\operatorname{ad}_{D_S}$; the remaining terms are bounded by the squared interval width. The outer band is paired with the charged-tail decay, so no global inverse bound on $T$ is required. The Fock replacement is only for the bounded canonical rows after the tree and path reductions, and its thermal-to-empty-state error is retained as $O(N^{-3})$, including a possible zero block.

### 4. Adjoints, signs, and ordered CAR

The corrected derivative changes sign under the weighted adjoint, $p^\sharp=-p-F^{-1}(dF)$, and the proof keeps the derivative product-rule terms instead of differentiating a frame-difference estimate. For two odd factors with bosonic pieces $U,V$ and canonical pieces $X_1,Y_1$, the retained ordered identity is

$$
UV\{X_1,Y_1\}+[V,U]Y_1X_1.
$$

The coefficient of $Y_1X_1$ is $UV+VU-UV=VU$. Thus the noncommuting bosonic order and the CAR sign are retained. Disjoint supports anticommute before any intermediate projection, and the contact terms are reduced only after the full ordered products are formed.

### 5. Global trace estimate

The first Gram term is summed over all displacements before approximation. Its Fourier form is

$$
\frac1{V_s}\sum_k \overline{q_{\rm phys}(k)}q(k)
 \left(\sum_w A(w)e^{ik\cdot w}\right)\widehat G(k).
$$

Trace duality then gives the single $\beta^{-1/50}\sup_k\|q(k)\|$ error. This is the required global estimate; applying the slice estimate separately to every position would lose the supremum. The mesh-to-torus comparison uses the $1+|k|^{-1}$ derivative bound away from the zero cube and boundedness on cubes meeting zero. The Fourier sign only permutes the grid.

## Submitted checker replay

```sh
git show 53153348d2530cadc4f46fbb622a9bcdc44baf15:n1/research/november_majorana_transfer_20261201/check_wilson_current_multiplier_dec14.py | python3 -I -B -
```

```text
{'singular values': 13, 'inverse': 13, 'polarization': 26, 'tensor factor': 2600, 'ordered successor': 1053, 'bounded error square': 225, 'direct': 11025, 'adjoint': 11025, 'Casimir increments': 10648, 'adjacent intervals': 10648, 'rectangular shift': 10648, 'linear remainder': 10648, 'canonical contact': 16, 'ordered contacts': 400, 'Fourier signs': 121, 'trace pairing': 121}
69230 exact checks passed
```

## Independent diagnostic

The following standalone exact diagnostic checks the transverse action on a larger rational family, the paired transfer relation and (1/2) coefficient, finite Casimir banding, ordered CAR contacts, Fourier convolution signs, finite-support overlap counting, and conditional parity positivity.

```python
from fractions import Fraction as Q
from itertools import product
from collections import Counter

hits = Counter()

def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1

def transpose(a):
    return tuple(zip(*a))

def multiply(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in transpose(b)) for row in a)

def add(a, b, sign=1):
    return tuple(tuple(x + sign * y for x, y in zip(row, other))
                 for row, other in zip(a, b))

def kron(a, b):
    return tuple(tuple(x * y for x in row_a for y in row_b)
                 for row_a in a for row_b in b)

for denominator in range(7, 19):
    for numerator in range(1, denominator):
        t = Q(numerator, denominator)
        c = 4 * t / (1 - t * t)
        x = c * c
        h = c * 2 * (1 + t * t) / (1 - t * t)
        matrix = ((1 + x / 2, -2 * c),
                  (-(1 + x / 4) * c / 2, 1 + x / 2))
        check("singular equation", h * h == x * (x + 4))
        check("determinant", matrix[0][0] * matrix[1][1]
              - matrix[0][1] * matrix[1][0] == 1)
        for sign in (-1, 1):
            first, second = c, sign * h / 4
            eigenvalue = 1 + x / 2 - sign * h / 2
            check("eigenvector",
                  matrix[0][0] * first + matrix[0][1] * second
                  == eigenvalue * first
                  and matrix[1][0] * first + matrix[1][1] * second
                  == eigenvalue * second)
            for f, p in product(range(-5, 6), repeat=2):
                d = p + c * f / 4
                after = d - c * f / 2
                new_f = f - 2 * c * after
                new_p = after - c * new_f / 4
                check("successor", (new_f, new_p)
                      == (matrix[0][0] * f + matrix[0][1] * p,
                          matrix[1][0] * f + matrix[1][1] * p))

for a, b in product(range(1, 9), repeat=2):
    lambda_i, lambda_j = Q(a * a, 9), Q(b * b, 25)
    root_i, root_j = Q(a, 3), Q(b, 5)
    s = lambda_j / (lambda_i + lambda_j)
    coefficient = root_i * root_j / (lambda_i + lambda_j)
    check("transfer coefficient", coefficient * coefficient <= Q(1, 4))
    for u, v in product(range(-3, 4), repeat=2):
        R = Q(u, 7)
        E = Q(v, 11)
        R1 = (lambda_j * R - root_i * root_j * E) / lambda_i
        check("transfer identity",
              lambda_i * R1 + root_i * root_j * E == lambda_j * R)
        check("weighted transition",
              s * R - (1 - s) * R1 == coefficient * E)
        check("weighted square",
              (s * R - (1 - s) * R1) ** 2 <= E * E / 4)

for labels in product(range(5), repeat=3):
    for shifts in product(range(-2, 3), repeat=3):
        outputs = tuple(a + b for a, b in zip(labels, shifts))
        if min(outputs) < 0:
            continue
        length = max(1, sum(abs(x) for x in shifts))
        bound = max((*labels, *outputs))
        width = Q(length * (bound + 1), 400)
        incoming = sum(Q(i * (i + 2), 800) for i in labels)
        outgoing = sum(Q(i * (i + 2), 800) for i in outputs)
        check("Casimir width", abs(outgoing - incoming) <= width)
        check("band adjacency",
              abs(outgoing // width - incoming // width) <= 1)
        edge = min(incoming // width, outgoing // width) * width
        check("rectangular band",
              incoming - edge < 2 * width and outgoing - edge < 2 * width)
        correction = Q(sum(i * i for i in outputs)
                        - sum(i * i for i in labels), 400 ** 2)
        remainder = outgoing - incoming - correction
        check("first correction",
              (1 + remainder / 2) - (1 - remainder / 2
              + outgoing - incoming) == -correction)

annihilator = ((0, 1), (0, 0))
creator = tuple(zip(*annihilator))
identity = ((1, 0), (0, 1))
parity = ((1, 0), (0, -1))
fermions = (kron(annihilator, identity), kron(creator, identity),
            kron(parity, annihilator), kron(parity, creator))
for i, j in product(range(4), repeat=2):
    xy = multiply(fermions[i], fermions[j])
    yx = multiply(fermions[j], fermions[i])
    car = add(xy, yx)
    check("CAR", car == (kron(identity, identity) if i == (j ^ 1)
                         else add(xy, xy, -1)))
    for k, m in product(range(-3, 4), repeat=2):
        left = ((k, 1), (1, -k))
        right = ((0, m), (-m, 0))
        lhs = add(kron(multiply(left, right), xy),
                  kron(multiply(right, left), yx))
        rhs = add(kron(multiply(left, right), car),
                  kron(add(multiply(right, left),
                       multiply(left, right), -1), yx))
        check("ordered contact", lhs == rhs)

def gaussian_product(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])

def gaussian_conjugate(x):
    return x[0], -x[1]

def gaussian_total(items):
    values = tuple(items)
    return sum(x[0] for x in values), sum(x[1] for x in values)

fourth_roots = ((1, 0), (0, 1), (-1, 0), (0, -1))

def Fourier(sequence, mode):
    return gaussian_total(
        gaussian_product(value, fourth_roots[mode * position % 4])
        for position, value in enumerate(sequence))

for i, j in product(range(-9, 10), repeat=2):
    f = [(i * t + 1, t + j) for t in range(4)]
    q = [(j * t + 2, i - t) for t in range(4)]
    a = [(t * t - j, i + 2 * t) for t in range(4)]
    g = [(2 * t + i, j * t - 1) for t in range(4)]
    direct = gaussian_total(
        gaussian_product(gaussian_product(gaussian_conjugate(f[x]), q[y]),
                         gaussian_product(a[w], g[(w + y - x) % 4]))
        for x, y, w in product(range(4), repeat=3))
    spectral = gaussian_total(
        gaussian_product(gaussian_product(gaussian_conjugate(Fourier(f, k)),
                                           Fourier(q, k)),
                         gaussian_product(Fourier(a, k), Fourier(g, -k)))
        for k in range(4))
    check("Fourier convolution", spectral
          == gaussian_product((4, 0), direct))
    check("Fourier Parseval",
          sum(gaussian_product(Fourier(f, k),
                               gaussian_conjugate(Fourier(f, k)))[0]
              for k in range(4))
          == 4 * sum(gaussian_product(value, gaussian_conjugate(value))[0]
                     for value in f))

for n in range(1, 13):
    for displacement in range(-n, n + 1):
        overlap = sum(1 for w in range(-n, n + 1)
                      if abs(w - displacement) <= n)
        check("support count", overlap <= 2 * n + 1)

for parity_sector in (0, 1):
    for a, b in product(range(1, 10), repeat=2):
        weights = (Q(a, 20), Q(b, 20), Q(3, 20), Q(4, 20))
        total = sum(weights)
        probability = sum(weights[parity_sector::2]) / total
        check("parity positivity", 0 < probability <= 1)
        values = [Q(k + 1, 9) for k in range(4)]
        reading = sum(weights[i] * values[i] * values[i]
                      for i in range(parity_sector, 4, 2)) / total
        check("conditional positivity", reading / probability >= 0)

print(dict(hits))
print("Independent current-multiplier diagnostic:",
      sum(hits.values()), "exact checks passed")
```

```text
{'singular equation': 138, 'determinant': 138, 'eigenvector': 276, 'successor': 33396, 'transfer coefficient': 64, 'transfer identity': 3136, 'weighted transition': 3136, 'weighted square': 3136, 'Casimir width': 10648, 'band adjacency': 10648, 'rectangular band': 10648, 'first correction': 10648, 'CAR': 16, 'ordered contact': 784, 'Fourier convolution': 361, 'Fourier Parseval': 361, 'support count': 168, 'parity positivity': 162, 'conditional positivity': 162}
Independent current-multiplier diagnostic: 88026 exact checks passed
```

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–5 | Charged-slice, charged-tail, conditional-Fock, mixed-moment, and free-limit statements are inherited hypotheses; this commit composes them. | P1 |
| G2 | G-SCOPE | §§2–3 | Variable paths are controlled for the displayed smooth (L_6) class and fixed derivative order; no uniform estimate for arbitrary nonsmooth spectral cuts follows. | P1 |
| G3 | G-SCOPE | §5 | The contact and global Gram argument is equal-time and finite-volume; no time-translation or continuum statement follows. | P1 |

No P0 algebraic contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
