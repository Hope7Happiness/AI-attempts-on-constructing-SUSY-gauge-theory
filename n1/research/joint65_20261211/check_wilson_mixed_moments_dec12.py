"""Exact finite tests for the Wilson mixed moment calculation, Python 3."""
from fractions import Fraction as Q
from collections import Counter
from itertools import permutations, product
from math import comb, factorial

counts = Counter()


def check(name, cond):
    assert cond, name
    counts[name] += 1


def powers(n):
    # coefficients in u=(x-y)^2 and v=xy, indexed by exponent of v
    old = [2]
    new = [1, 2]
    for j in range(2, n+1):
        dest = new + [0]
        for i, t in enumerate(new):
            dest[i+1] += 2*t
        for i, t in enumerate(old):
            dest[i+2] -= t
        old, new = new, dest
    return new


def expansion():
    for n in range(1, 42):
        c = powers(n)
        check("highest power", c[n] == 2)
        # coefficient of d^k T d^(2n-k). No commutation past T.
        out = [Q(0)]*(2*n+1)
        out[0] = out[-1] = Q(1, 2)
        for a in range(n):
            for k in range(2*(n-a)+1):
                out[a+k] -= Q(c[a], 2)*(-1)**k*comb(2*(n-a), k)
        check("ordered operators", out == [0]*n+[1]+[0]*n)
        if n == 1:
            check("interior sign n=1", -Q(c[0], 2) == -Q(1, 2))


def interpolation():
    # sqrt(uv) <= z*v + u/(4z) and C sqrt(uw) <= w/2+C^2*u/2
    # hence w <= t*v + (1/t+C^2)*u. Eliminate from a=1 upwards.
    def step(a, t, C):
        if a == 1:
            return t, 1/t+C*C
        s = t/2
        k = 1/s+C*C
        prev, rest = step(a-1, 1/(2*k), C)
        check("positive elimination", 1-k*prev == Q(1, 2))
        return s/(1-k*prev), k*rest/(1-k*prev)

    for C, n in product([Q(1, 2), Q(1), Q(23)], range(2, 10)):
        c = powers(n)
        t = 1/(2+C*sum(map(abs, c)))
        for a in range(1, n):
            coef, rem = step(a, t, C)
            check("one step", coef == t and rem > 0)
        cost = sum(C*abs(c[a])*t**(n-a)/2 for a in range(1, n))
        check("absorb", cost < Q(1, 2))


def angular():
    # Left quaternion multiplications in the real regular representation.
    def mul(i, j):
        if not i or not j:
            return i+j, 1
        if i == j:
            return 0, -1
        return 6-i-j, (1 if (j-i) % 3 == 1 else -1)

    def act(i, j, v):
        a, s = mul(j, v)
        b, t = mul(i, a)
        return b, Q(s*t, 4)

    for i, j in permutations(range(1, 4), 2):
        for v in range(4):
            k, sign = mul(i, j)
            dst, w = mul(k, v)
            a, p = act(i, j, v)
            b, q = act(j, i, v)
            check("angular bracket", a == b == dst and p-q == Q(sign*w, 2))
    for n in range(1, 8):
        for k in range(n+1):
            for i in range(n+1):
                # Polarize (x D1+y D2)^n in n labelled slots, k of type 1.
                weight = sum((-1)**(n-a-b)*comb(k, a)*comb(n-k, b)*a**i*b**(n-i)
                             for a in range(k+1) for b in range(n-k+1))
                check("ordered polarization", weight == (
                    factorial(i)*factorial(n-i) if i == k else 0))


def inverse():
    for mass in [Q(-2, 3), Q(-1, 2592), Q(0), Q(13, 2)]:
        z = 3/(mass+4)
        check("convergence", 0 < z < 1)
        partial = 0
        for j in range(31):
            partial += 6**j/(2*(mass+4))**j/(mass+4)
            check("walk tail", partial+z**(j+1)/(mass+1) == 1/(mass+1))


if __name__ == "__main__":
    for test in [expansion, interpolation, angular, inverse]:
        test()
    print(dict(counts))
    print("Exact finite checks passed:", sum(counts.values()))
