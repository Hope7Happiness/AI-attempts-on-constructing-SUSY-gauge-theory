"""Exact finite tests for the low-product derivative argument."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from random import Random

counts = Counter()


def check(label, valid):
    if not valid:
        raise AssertionError(label)
    counts[label] += 1


# Integer polynomials in the four real coordinates of one unit quaternion.
zero = (0, 0, 0, 0)
one = {zero: 1}
axes = range(3)


def add(*polynomials):
    out = Counter()
    for p in polynomials:
        out.update(p)
    return {i: n for i, n in out.items() if n}


def scale(n, p):
    return {i: n*c for i, c in p.items() if n*c}


def mul(*polynomials):
    out = one
    for p in polynomials:
        tmp = Counter()
        for (a, b, c, d), u in out.items():
            for (e, f, g, h), v in p.items():
                tmp[a+e, b+f, c+g, d+h] += u*v
        out = {i: n for i, n in tmp.items() if n}
    return out


def eps(i, j, k):
    if i == j or i == k or j == k:
        return 0
    return 1 if (j-i) % 3 == 1 else -1


def x(i, p):
    # Velocity (0,e_i) q. These fields have bracket -2 eps_ijk X_k.
    pairs = [(0, i+1, -1), (i+1, 0, 1)]
    pairs += [(k+1, j+1, eps(i, j, k)) for j, k in product(axes, repeat=2)
              if eps(i, j, k)]
    out = Counter()
    for powers, c in p.items():
        for src, dst, sign in pairs:
            if powers[src]:
                key = list(powers)
                key[src] -= 1
                key[dst] += 1
                out[tuple(key)] += c*sign*powers[src]
    return {key: val for key, val in out.items() if val}


@lru_cache(maxsize=None)
def haar_power(powers):
    if any(j % 2 for j in powers):
        return F(0)
    return F(prod(prod(range(1, j, 2)) for j in powers),
             prod(range(4, 4+sum(powers), 2)))


def haar(p):
    return sum((c*haar_power(index) for index, c in p.items()), F(0))


def sphere():
    rng = Random(305)
    q = [{tuple(int(i == j) for i in range(4)): 1} for j in range(4)]
    for a, b, c in product(range(4), repeat=3):
        f = mul(q[a], q[b], q[c])
        for i, j in product(axes, repeat=2):
            commutator = add(x(i, x(j, f)), scale(-1, x(j, x(i, f))))
            check("noncommuting rotation order", commutator ==
                  add(*(scale(-2*eps(i, j, k), x(k, f)) for k in axes)))
            check("Haar divergence", haar(x(i, mul(q[j], f))) == 0)
    for trial in range(16):
        density = add(scale(6, one), scale((trial % 5)-2, q[0]),
                      scale(trial % 3-1, mul(q[1], q[2])))
        v = [add(scale(rng.randint(-3, 3), one), scale(rng.randint(-5, 5), q[i]),
                 mul(q[(i+1) % 4], q[(i+2) % 4])) for i in axes]
        y = [mul(density, z) for z in v]
        divergence = add(*(add(x(i, y[i]), mul(v[i], x(i, density))) for i in axes))
        check("weighted divergence", haar(mul(density, divergence)) == 0)

        def cov(i, j):
            return add(x(i, y[j]), *(scale(-eps(i, k, j), y[k]) for k in axes))

        cross = add(*(mul(cov(i, j), cov(j, i)) for i, j in product(axes, repeat=2)))
        ric = scale(2, add(*(mul(z, z) for z in y)))
        hess = add(*(mul(v[i], v[j], add(mul(density, x(i, x(j, density))),
                   scale(-1, mul(x(i, density), x(j, density)))))
                     for i, j in product(axes, repeat=2)))
        lhs = haar(mul(density, divergence, divergence))
        rhs = haar(mul(density, add(cross, ric, scale(-1, hess))))
        check("weighted round Yano", lhs > 0 and lhs == rhs)
        u = add(q[1], mul(q[0], q[2]))
        f = x(trial % 3, density)
        direct = add(*(mul(u, y[i], x(i, f)) for i in axes))
        dual = add(mul(u, f, divergence), *(mul(f, y[i], x(i, u)) for i in axes))
        check("cutoff term", haar(mul(density, add(direct, dual))) == 0)


def lists():
    rng = Random(2130521)
    for n in (2, 3, 5, 7):
        d = [F(1+rng.randrange(100)) for _ in range(n)]
        a = [[F(rng.randint(-100, 100)) for _ in range(n)] for _ in range(n)]
        for i, j in product(range(n), repeat=2):
            check("transposed weights", 2*abs(a[i][j]*a[j][i])
                  <= (d[i]/d[j])*a[i][j]**2 + (d[j]/d[i])*a[j][i]**2)
        z = [F(1, n*int(w)) for w in d]
        check("velocity", sum(w*y*y for w, y in zip(d, z)) <= 1)
        for s in range(1, 4):
            for r in range(3):
                direct = F(0)
                squared = F(0)
                for tail in product(range(n), repeat=r):
                    value = F(0)
                    for head in product(range(n), repeat=s):
                        raw = F(rng.randrange(-41, 47))
                        value += raw*prod(z[i] for i in head)
                        squared += raw**2/prod(d[i] for i in head+tail)
                    direct += value**2/prod(d[i] for i in tail)
                check("ordered list contraction", direct <= squared)


def powers():
    for k in range(1, 41):
        for r in range(1, k+1):
            check("divergence exponents", -2*r+(r-1)+(r+1) == 0)
            check("square root recurrence", 1-F(1, 2**r) == (1+(1-F(1, 2**(r-1))))/2)
            for l in range(1, 10):
                check("truncation powers", r+l <= k or -r <= l-k-1)
        alpha = 1-F(1, 2**k)
        for steps in range(1, 25):
            check("outer cost", (1-alpha**steps)/(1-alpha) <= 2**k)
    for n in (32, 96, 288, 864, 2592):
        for r in range(1, 7):
            for l in range(1, r+1):
                # One distinguished denominator absorbs the left resolvent.
                w = [F(n+j, 2*n) for j in range(l)]
                for j in range(l):
                    test = n*n*w[j]*w[j]/(1+n*n*w[j]*w[j])
                    check("single resolvent cost", 0 < test < 1)


if __name__ == "__main__":
    sphere()
    lists()
    powers()
    for name, value in counts.items():
        print(name, value)
    print("PASS", sum(counts.values()), "exact assertions")
