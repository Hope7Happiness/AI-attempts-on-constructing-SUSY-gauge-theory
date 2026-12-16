# Technical review: growing-cell Wilson residual estimate

Issue #270, november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08, D01, E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 /root/scope, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

The committed checker passes 39,204 exact assertions. The tree/curl incidence, projected Gaussian algebra, uniform spectral contraction, scale bookkeeping, conditioning arithmetic, and edge-loss exponents are consistent with the pinned conditional-cell, residual-symbol, residual-box, and covariant-edge references. No P0 algebraic contradiction was found.

The result is conditional on the auxiliary positive weight and its log-variation hypothesis, the conditional cell/Laplace comparison, and the inherited residual-symbol and rough-face estimates. It does not by itself remove the auxiliary weight or establish the full signed Majorana probability estimate.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | n1/research/november_majorana_transfer_20261201/wilson_moving_cell_dec15.md |
| Reviewed commit | 9c1beb0ca6f1ac5efa9a6c6f2750909f62d5baa6 |
| Reviewed tree | c8ec0e0686f2f1b1ee9382f355bb978e4279c8ba |
| Parent | 922fc36c9d7f77184b94d47245dd294c1da19fea |
| Parent tree | 8463657098795ead4213eabf9216e3eb9de07b05 |
| Input main | 922fc36c9d7f77184b94d47245dd294c1da19fea |
| Input-main tree | 8463657098795ead4213eabf9216e3eb9de07b05 |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_moving_cell_dec15.md | 3a58b80703adf9c674d98fb9234ec21567b33d32 | cf67c63fc2abe311e9978907e23986812df31dea3a1956f18b2c97889fea0c8a |
| check_wilson_moving_cell_dec15.py | dc2965453c49365f36d7e62c420ed540fd2d23aa | 25e9590889de4be019f58e8290d9fbb0406467fcdb3e724ccff7b610dc3c0c4d |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_conditional_cell_dec13.md | ae12745cb80c2d26aa15180f94f03dff62f90fa7 | a7d23bd98338cdd951dc413b7ded9755c1451a53dc1f3f42b05388e19d5de7ec |
| wilson_residual_symbol_dec13.md | 9651b85ba674f31e42fba0a50e92872f6205a1c5 | d16fce9bafb398747face7a4626ba98892ff3876daafc8ef90a7528436f3ed06 |
| wilson_residual_boxes_dec13.md | ad298f044deb59396fd87f373906ca20657f378a | ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723 |
| wilson_covariant_edge_dec13.md | be16e92015dd5c80f91023adca936f9ce0fb6647 | e81690ef8fe6b0fd93e7b66ab1ae705aecbc222d7bca6cf3822325ef9277471b |
| wilson_angular_moment_dec13.md | 8c61d191f92e930d7d02bc487107a062a5aeb294 | 9989d2ce27f9c59b70c4396c0b602ff57c795c379645175c38b60fa627801995 |

## Technical recheck

### 1. Gauge normalization and scales

The proof uses the original positive Wilson gauge density \(W e^{-S_W/g^2}\) only as an auxiliary conditional law, with the fundamental face action \(2|1-U_f|^2\). The tested residual is the original massless Wilson operator with internal edge terms and interior Dirac rows; no source operator or physical stencil is deleted from the law.

With
$$
\epsilon=g^{1/100},\qquad L=\lceil\epsilon^{-2}\rceil,\qquad
\rho=\epsilon^{-2},\qquad R=\lfloor\epsilon/g\rfloor,
$$
the rounding gives \(\epsilon^{-2}\le L\le2\epsilon^{-2}\) and \(\tfrac12\epsilon/g\le R\le\epsilon/g\) eventually, hence \(L/R\le4g\epsilon^{-3}=4\epsilon^{97}\). The checker verifies the exponent identities used in stationarity, Taylor error, auxiliary-weight drift, rough-face cost, projection loss, and the final threshold.

### 2. Projected Gaussian and operator restriction

At flat links the finite-\(\rho\) output map has the residual-symbol multiplier
$$
\frac{\rho F(q)}{W(q)+\rho F(q)},\qquad
0\le1-\frac{\rho F(q)}{W(q)+\rho F(q)}\le\frac1{2\rho},
$$
using \(F(q)\ge2W(q)\). The \(\rho\)-uniform high-frequency bound follows from the input face norm and the bounded hopping derivative. The low/high split at \(r=L^{-1/4}\) gives loss \(C(d^2+1/(Ld^2))=O(L^{-1/2})\) per site. The real-Gaussian variance estimate and finite polarization net yield the stated \(O(\epsilon^2)\) failure probability.

The input restriction \(Q\) and output projection \(P'\) are fixed before the Gaussian draw and lose \(O(L^3)\) dimensions. The construction retains the range of the residual output, discarded coordinate rows, constant-input images, and constant output arrays; it kills gradients by gauge covariance and constant-link derivatives by translation invariance. This is the correct operator-restriction structure, subject to the inherited residual-symbol lemma.

### 3. Conditional Laplace comparison

Tree rotation makes every smooth completion \(O(L\epsilon^{44})\) from identity. The free Hessian is \((\mathrm dJ)^T\mathrm dJ\), with lower bound \(cL^{-6}\) from the extension-by-zero Poincare estimate. The stationary point displacement is \(O(L^9\epsilon^{44})\), and for \(\|\xi\|\le L^6\) the Taylor error is
$$
C(L^9\epsilon^{44}+gL^6)L^{12}=O(\epsilon^2).
$$
The auxiliary weight and Haar-Jacobian logarithm have the bound \(Cg\epsilon^{-4}L^2\|\xi\|\). The strong-convexity tail at radius \(L^6\) beats the \(O(L^4\log L)\) normalization loss.

The “smaller \(\xi\) ball” is the explicitly defined region \(\|\xi\|\le L^6\), nested in the larger free ball. The numerator tail is extracted beyond this same \(L^6\) boundary and the denominator is restricted to it; there is no separate unspecified radius. On this region the displayed weight term is \(O(g\epsilon^{-4}L^8)=O(\epsilon^{80})\), up to harmless rounding constants.

### 4. Drift and projection

For a cell-sized trial field, path Cauchy–Schwarz gives \(v=w+g\phi\), \(\|\phi\|\le CL^5\). The output divided by \(g\) is compared with
$$
g^{-1}B_*w+R_0B\phi+R_0\dot B(J\xi)w,
$$
with error \(O(\epsilon^{13})\). The deterministic drift \(g^{-1}B_*w\) is retained and projected out; it is not incorrectly expanded in \(g\). Extension by zero preserves the periodic face norm because no wrap face contains a free edge. The number of free real coordinates and the \(O(L^3)\) projection loss agree with the conditional-cell geometry.

### 5. Physical-box conditioning and edge losses

For \(M=n_B/L^4\), \(k=\lceil\epsilon M/3\rceil\), successive conditioning gives a smooth-cell failure cost \((C\epsilon^2)^k\). The subset union bound is bounded by
$$
\exp(-c\epsilon^9 n_B).
$$
Rough cells require distinct faces with chord \(>\epsilon^{44}\). The rough-face comparison contributes
$$
-c\epsilon^9\epsilon^{88}/g^2+C(1+|\log g|+1/(Rg^2)+\epsilon^{-4})
\le-c_{\rm rough}\epsilon^{-103},
$$
because \(1/(Rg^2)\le2\epsilon^{-101}\). The omitted boundary fraction is at most \(4g\epsilon^{-3}n_B=4\epsilon^{97}n_B\), hence below \(\epsilon n_B/3\). The final missing-norm estimate and \(C_*>C_2+1+2\alpha_*\) yield the deterministic projected inequality. The conclusion remains an auxiliary conditional statement; applying it to the signed vacuum still needs the weight-removal argument explicitly acknowledged at the end of the manuscript.

## Submitted checker replay

```sh
git show 9c1beb0ca6f1ac5efa9a6c6f2750909f62d5baa6:n1/research/november_majorana_transfer_20261201/check_wilson_moving_cell_dec15.py | python3 -I -B -
```

```text
{'tree': 4, 'dimension': 4, 'wrap': 4668, 'incidence': 4, 'stokes': 7304, 'length': 7304, 'free pivot': 6, 'free derivative': 6, 'recenter': 729, 'injective': 729, 'limit': 624, 'uniform contraction': 3120, 'coefficient loss': 3120, 'exact remainder': 3120, 'four-dimensional shells': 64, 'orthogonal loss': 2028, 'variance': 2028, 'stationarity': 1, 'Taylor': 1, 'weight': 1, 'drift': 1, 'rough action': 1, 'projection loss': 1, 'union cost': 3995, 'missing norm': 31, 'threshold': 310}
39204 exact checks passed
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

def shift(x, axis, delta=1):
    return tuple(t + (delta if j == axis else 0)
                 for j, t in enumerate(x))

def tree(x, axis):
    return not any(x[axis+1:])

def curl(x, i, j):
    return {(x, i): 1, (shift(x, i), j): 1,
            (shift(x, j), i): -1, (x, j): -1}

def boundary(L, x, i):
    return any(t in (0, L-1) for j, t in enumerate(x) if i != j)

for L in (2, 3, 7):
    X = list(product(range(L), repeat=4))
    edges = [(x, i) for x in X for i in range(4) if x[i] < L-1]
    free = {e for e in edges if not tree(*e) and not boundary(L, *e)}
    check("tree count", sum(tree(*e) for e in edges) == L**4-1)
    for x in X:
        for i, j in product(range(4), repeat=2):
            if i >= j:
                continue
            if max(x[i], x[j]) == L-1:
                wrapped = {(tuple(t % L for t in y), k)
                           for y, k in curl(x, i, j)}
                check("wrap disjoint", free.isdisjoint(wrapped))
    for x, i in edges:
        target = Counter({(x, i): 1})
        y = x
        swaps = 0
        for j in range(3, i, -1):
            for _ in range(x[j]):
                y = shift(y, j, -1)
                target.subtract(curl(y, j, i))
                swaps += 1
        check("tree stokes",
              all(tree(*e) for e, value in target.items() if value))
        check("path length", swaps == sum(x[i+1:]) <= 4*L)

def product_matrix(a, b):
    return [[sum(u*v for u, v in zip(row, col))
             for col in zip(*b)] for row in a]

def complement(v):
    s = sum(t*t for t in v)
    return [[(i == j)-Q(x*y, s) for j, y in enumerate(v)]
            for i, x in enumerate(v)]

def square(a):
    return sum(t*t for row in a for t in row)

for L in (2, 5, 19):
    H = [[L, 0, 0], [0, 1, 0], [0, 0, -2]]
    for u, v in product(product((1, -2, 0), repeat=3),
                        repeat=2):
        if not any(u) or not any(v):
            continue
        Qp, Pp = complement(u), complement(v)
        hq = product_matrix(H, Qp)
        a = product_matrix(Pp, hq)
        check("projection loss", square(H)-square(a)
              == sum((x-y)**2 for m, n in [(H, hq), (hq, a)]
                     for row, other in zip(m, n)
                     for x, y in zip(row, other)))
        gram = product_matrix(list(zip(*a)), a)
        check("variance bound", square(gram) <= L*L*square(a)
              <= L*L*square(H))

for numerator, denominator in product(range(1, 20), repeat=2):
    r = Q(numerator, denominator)
    for k in range(1, 16):
        check("sinh lower", k*abs(r-r**(-1))
              <= abs(r**k-r**(-k)))
        check("sinh upper", abs(r**k-r**(-k))
              <= r**k+r**(-k))
        check("mixture clock", abs(r-r**(-1))/2
              <= (r**k+r**(-k))/(2*k))

for e in range(1, 20):
    check("scale epsilon", (100-4-12)*e == 84*e)
    check("boundary exponent", (100-3)*e == 97*e)
    check("rough exponent", (9+88-200)*e == -103*e)
    check("projection exponent", -(-2*e)//2 == e)
    check("union exponent", 9*e == 8*e+e)

print(dict(hits))
print("Independent moving-cell diagnostic:",
      sum(hits.values()), "exact checks passed")
```

```text
{'tree count': 3, 'wrap disjoint': 4164, 'tree stokes': 8480, 'path length': 8480, 'projection loss': 2028, 'variance bound': 2028, 'sinh lower': 5415, 'sinh upper': 5415, 'mixture clock': 5415, 'scale epsilon': 19, 'boundary exponent': 19, 'rough exponent': 19, 'projection exponent': 19, 'union exponent': 19}
Independent moving-cell diagnostic: 41523 exact checks passed
```

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–5 | The conditional estimate uses an auxiliary positive weight; its removal and application to the full signed Majorana law remain open here. | P1 |
| G2 | G-SCOPE | §5 | The deterministic projected inequality is conditional on the rough-face and cell estimates and is not itself a full spectral-gap theorem for the original signed operator. | P1 |

No P0 algebraic contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
