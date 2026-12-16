# Technical review: physical Wilson thermal-energy window

Issue #270, november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08, D01, E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 /root/scope, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The signed thermal orientations, \(H\)-window bounds, two-floor mass extraction, median separation, Wronskian bounds, and integer-clock derivative estimate are consistent with the pinned references. The committed checker passes 64,351 exact assertions; the independent diagnostic passes its stated exact checks.

The result is conditional on the physical determinant/numerator floor, inherited spectral-rate and free-edge comparison, one-loop exclusion, and stated Ward measures. It does not prove a floor, a common interacting trajectory, fixed separated physical-energy bands without the additional diagonal hypotheses, or a continuum theorem. No P0 contradiction was found. The supplied issue texts were read only as context; no code from them was executed.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | n1/research/november_majorana_transfer_20261201/wilson_physical_window_dec15.md |
| Reviewed commit | 22aa3d1a2f713d8f7ccb1ef9200279235a9b6914 |
| Reviewed tree | 1b3e8caeaee56c31148b7491a1b56b6202376876 |
| Parent | 9e352ffb3a1acfe85bca2a97e8d50a960187408f |
| Parent tree | 9af1c2f9065ab79a3d9c1e710b2243849ced9cc6 |
| Input main | 587d1052ba508fb9ea28f99c89eb09eb8854f7e2 |
| Input-main tree | a91619be1c7504b5a6ae71a4513bc0ad6cc3614a |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_physical_window_dec15.md | 6b5cc378d403a549c65a77bbd6b0357d3141b687 | a9dfd9abc7284bf931ee88985d3c00b8366baa2868fb1e204184297446e06d01 |
| check_wilson_physical_window_dec15.py | 9d31b46907142f8d3ef08a0dd7053aa07584403c | e7a30157bd8adbb21c9734afd2704c727f50493455d8790ae3bbfc835c8cb35e |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_ward_gram_dec14.md | 1075468f60b03889e0ea8332514c6aca279911af | affdf56e248f266da4a73a0a8eb51beae6cb5ee26f0667f66d027753e9986275 |
| wilson_spectral_rate_dec15.md | c5f9acd7ae0dde98a537873ceb39a8d85fe0964b | 38c9c3ab880c9a15f19375d881f70a8c999514af6ebefc0d27a5e38113cf84ee |
| wilson_balanced_derivatives_dec14.md | f41a57a5a74ffc8eea959369157cdefe5a646198 | dde34995c73409ff338bb1a5e97ac5165a513478bd9ab2f1a696fd76c4ac4f2f |
| wilson_one_loop_exclusion_dec13.md | 8356333b95a52ba2c8135ff5ea0c855ca514ebca | c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340 |
| wilson_signed_clock_window_dec13.md | 9030e5641ac07037b2de7a89f35966ad3793747a | 2fd47ffccad9c452625821b54b6bf8634960b7df6abdad5cbadb6895b429167f |
| wilson_current_multiplier_dec14.md | 3eff0b72bae4ec24e3242326304589734913f632 | bcd9cc69bec6f0149876cbd231a6b22110f539807d54525d0f4498283b2b2381 |
| wilson_slice_covariance_dec14.md | 25d5dcbd3ef3dcc45028428460e7c6e2d30a2498 | f190702fbcd394d7401a6fa7496bca986448a2ab425ec230b61492eb39098b7d |

## Technical recheck

### 1. Orientations and \(H\)

With \(v=NE\), \(v'=NE'\), \(h(v)=(X-|v|)_+\), and \(K=f_t(E)f_t(-E')-f_t(-E)f_t(E')\), the larger product is
$$
e^{-(H-3h(v)-3h(v'))/3}
\big[(1+e^{-|v|})(1+e^{-|v'|})\big]^{-1},
$$
where
$$
H=|v|+|v'|+\mathbf1_{\{vv'>0\}}\min(|v|,|v'|)
+3h(v)+3h(v').
$$
The product ratio is \(e^{|v-v'|/3}\), hence
$$
|K|e^{-h(v)-h(v')}\le e^{-H/3}\min(1,|v-v'|/3).
$$
The checker verifies the \(H\) deviations, same-sign bound, and the three geometric bounds in (4). The estimate \(\int_Be^{h(v)}d\lambda\le Cu\) is conditional on the inherited spectral-rate/free-edge comparison and the one-loop gap; complementary \(B^c\) integrals remain included.

### 2. Floors and window mass

For \(j=1\), \(N|\widehat\delta|/(Z_N^2g^4)\ge\kappa N^{-8}\); for \(j=2\), \(N^2|P|/(Z_N^2g^4)\ge\kappa N^{-8}\). On \(H\le L\), \((1+N|\sinh E|)f_t(\pm E)\le C\) absorbs \(Nx,Ny\). Cauchy–Schwarz with \(|d\omega/d\mu|^2d\mu\le d\mu_{\rm E}\) gives
$$
c_\kappa N^{-8}\le M_F\sqrt{M_FM_E},\qquad M_F+M_E\le Cu.
$$
Therefore
$$
M_F^3M_E\ge c_\kappa N^{-16},\quad
\max(M_F,M_E)\ge c_\kappa N^{-4},\quad
M_F\ge c_\kappa N^{-16/3}u^{-1/3},\quad
M_E\ge c_\kappa N^{-16}u^{-3}.
$$
The median argument allows atoms, removes \(|v-v'|\le d\) with \(d=c_\kappa N^{-8}u^{-2}\), and yields \(N\)-dependent separated intervals. It does not yield fixed physical-energy bands.

### 3. Free comparison

At floor points one-loop exclusion puts \(m/g^2\) below every fixed \(-c\), \(0<c<\alpha_*\). The free rest gap then exceeds \(L/N\); the free measure has zero window mass. The actual mass in one of finitely many full/electric rows yields the unpadded \(c_\kappa N^{-4}\) cumulative discrepancy. This is a shrinking-window statement; fixed separated bands still require Ward Gram’s diagonal upper hypotheses.

### 4. Wronskian and near saturation

The selected component gives
$$
c_\kappa\frac{N^{-16}e^{2X/3}}{u^2(1+X)^{2j-1}}
\le\frac{NW}{g^4}\le Cu^2(1+X)e^{-2X/3}.
$$
The \((1+X)^{2j-1}\) factor correctly records \(Ny^{j-1}\). If \(L-2X\) is bounded above, \(2X=L+O(1)\) because \(2X\le L\); inserting \(L=24\log N+3j\log\log N+6\log u+C_\kappa\) cancels the \(u\) and logarithmic factors against \(u^2(1+X)^j\), leaving the stated \(N^{-8}\) scale. The \(2-A\) and \(N|\mathfrak m|\) conclusions require this extra bounded-difference assumption.

### 5. Integer-clock exclusion

Each original unit-row quadratic form is a positive mixture of \(e^{-sE}\). For \(k\ge1\),
$$
k|\sinh E|\le|\sinh(kE)|\le\cosh(kE).
$$
Thus the centered unit difference at \(t=N/3\) is bounded by positive forms at \(t-k,t+k\), divided by \(2k\). For \(k=\lfloor\min(N/12,1/a)\rfloor\), \(ak\le1\), \(1/k\le2(a+12/N)\), and \(4\le t-k<t+k\le N/2\). The Ward expansion gives coefficients \(15/2\) for the determinant and \(9\) for the numerator. The result is finite-cutoff and conditional on fixed \(c,c'<\alpha_*\).

## Submitted checker replay

```sh
git show 22aa3d1a2f713d8f7ccb1ef9200279235a9b6914:n1/research/november_majorana_transfer_20261201/check_wilson_physical_window_dec15.py | python3 -I -B -
```

```text
{'ratio': 441, 'diagonal': 441, 'sign': 441, 'joint exponent': 4851, 'absolute kernel': 4851, 'parity': 4851, 'deviations': 4851, 'same sign': 4851, 'lower radius': 4851, 'upper radius': 4851, 'inner leg': 4851, 'Gram gain': 4851, 'tail': 1053, 'median': 1053, 'interval product': 1053, 'polarization': 192, 'support': 5888, 'restricted Gram': 256, 'restricted product': 256, 'sinh': 2197, 'cosh': 2197, 'clocks': 2610, 'derivative factor': 2610, 'loglog': 2, 'Wronskian': 2}
Wilson physical window: 64351 exact checks passed
```

## Independent diagnostic

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import product

hits = Counter()

def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1

def f(v):
    return Q(2) ** (-v) / (1 + Q(2) ** (-3 * v))

for v, w in product(range(-18, 19), repeat=2):
    a, b = f(v) * f(-w), f(-v) * f(w)
    check("ratio", a == b * Q(2) ** (v - w))
    check("sign", (v-w) * (a-b) >= 0)
    for X in range(19):
        r, s = abs(v), abs(w)
        h, k = max(0, X-r), max(0, X-s)
        H = r+s+(min(r,s) if v*w > 0 else 0)+3*(h+k)
        den = (1+Q(2)**(-3*r))*(1+Q(2)**(-3*s))
        check("joint", max(a,b)*den*2**(H-3*h-3*k) == 1)
        check("kernel", abs(a-b)*2**(H-3*h-3*k) <= 1)
        check("deviation", H >= 2*X+abs(r-X)+abs(s-X))
        check("same sign", v*w < 0 or H >= 3*X)
        check("lower", 2*min(r,s) >= max(0, 4*X-H))
        check("upper", max(r,s) <= H-X)
        check("inner", 2*min(r,s) <= H)
        check("gain", 2*H >= 5*X or 2*abs(v-w) >= 3*X)

for k in range(1, 15):
    for numerator, denominator in product(range(1, 18), repeat=2):
        r = Q(numerator, denominator)
        check("sinh lower", k*abs(r-r**(-1)) <= abs(r**k-r**(-k)))
        check("sinh upper", abs(r**k-r**(-k)) <= r**k+r**(-k))
        weights = [Q(1+i, 19) for i in range(3)]
        left = sum(wt*abs(r-r**(-1))/2 for wt in weights)
        right = sum(wt*(r**k+r**(-k))/(2*k) for wt in weights)
        check("positive mixture", left <= right)

for N, L in ((10,100), (12,144), (15,225)):
    epsilon = Q(1, N**4*L)
    signal = L**2*epsilon**2
    check("j2 mass scaling", signal == Q(1, N**8))
    check("mass extraction", epsilon**2 <= Q(1, N**8))

points = (-9, -4, -1, 0, 3, 8, 12)
for seed in range(100):
    masses = {x: (seed*(i+3)+5*i*i+11) % 13
              for i, x in enumerate(points)}
    total = sum(masses.values())
    median = next(x for x in points
                  if 2*sum(masses[y] for y in points if y <= x) >= total)
    for d in range(1, 18):
        separated = sum(masses[x]*masses[y]
                        for x, y in product(points, repeat=2)
                        if abs(x-y) > d)
        tails = [sum(masses[x] for x in points
                     if 2*sgn*(x-median) > d) for sgn in (-1, 1)]
        check("median tail", 4*max(tails)*total >= separated)
        chosen = 1 if tails[1] >= tails[0] else -1
        opposite = sum(masses[x] for x in points
                       if chosen*(x-median) <= 0)
        check("median half", 2*opposite >= total)
        check("median product", 8*max(tails)*opposite >= separated)

for j in (1, 2):
    check("floor exponent", 2*j-(2*j-1) == 1)
    check("log coefficient", 6+Q(3,2)*j == Q(12+3*j,2))

print(dict(hits))
print("Independent physical-window diagnostic:",
      sum(hits.values()), "exact checks passed")
```

```text
{'ratio': 1369, 'sign': 1369, 'joint': 26011, 'kernel': 26011, 'deviation': 26011, 'same sign': 26011, 'lower': 26011, 'upper': 26011, 'inner': 26011, 'gain': 26011, 'sinh lower': 4046, 'sinh upper': 4046, 'positive mixture': 4046, 'j2 mass scaling': 3, 'mass extraction': 3, 'median tail': 1700, 'median half': 1700, 'median product': 1700, 'floor exponent': 2, 'log coefficient': 2}
Independent physical-window diagnostic: 228074 exact checks passed
```

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–5 | The determinant/numerator floor and spectral-rate/free-edge comparison are inherited assumptions; this work does not prove them. | P1 |
| G2 | G-SCOPE | §§3–4 | The unpadded discrepancy is a shrinking-window statement. Two separated fixed physical-energy bands still require additional diagonal upper hypotheses. | P1 |
| G3 | G-SCOPE | §5 | The integer-clock exclusion is finite-cutoff and conditional on fixed \(c,c'<\alpha_*\); it supplies no common interacting trajectory or continuum limit. | P1 |

No P0 algebraic contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
