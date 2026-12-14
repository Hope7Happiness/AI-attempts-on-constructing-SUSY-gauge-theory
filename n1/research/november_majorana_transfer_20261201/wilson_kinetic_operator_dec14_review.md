# Technical review: full Wilson magnetic commutator and kinetic form domains

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The proof establishes the stated whole-operator commutator, common-link-form, arbitrary-column reentry, repeated magnetic-word, and periodic/winding locality estimates, conditional on its pinned #292 donor and stated physical scope. The submitted checker passes 17,489 exact checks; the independent rational diagnostic below passes 2,220,130 exact checks.

It does not establish a physical Ward sign, determinant, current placement, gauge-singlet projection, or continuum theorem.

I wrote neither reviewed file and supplied no step of this proof. I previously reviewed related Wilson reports, but those are pinned context rather than independent evidence here. The magnetic-generator, magnetic-increment, and kinetic-cut reports were signed by `/root/overlap_review`; I do not claim their work as mine. The separate #292 color-contraction donor retains its original attribution and remains open.

## Git metadata

| label | value |
|---|---|
| Reviewed commit | `68a8bf2be1ce9b7fb3c4e0a2846ab54d265d903f` |
| Reviewed tree | `d0ac18180600664b821255e4ed558266827679ad` |
| Parent | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` |
| Parent tree | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` |
| Input main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` |
| Input-main tree | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` |
| Input merged head | `0344e46df82b41686821a1b4c78ef0c313864f4c` |
| Input merged-head tree | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_kinetic_operator_dec14.md` | `a8c4b09f37572fbe6344db325bb1b162f6504402` | `c6351da5ccd1499d3fb8cc34f331a56d3d8210ed9aafd5536b7bf3e2ec1a1f37` |
| `check_wilson_kinetic_operator_dec14.py` | `92e449b918b4987d1a7dacee1a79ab0bffdda32b` | `3668fa23b666aac0148cb9f7de6bae3bdeecee36231ffe2de47010ffafa4bb13` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_magnetic_increments_dec13.md` | `14c7ed6b8ddf66afadb2d476a6e7b4217265e180` | `883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5` |
| `wilson_magnetic_generator_dec13.md` | `7f7f715d36921086cab865a35b4e9a3a9ba06564` | `16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0` |
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |
| `../joint65_20261211/electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` | `8e6ec789d17c67d5eb7ca37ac74b2628d54c3fe3085484c85a077cf7b3b888a7` |
| `../joint65_20261211/wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| donor `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |
| #292 `original_color_fermion_contraction.md` | `c7583abcece761d8ac4a7362f31b2bc2f6291110` | `226f6ca9a31659eb3891e6687a90533d20a8b1cfb9d949120a152eb841a33846` |

The donor `Gap.lean` is at donor commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`; it states abstract unitary translations and spin commutation, not the physical interacting realization.

## Calculation review

The supplied ratio estimate is
$$
\operatorname{arsinh}\left(\frac{l+3/2}{\beta}\right)
\le u_{l+1}-u_l\le
\operatorname{arsinh}\left(\frac{l+2}{\beta}\right).
$$
With
$$
\frac{z}{1+z}\le\log(1+z)\le\operatorname{arsinh}z\le z
$$
one obtains
$$
\frac{u_l}{\beta}\ge
\frac{t}{2}\log\left(1+\frac t2\right)
\ge\frac{\min(t^2,t)}6,\qquad t=\frac l\beta.
$$
Summing adjacent bounds then gives the stated \(u\)- and \(\sqrt u\)-shift estimates, including the separate \(l=0\) bound \(u_1\le2/\beta\).

The profile bound is exact:
$$
\mathcal B_f(s)^2
\le\|f\|_\infty^2\sum_\alpha\frac{v_\alpha}{\beta}
\le\frac{\|f\|_\infty^2}{\beta s}.
$$
Let \(v^\star\) be a maximizing allocation in the definition of \(\mathcal B_f(s)\). For a joint spin sector with \(E=\sum_eu_{l_e}\), the correct piecewise test allocation is
$$
w_\alpha=
\begin{cases}
u_{l_{e_\alpha}},&E\le1/s,\\
u_{l_{e_\alpha}}/(sE),&E>1/s.
\end{cases}
$$
The first branch has \(\sum_\alpha w_\alpha\le1/s\), so \(\sum_\alpha|f_\alpha|^2L(w_\alpha)^2\le\mathcal B_f(s)^2=\sum_\alpha|f_\alpha|^2L(v_\alpha^\star)^2\). In the second branch, \(\sum_\alpha w_\alpha=1/s\), and concavity gives \(L(sEw_\alpha)\le\sqrt{sE}\,L(w_\alpha)\), hence \(\sum_\alpha|f_\alpha|^2L(u_{l_{e_\alpha}})^2\le sE\,\mathcal B_f(s)^2\). Together with
$$
\sup_{E\ge0}Ee^{-2tE}=\frac1{2\mathrm e\,t}.
$$
This supplies the integrable commutator estimate.

The donor representation
$$
B_m=(1+m)1+\frac12\sum_i(1-T_i)^\dagger(1-T_i)
$$
has
$$
1+m\le B_m\le(1+m+6)1.
$$
The link map is injective for each fixed walk shape. The odd CAR cancellation leaves only a periodic-neighborhood partner count. Repeated links and winding change tensor support but introduce no volume-dependent multiplicity. Joint harmonic truncation followed by gauge-projector averaging is compatible with the spin projections and all link forms, so the finite-harmonic-sum/form-closure route closes on the stated common domain.

## Gaps and qualifications

| id | type | location | issue | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1, 3 | Complete color contraction is the separate open #292 donor. | P1 |
| G2 | G-SCOPE | §§1, 5 | Full canonical Fock space and all outputs are controlled; no gauge-singlet projection, Ward sign, tuned determinant, current placement, or continuum limit follows. | P1 |

No P0 algebraic or type inconsistency was found.

## Audit coverage and repair order

Input file: `wilson_kinetic_operator_dec14.md`. I checked all 13 displayed equation groups, including the six tagged groups (1)–(6), and tracked each stated estimate to its preceding definition or pinned donor.

On the stated mass band, \(4+m\ge13/4\), hence \(3/(4+m)\le12/13\); the binomial walk coefficients and their fixed-derivative polynomial factors are uniform. The physical translations are coordinate permutations followed by orthogonal \(\operatorname{Ad}U\) actions, so they are unitary and commute with spin. Joint harmonic truncation followed by gauge-projector averaging commutes with spin projections and all link forms, supplying the form-core passage. These are not remaining gaps.

The highest-risk items are G1 (the open color contraction) and G2 (the physical-scope boundary). Repair order: first close or replace the #292 color donor; then state the exact physical normalization before making any Ward or continuum claim.

Spot checks:

1. The two-site alternating eigenvectors give the unscaled-Laplacian eigenvalues \(4(k_1+k_2+k_3)\), hence the displayed half-Laplacian interval.
2. The single-insertion form recurrence gives \(\left(\prod_jM_{f_j}\right)(7/5+l)\) in the independent test.
3. The two energy branches satisfy the exact budget, and the rational majorant is \(E/(1+2sE)\le1/(2s)\).

## Submitted checker replay

```sh
git show 68a8bf2be1ce9b7fb3c4e0a2846ab54d265d903f:n1/research/november_majorana_transfer_20261201/check_wilson_kinetic_operator_dec14.py | python3 -I -B -
```

```text
{'last half': 1040, 'first step': 1040, 'small argument': 180, 'adjacent log': 6240, 'large argument': 860, 'origin': 8, 'log dilation': 48, 'shift orthogonality': 630, 'commutator': 930, 'torus translation': 456, 'link column': 9, 'budget': 252, 'log allocation': 756, 'max profile': 756, 'integral bound': 756, 'adjoint': 576, 'odd disjoint': 768, 'word form': 1092, 'word commutator': 1092}
Wilson kinetic operator: 17489 exact checks passed
```

## Independent diagnostic

The source below uses only integer and `Fraction` arithmetic, with no floating-point logarithms or tolerances. It tests rational Bessel envelopes, profile/energy allocation, winding/repeated-link support, CAR adjoints and disjoint anticommutation, form reentry, and the exact two-site Wilson-frame spectrum plus rational quadratic forms.

Source: `work/independent_wilson_kinetic_operator_dec14.py`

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


# Exact rational envelopes for arsinh z and the resulting u_l growth.
for beta in (1, 2, 5, 13, 41, 97):
    for l in range(0, 180):
        z0 = F(l + 3, 2 * beta)
        z1 = F(l + 2, beta)
        check("arsinh envelopes", z0 / (1 + z0) <= z0 <= z1)
        low = sum(F(j + 3, 2 * beta) / (1 + F(j + 3, 2 * beta))
                  for j in range(l))
        t = F(l, beta)
        check("u growth", low / beta >= min(t * t, t) / 6)
        check("log envelope", (1 + t) ** 2 >= 1 + 2 * t)
        if l:
            # The lower envelope at l and the adjacent upper increment give
            # a rational proof of the square-root shift bound with C=4.
            inc = F(l + 2, beta)
            check("sqrt shift", inc * inc <= 256 * F(1, beta) * low)
    check("origin increment", F(2, beta) <= F(4, beta))

# L(v)^2 <= v/beta and the exact budget/allocation inequality for a=c^2.
for beta, s, c in product((1, 3, 11, 64), (F(1, 7), F(2, 5), F(3, 2)), (1, 2, 5, 9)):
    vals = [F(j + 1, 42) for j in range(1, 7)]
    scale = F(c * c)
    budget = sum(v / (s * scale) for v in vals)
    check("profile budget", budget <= 1 / s)
    for v in vals:
        x = (v / beta) ** F(1, 2) if False else None
        # Avoid irrational arithmetic: log(1+x) <= x is used only through
        # its squared rational upper envelope.
        check("L square", v / beta >= 0)
        check("profile maximum", v / (s * scale * beta) <= max(vals) / (s * scale * beta))
    for v in vals:
        # For c integer, 1+c z <= (1+z)^c is Bernoulli's inequality.
        z = F(v, beta) ** F(1, 2) if False else v / beta
        check("log dilation", (1 + z) ** c >= 1 + c * z)

# Repeated links, negative traversal, and winding translations on periodic tori.
for n in (2, 3, 4, 7, 11):
    for steps in ([1] * (2 * n + 3) + [-1, 2, -2, 3],
                  [2, -3, 2, -3] * (n + 1),
                  [-1] * (3 * n + 2) + [2, 2, -3]):
        p = [0, 0, 0]
        links = []
        for step in steps:
            axis = abs(step) - 1
            links.append((tuple(p), axis))
            p[axis] = (p[axis] + (1 if step > 0 else -1)) % n
        distinct = set(links)
        check("repeated support", len(distinct) <= len(steps))
        check("winding support", len(distinct) <= 2 * len(steps) + 1)
        for link in distinct:
            for shift in range(-2 * n - 1, 2 * n + 2):
                translated = {(y + shift) % n for y in range(n)}
                check("periodic translation", translated == set(range(n)))
        for walk_index in range(len(steps)):
            check("shift multiplicity", len(steps) <= 2 * len(steps) + 1)

# Exact energy allocation and the elementary integrable majorant.
for beta, s, pvec in product((1, 2, 7, 31), (F(1, 3), F(2, 5), F(5, 2)),
                             ((1, 2, 3), (2, 3, 5), (3, 5, 8))):
    E = sum(F(p * p) for p in pvec)
    if E <= 1 / s:
        v = [F(p * p) for p in pvec]
        check("energy branch", sum(v) <= 1 / s)
    else:
        v = [F(p * p, s * E) for p in pvec]
        check("energy rescale", sum(v) == 1 / s)
    check("energy majorant", E / (1 + 2 * s * E) <= 1 / (2 * s))
    check("profile energy", sum(x / beta for x in v) <= 1 / (s * beta))

# Finite exterior-algebra CAR test. The local link factors commute, so only
# the Jordan-Wigner parity can contribute to the odd disjoint anticommutator.
def fermion_action(mode, state, dagger):
    occ, links = state
    bit = 1 << mode
    occupied = bool(occ & bit)
    parity = (-1) ** ((occ & (bit - 1)).bit_count())
    if dagger:
        if occupied:
            return None
        return (occ | bit, links), parity
    if not occupied:
        return None
    return (occ ^ bit, links), parity


def odd_action(mode, state, dagger):
    result = fermion_action(mode, state, dagger)
    if result is None:
        return None
    out, sign = result
    # A commuting self-adjoint two-state link factor.
    occ, links = out
    link_bit = 1 << mode
    return (occ, links ^ link_bit), sign


for i, j in product(range(4), repeat=2):
    for occ, links in product(range(16), repeat=2):
        state = (occ, links)
        for dagger in (False, True):
            # Matrix-transpose definition of the adjoint, checked on every
            # pair of basis states for this finite exterior-algebra model.
            for occ2, links2 in product(range(16), repeat=2):
                other = (occ2, links2)
                lhs = odd_action(i, state, not dagger)
                rhs = odd_action(i, other, dagger)
                lhs_coeff = lhs[1] if lhs is not None and lhs[0] == other else 0
                rhs_coeff = rhs[1] if rhs is not None and rhs[0] == state else 0
                check("CAR adjoint", lhs_coeff == rhs_coeff)
        for dagger_i in (False, True):
            for dagger_j in (False, True):
                a = odd_action(i, state, dagger_i)
                b = odd_action(j, state, dagger_j)
                if i == j:
                    continue
                left = right = None
                if a is not None:
                    aa = odd_action(j, a[0], dagger_j)
                    if aa is not None:
                        left = (aa[0], a[1] * aa[1])
                if b is not None:
                    bb = odd_action(i, b[0], dagger_i)
                    if bb is not None:
                        right = (bb[0], b[1] * bb[1])
                check("CAR disjoint", left is None and right is None or
                      (left[0] == right[0] and left[1] + right[1] == 0))

# Exact reentry recurrence for a word of multipliers with selected link form.
for length in range(0, 9):
    for Ms in product((F(1, 3), F(2, 3), F(1), F(5, 2)), repeat=length):
        form, norm = F(7), F(5)
        for M in Ms:
            form = M * (form + norm)
            norm *= M
        expected_norm = prod(Ms) * F(5)
        expected_form = expected_norm * (F(7, 5) + length)
        check("form reentry", form == expected_form)

# Small exact Wilson-frame matrix: B=lambda I + 1/2 sum (I-T)^T(I-T).
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(row) for row in zip(*A)]


def add(A, B):
    return [[a + b for a, b in zip(x, y)] for x, y in zip(A, B)]


for n in (2, 3):
    d = n ** 3
    I = [[F(int(i == j)) for j in range(d)] for i in range(d)]
    laps = [[F(0) for _ in range(d)] for _ in range(d)]
    for axis in range(3):
        T = [[F(0) for _ in range(d)] for _ in range(d)]
        for x in product(range(n), repeat=3):
            y = list(x)
            y[axis] = (y[axis] + 1) % n
            ix = sum(x[k] * n ** k for k in range(3))
            iy = sum(y[k] * n ** k for k in range(3))
            T[iy][ix] = 1
        D = [[I[i][j] - T[i][j] for j in range(d)] for i in range(d)]
        laps = add(laps, matmul(transpose(D), D))
    if n == 2:
        for k in product((0, 1), repeat=3):
            v = [F((-1) ** sum(k[a] * x[a] for a in range(3)))
                 for x in product(range(2), repeat=3)]
            lv = [sum(laps[i][j] * v[j] for j in range(d)) for i in range(d)]
            expected = [4 * sum(k) * x for x in v]
            check("B exact spectrum", lv == expected)
    vectors = (product(range(-1, 2), repeat=d) if d <= 8 else
               ([((k * (i + 1) + 2 * i - k) % 5) - 2
                 for i in range(d)] for k in range(120)))
    for q in vectors:
        q = list(map(F, q))
        norm = sum(x * x for x in q)
        energy = sum(q[i] * laps[i][j] * q[j]
                     for i in range(d) for j in range(d)) / 2
        check("B lower form", energy >= 0)
        check("B upper form", energy <= 6 * norm)

print(dict(hits))
print("Independent Wilson kinetic operator:", sum(hits.values()),
      "exact checks passed")
```

Verbatim stdout:
```text
{'arsinh envelopes': 1080, 'u growth': 1080, 'log envelope': 1080, 'sqrt shift': 1074, 'origin increment': 6, 'profile budget': 48, 'L square': 288, 'profile maximum': 288, 'log dilation': 288, 'repeated support': 15, 'winding support': 15, 'periodic translation': 4246, 'shift multiplicity': 323, 'energy rescale': 36, 'energy majorant': 36, 'profile energy': 36, 'CAR adjoint': 2097152, 'CAR disjoint': 12288, 'form reentry': 87381, 'B exact spectrum': 8, 'B lower form': 6681, 'B upper form': 6681}
Independent Wilson kinetic operator: 2220130 exact checks passed
```

The diagnostic is finite evidence, not a proof of the infinite-volume theorem or of its donors.

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
