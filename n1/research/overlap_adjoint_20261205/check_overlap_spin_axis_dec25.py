"""Enclose the full axis Ward residue on the exceptional six-site torus.

Python standard library. Every interval endpoint is a multiple of 2**-112.
The Fourier transforms use all four components on each mesh independently.
"""
from itertools import combinations, product
from math import isqrt


UNIT = 1 << 112


def ceil_div(num, den):
    return -((-num) // den)


class Interval:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        if hi < lo:
            raise ValueError("reversed interval")
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        if isinstance(other, int):
            other = exact(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if isinstance(other, int):
            return (Interval(self.lo*other, self.hi*other) if other >= 0
                    else Interval(self.hi*other, self.lo*other))
        vals = (self.lo*other.lo, self.lo*other.hi,
                self.hi*other.lo, self.hi*other.hi)
        return Interval(min(vals)//UNIT, ceil_div(max(vals), UNIT))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, int):
            if other <= 0:
                raise ValueError("expected positive denominator")
            return Interval(self.lo//other, ceil_div(self.hi, other))
        if other.lo <= 0:
            raise ValueError("inversion outside positive interval")
        return self * Interval(UNIT**2 // other.hi, ceil_div(UNIT**2, other.lo))

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("negative lower bound")
        low, high = isqrt(self.lo*UNIT), isqrt(self.hi*UNIT)
        return Interval(low, high + int(high*high < self.hi*UNIT))

    def bracket(self, scale):
        return (self.lo*scale//UNIT, ceil_div(self.hi*scale, UNIT))

    def contains(self, n):
        return self.lo <= n*UNIT <= self.hi


def exact(n):
    if not isinstance(n, int):
        raise TypeError("integer required")
    return Interval(n*UNIT, n*UNIT)


def check(v, data):
    if not v:
        raise ArithmeticError(data)


ZERO, ONE = exact(0), exact(1)
QUARTER = (ZERO, ONE/2, exact(3).sqrt()/2, ONE)
SINE = QUARTER + QUARTER[2:0:-1] + tuple(-x for x in QUARTER + QUARTER[2:0:-1])
COSINE = SINE[3:] + SINE[:3]
AXES = tuple(range(4))                     # spatial indices 0..2, time 3
PLANES = tuple(combinations(AXES, 2))
VOLUME = 6**4
ORIGIN = (0, 0, 0, 2)
NEIGHBORS = {(mu, step): tuple(i + step*(nu == mu) for nu, i in enumerate(ORIGIN))
             for mu in AXES for step in (-1, 1)}
SITES = [ORIGIN, *NEIGHBORS.values()]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def trace(*word):
    # Euclidean Clifford trace by cancelling the first generator in turn.
    if not word:
        return 4
    try:
        j = word.index(word[0], 1)
    except ValueError:
        return 0
    return (-1)**(j-1)*trace(*(word[1:j]+word[j+1:]))


def gauge():
    # Three real colors, the zero mode of the Gaussian curl omitted.
    # The constant commutator is inserted at the zero Fourier coefficient.
    out = {x: [[ZERO for _ in PLANES] for _ in PLANES] for x in SITES}
    for wave in product(range(6), repeat=4):
        d = [2*SINE[k] for k in wave]
        h = [COSINE[k] for k in wave]
        den = dot(d, d)
        curl = []
        for i, j in PLANES:
            row = [ZERO]*4
            row[j], row[i] = h[i]*h[j]*d[i], -h[i]*h[j]*d[j]
            curl.append(row)
        phases = [COSINE[2*dot(wave, x) % 12] for x in SITES]
        for i, left in enumerate(curl):
            for j, right in enumerate(curl):
                value = 3*dot(left, right)/den if any(wave) else exact(int(i == j))
                for x, c in zip(SITES, phases):
                    out[x][i][j] += c*value
    return {x: [[v/VOLUME for v in row] for row in X] for x, X in out.items()}


def fermion():
    # The odd sine multiplier times -i gives the real sine transform.
    # The scalar in the differentiated inverse is -K^2.
    out = {x: [ZERO]*5 for x in SITES}
    for wave in product(range(1, 12, 2), repeat=4):
        v = [SINE[k] for k in wave]
        b = 3 - sum(COSINE[k] for k in wave)
        den = (b*b + dot(v, v)).sqrt() + b
        vector = [s/den for s in v]
        scalar = dot(vector, vector)
        for x in SITES:
            angle = dot(wave, x) % 12
            for i in AXES:
                out[x][i] += SINE[angle]*vector[i]
            out[x][4] += COSINE[angle]*scalar
    return {x: [v/VOLUME for v in row] for x, row in out.items()}


def ward(X, F, x, kind, mu, projection, prime):
    # Each probe Q contributes C^-1 Q^T C = -Q, cancelling covariance sign.
    total = ZERO
    middle = [((), F[x][4])] if prime else [((i,), F[x][i]) for i in AXES]
    for pi, (i, j) in enumerate(PLANES):
        if kind == "S":
            row = (i, j, mu)
        elif kind == "T" and mu in (i, j):
            row = (j,) if mu == i else (i,)
        elif kind == "chi":
            row = (i, j)
        else:
            continue
        sign = -1 if kind == "T" and mu == j else 1
        for qi, plane in enumerate(PLANES):
            for g, v in middle:
                total += sign*trace(*projection, *row, *g, *plane)*X[x][pi][qi]*v
    return total


def main():
    for j in range(12):
        check((SINE[j]*SINE[j]+COSINE[j]*COSINE[j]).contains(1), j)
    X, F = gauge(), fermion()

    def div(kind, prime):
        p = (3,) if prime else ()
        return sum(step*ward(X, F, x, kind, mu, p, prime)
                   for (mu, step), x in NEIGHBORS.items())/2

    c = ward(X, F, ORIGIN, "chi", None, (3,), False)
    s, tau = div("S", False), div("T", False)
    ds, dtau = div("S", True), div("T", True)
    slope = ds*tau - s*dtau
    check(c.hi < 0 and not tau.contains(0), "zero in critical readings")
    check(not slope.contains(0), "zero in differentiated numerator")
    for name, v in zip(("c2", "s1", "tau1", "s2prime", "tau2prime", "Pprime"),
                       (c, s, tau, ds, dtau, slope)):
        print(name, "times 10^12", v.bracket(10**12))
    print("PASS", VOLUME, "periodic gauge and", VOLUME, "four-AP spin modes,",
          len(SITES), "positions")


if __name__ == "__main__":
    main()
