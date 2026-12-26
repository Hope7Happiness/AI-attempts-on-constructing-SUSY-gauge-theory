"""Exact algebra and integer fixtures only. No simulations of the gauge integral."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
import json

import numpy as np
import sympy as sp

AXES = range(4)
PAIRS = tuple(combinations(AXES, 2))
LABELS = tuple(product(range(2), repeat=6))
hits = Counter()


def require(ok, test, count=1):
    if not ok:
        raise RuntimeError(test)
    hits[test] += int(count)


def fold(x, n, l, centers):
    def triangle(t):
        v = t % (2*l)
        return np.minimum(v, 2*l-1-v)

    offsets = (x - centers) % n
    depths = np.maximum(8*l - np.minimum(offsets, n-offsets), 0)
    second = np.sort(depths, axis=1)[:, -2]
    p = triangle(centers - 8*l)
    y = triangle(x)
    top = depths.max(axis=1)
    damp = np.where(depths > 0,
                    np.where(depths == top[:, None], second[:, None], top[:, None]),
                    np.maximum(0, second[:, None] - l*np.arange(1, 5)))
    image = np.clip(p, y-damp, y+damp)
    require(np.all(image[second == 0] == y[second == 0]), "ordinary fold", sum(second == 0))
    require(np.all(image[second >= 5*l] == p), "constant intersection", sum(second >= 5*l))
    return image


def graph():
    # All sites, including repeats, ties, backtracks and cyclic corners.
    n, l = 36, 2
    z = np.array([0, 1, 16, 35])
    grid = np.arange(n**4)
    x = np.stack([(grid // n**i) % n for i in AXES], axis=1).astype(np.int16)
    image = np.vstack([fold(block, n, l, z) for block in np.array_split(x, 36)])
    image = image.astype(np.int8).reshape((n, n, n, n, 4))

    def step(tensor, axis):
        return np.roll(tensor, -1, axis=3-axis)

    neighbors = [step(image, i) for i in AXES]
    for other in neighbors:
        require(np.all(abs(other-image).sum(axis=-1) <= 1), "edges", n**4)
    for i, j in PAIRS:
        b, c, d = neighbors[i], step(neighbors[i], j), neighbors[j]
        distinct = ((b != d).any(axis=-1) & (image != c).any(axis=-1)
                    & (image != b).any(axis=-1) & (image != d).any(axis=-1)
                    & (c != b).any(axis=-1) & (c != d).any(axis=-1))
        # If not distinct, the nonconstant edges cancel in adjacent inverse pairs.
        a1, b1, c1, d1 = (val[distinct] for val in (image, b, c, d))
        require(np.all(a1+c1 == b1+d1)
                and np.all(abs(a1-c1).sum(axis=-1) == 2), "simple squares", len(a1))
        hits["collapsed squares"] += n**4 - len(a1)
    # Real admissible seam width. These are deterministic boundary probes only.
    n, l, q = 32*3**11, 16*3**7, 16000
    require(n % (2*l) == 0 and 24*l < n and l > q+4 and Q(22, 7*q) < Q(1, 4000),
            "large parameters")
    z = np.array([1, 2*l-1, n-1, 7*l])
    tests = [-8*l-1, -8*l, -8*l+1, -7*l, -1, 0, q-1, q, l, 3*l, 5*l, 8*l-1, 8*l, 9*l]
    x = (z + np.array(list(product(tests, repeat=4)))) % n
    image = fold(x, n, l, z)
    for e in np.eye(4, dtype=int):
        other = fold((x + e) % n, n, l, z)
        require(np.all(abs(image-other).sum(axis=-1) <= 1), "large edges", len(x))
    # Each link phase is in units of pi/q. Check arbitrary seam intersections
    # with all six labels at once, including faces straddling the negative jump.
    r = np.array(list(product([n-1, 0, 1, q-1, q, q+1, n//2], repeat=4)))
    labels = np.array(LABELS, dtype=np.int32).T

    def phases(pos):
        value = np.zeros((4, len(pos), 6), dtype=np.int32)
        for k, (i, j) in enumerate(PAIRS):
            value[i, :, k] = -(pos[:, i] == 0).astype(int)*np.maximum(q-pos[:, j], 0)
        return value

    base = phases(r)
    shifted = [phases((r+e) % n) for e in np.eye(4, dtype=int)]
    for k, (i, j) in enumerate(PAIRS):
        curl = (base[i] + shifted[i][j] - shifted[j][i] - base[j]) @ labels
        jump = q*((r[:, i] == 0) & (r[:, j] == n-1))[:, None]*labels[k]
        target = -((r[:, i] == 0) & (r[:, j] < q)).astype(int)[:, None]*labels[k]
        require(np.all((curl+jump-target) % (2*q) == 0), "all-label curls", curl.size)
        require(np.all(np.diff(np.arange(-q, 1)) == 1), "unit ramp steps", q)


def sectors():
    count = Counter()
    for bits in LABELS:
        h = (bits[0]*bits[5]-bits[1]*bits[4]+bits[2]*bits[3]) % 2
        spectator = any(all(i not in pair for pair, bit in zip(PAIRS, bits) if bit)
                        for i in AXES)
        count[(h, spectator)] += 1
    require(count == {(0, True): 23, (0, False): 13, (1, False): 28}, "period labels", 64)
    # All three spatial commutator bits, all quaternion frame choices mod center.
    forms = set()
    for rows in product(product(range(2), repeat=2), repeat=3):
        forms.add(tuple((a*d-b*c) % 2 for (a, b), (c, d) in combinations(rows, 2)))
    require(forms == set(product(range(2), repeat=3)), "spatial forms", len(forms))


def split():
    u, v, y = sp.symbols("U V y")
    for e in (1, -1):
        error = (u-y)**2 + (v-e*y)**2 - 2*(y-(u+e*v)/2)**2 - (u-e*v)**2/2
        require(sp.expand(error) == 0, "signed split")
    # For the involution 0 <-> 1, 2 <-> 3 on a discrete auxiliary space.
    for vals in product(range(6), repeat=4):
        paired = [vals[i ^ 1] for i in AXES]
        gap = sum(t*t-s*t for s, t in zip(vals, paired))
        require(2*gap == sum((s-t)**2 for s, t in zip(vals, paired)) and gap >= 0,
                "involutions")
    # Exact powers in the wall/tube optimization and in the analytic cut.
    for t, log_t, l, log_l, n_exp, log_exp in [
            (0, 1, Q(2, 3), Q(1, 3), Q(10, 3), Q(5, 3)),
            (Q(1, 4), Q(3, 8), Q(3, 4), Q(1, 8), Q(15, 4), Q(5, 8))]:
        require((4+2*t-l, 2*log_t-log_l) == (2+2*l+t, 2*log_l+log_t)
                == (n_exp, log_exp), "power balance")
        if t:
            require((4-t, 1-log_t) == (n_exp, log_exp), "zero bridge")
    require(8-5 == 3 and 8-3-5 == 0 and 8-5 == 4*2-5, "end scales")


def mass():
    u, a, b, beta, drift, k, f, g = sp.symbols("u a b beta drift k f g", nonzero=True)
    m = b*u + g*u**2
    z = beta + drift*u
    odd = (1+z**2)*m + z*m**3
    even = (1+z+z**2) + z*m**2
    ratio = odd/even
    X = (1+beta**2)/(1+beta+beta**2)
    ward = m*(k+z*u)/(a*(1+drift*u**2))
    for param, target in [(u, b*X), (2*(f*u+g*u**3), b*X/(2*f)), (ward, a*X/k)]:
        derivative = sp.diff(ratio, u).subs(u, 0)/sp.diff(param, u).subs(u, 0)
        require(sp.cancel(derivative-target) == 0, "tangents with gauge drift")
    # Exact slot products only. These tuples are not claimed to be realized spectra.
    x = sp.Symbol("x")
    for h, j, size in product(range(2), range(3), range(5)):
        q = 2*h + 4*j
        s2 = [sp.Rational(2*i+1, 2*i+5) for i in range(size)]
        p = x**(q//2) * prod(s+(1-s)*x*x for s in s2)
        leading = sp.expand(p).coeff(x, h)
        for v in (sp.Rational(1, 7), sp.Rational(1, 2), sp.S.One):
            weight = p.subs(x, v)/v**h
            fourth = int(q == 2*h)*prod((s/(s+(1-s)*v*v))**4 for s in s2)
            require((leading/weight)**4 == fourth and 0 <= leading <= weight,
                    "saturated quartet fixtures")


if __name__ == "__main__":
    sectors()
    graph()
    split()
    mass()
    print(json.dumps(dict(hits), sort_keys=True, indent=2))
