"""Finite diagnostics for wilson_iterated_transport_dec13.md.

Use python3 -I -B check_wilson_iterated_transport_dec13.py.
All inputs are exact. No physical gauge integration is performed.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

COUNTS = {}


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    COUNTS[group] = COUNTS.get(group, 0) + 1


ONE = (F(1), F(0), F(0), F(0))
ZERO = (F(0),)*4


def times(a, b):
    r, x, y, z = a
    s, u, v, w = b
    return (r*s-x*u-y*v-z*w, r*u+x*s+y*w-z*v,
            r*v+y*s+z*u-x*w, r*w+z*s+x*v-y*u)


def scale(c, v):
    return tuple(c*x for x in v)


def minus(v, w):
    return tuple(a-b for a, b in zip(v, w))


def total(vectors):
    result = list(ZERO)
    for v in vectors:
        for j, vj in enumerate(v):
            result[j] += vj
    return tuple(result)


def norm2(v):
    return sum(x*x for x in v)


def multiply(vectors):
    result = ONE
    for v in vectors:
        result = times(result, v)
    return result


def unit(j):
    # A rotating family with small rational chord lengths, and larger ones.
    a, b = [(3, 4), (5, 12), (7, 24), (33, 56),
            (63, 16), (285, 68), (399, 40)][j % 7]
    den = [5, 13, 25, 65, 65, 293, 401][j % 7]
    v = [F(a, den), F(0), F(0), F(0)]
    v[1 + j % 3] = F((-1)**(j % 2)*b, den)
    return tuple(v)


def midpoint():
    for d in range(1, 10):
        for seed in range(9):
            x = [unit(i+seed) for i in range(d)]
            y = [unit(7+2*i+seed) for i in range(d)]
            check('ordered', all(norm2(xi) == 1 for xi in x+y))
            m = [scale(F(1, 2), total([a, b])) for a, b in zip(x, y)]
            diff = [minus(a, b) for a, b in zip(x, y)]
            for start in range(d):
                first = total(multiply(m[start:i]+[diff[i]]+m[i+1:])
                              for i in range(start, d))
                error = minus(minus(multiply(x[start:]), multiply(y[start:])), first)
                formula = total(
                    multiply([minus(multiply(x[start:i]), multiply(y[start:i])),
                              diff[i]]+m[i+1:j]+[diff[j]]+m[j+1:])
                    for i in range(start, d) for j in range(i+1, d))
                check('ordered', scale(4, error) == formula)
                peak2 = max(norm2(minus(multiply(x[i:j]), multiply(y[i:j])))
                            for i in range(start, d) for j in range(i+1, d+1))
                upper_s2 = (d-start)*sum(map(norm2, diff[start:]))
                check('ordered', 64*norm2(error) <= peak2*upper_s2**2)
    # Every link close to identity, guaranteeing S<=1 by Cauchy.
    for d in range(1, 10):
        x = [ONE]*d
        y = [unit(6+7*i) for i in range(d)]
        m = [scale(F(1, 2), total([a, b])) for a, b in zip(x, y)]
        steps = [minus(a, b) for a, b in zip(x, y)]
        first = total(multiply(m[:i]+[steps[i]]+m[i+1:]) for i in range(d))
        error = minus(minus(multiply(x), multiply(y)), first)
        peak2 = max(norm2(minus(multiply(x[i:j]), multiply(y[i:j])))
                    for i in range(d) for j in range(i+1, d+1))
        upper_s2 = d*sum(map(norm2, steps))
        check('short', upper_s2 <= 1 and norm2(error) <= upper_s2*peak2**2)


def reverse_cuts():
    for n in range(5, 21):
        for d in range(1, (n+1)//2):
            for h in range(1, d+1):
                # Each strip is at a distinct old time, possibly wrapping
                # the new time circle. Each may have its own length.
                paths = [{((j*h+i) % n, j) for i in range(1+j % d)}
                         for j in range(n-1)]
                kept = [[path for path in paths if all(i != cut for i, _ in path)]
                        for cut in range(n)]
                check('cuts', 2*max(map(len, kept)) >= len(paths))
                check('cuts', sum(map(len, kept)) ==
                      n*len(paths)-sum(map(len, paths)))
                for row in kept:
                    check('cuts', len(set().union(*row)) == sum(map(len, row)))


def shifted_tents():
    # A finite chain of centers. Every transport is a unit quaternion
    # with ordered, generally noncommuting products. A single path
    # from v to z need not factor via an intermediate point.
    def connection(v, z):
        if v == z:
            return ONE
        t = unit(3*min(v, z)+max(v, z))
        return t if v < z else (t[0], -t[1], -t[2], -t[3])

    for p in (3, 4, 6):
        @lru_cache(None)
        def tent(i, v):
            w = F(2*i+3+(v % 3), 4)
            weights = {z: max(0, 1-F(abs(z-v))/w) for z in range(v-5, v+6)}
            return {z: value/sum(weights.values()) for z, value in weights.items() if value}

        @lru_cache(None)
        def average(i, v):
            if i == p:
                return connection(v, 0)
            return total(scale(b, times(connection(v, z), average(i+1, z)))
                         for z, b in tent(i, v).items())

        @lru_cache(None)
        def check_step(i, v, u):
            difference = minus(times(connection(v, u), average(i, u)), average(i, v))
            if i == p:
                return difference
            aa, bb = tent(i, u), tent(i, v)
            first = total(scale(b, times(minus(times(connection(v, u), connection(u, z)),
                                               connection(v, z)), average(i+1, z)))
                          for z, b in aa.items())
            second = total(scale(aa.get(z, 0)-bb.get(z, 0), check_step(i+1, v, z))
                           for z in aa.keys() | bb.keys())
            check('tent', sum(aa.values()) == sum(bb.values()) == 1)
            check('tent', total([first, second]) == difference)
            check('tent', norm2(average(i, v)) <= 1)
            return difference

        for v in range(-3, 4):
            for sign in [-1, 1]:
                check_step(1, v, v+sign)


def powers():
    for p in [3, 4, 5, 6, 10, 16, 31, 100]:
        alpha = F(p, 2*p+1)
        check('powers', 2*alpha == F(1, 2)+alpha*(1-F(1, 2*p)))
        check('powers', 1-F(1, p)-2*alpha < 0)
        check('powers', 2*alpha-(4*alpha-1) == F(1, 2*p+1))
        check('powers', 4*alpha-1 > alpha and 2*alpha < 1)
        for j, k in product(range(21), repeat=2):
            r, v = F(j, 40), alpha*k/20
            width = r*(p-1)/p
            check('powers', (3*width+r)/2-1 <= -F(3, 4*p))
            bound = min(-2*r+r/p-1, 2*r+r/p-1-4*v)
            check('powers', bound <= -1-2*v+v/p)
            check('powers', -1-2*alpha < -1-2*v+v/p)
        for stage in range(1, p+1):
            cost = prod(F(i, i+1) for i in range(1, stage))
            check('powers', cost == F(1, stage))
            previous, current = F(stage-1, p), F(stage, p)
            check('powers', -2*previous+current+previous == F(1, p))
            check('powers', -2*previous+2*(current+previous) <= 2)


if __name__ == '__main__':
    midpoint()
    reverse_cuts()
    shifted_tents()
    powers()
    print(COUNTS)
    print(sum(COUNTS.values()), 'exact assertions passed')
