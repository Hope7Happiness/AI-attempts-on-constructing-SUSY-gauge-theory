"""Finite rational checks for wilson.md. No sampling of a gauge measure."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod


counts = Counter()


def check(label, predicate):
    if not predicate:
        raise AssertionError(label)
    counts[label] += 1


one = (1, 0, 0, 0)
zero = (0, 0, 0, 0)


def mul(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def word(xs):
    result = one
    for x in xs:
        result = mul(result, x)
    return result


def add(*xs):
    return tuple(map(sum, zip(*xs))) if xs else zero


def scale(a, x):
    return tuple(a*t for t in x)


def sub(x, y):
    return add(x, scale(-1, y))


def direction(xs, ds):
    return add(*(word(xs[:i] + [ds[i]] + xs[i+1:]) for i in range(len(xs))))


def norm2(x):
    return sum(t*t for t in x)


def midpoint():
    # Rational unit quaternion products, including changes of multiplication order.
    basis = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    for j in range(3):
        for n in range(1, 9):
            x = [basis[(j+i) % 3] for i in range(n)]
            y = [mul(t, add(scale(Q(3, 5), one), scale(Q(4, 5), basis[(i+1) % 3])))
                 for i, t in enumerate(x)]
            check('unit words', norm2(word(x)) == norm2(word(y)) == 1)
            m = [scale(Q(1, 2), add(a, b)) for a, b in zip(x, y)]
            ds = [sub(a, b) for a, b in zip(x, y)]
            direct = sub(sub(word(x), word(y)), direction(m, ds))
            total = zero
            for k in range(1, n+1):
                pieces = add(*(word([ds[i] if i in indices else x[i] for i in range(n)])
                               for indices in combinations(range(n), k)))
                coefficient = (-1)**(k-1)*(1-Q(k, 2**(k-1)))
                if k <= 2:
                    check('two cancellations', coefficient == 0)
                else:
                    # Fix the k-2 middle insertions and sum over the outside ones.
                    grouped = zero
                    for middle in combinations(range(1, n-1), k-2):
                        a, b = middle[0], middle[-1]
                        terms = [direction(x[:a], ds[:a])]
                        terms += [ds[i] if i in middle else x[i] for i in range(a, b+1)]
                        terms += [direction(x[b+1:], ds[b+1:])]
                        grouped = add(grouped, word(terms))
                    check('independent ends', grouped == pieces)
                total = add(total, scale(coefficient, pieces))
            check('midpoint defect', direct == total)
            for k in range(1, n+1):
                for start in (0, n-k):
                    a, b, d = (s[start:start+k] for s in (x, y, ds))
                    gap = sub(word(a), word(b))
                    left = add(*(word([sub(word(a[:i]), word(b[:i])), d[i]] + a[i+1:])
                                 for i in range(k)))
                    right = add(*(word(a[:i] + [d[i], sub(word(a[i+1:]), word(b[i+1:]))])
                                  for i in range(k)))
                    check('prefix and suffix', direction(a, d) == add(gap, left) == add(gap, right))


def weights(r):
    k = r.bit_length()-1
    at_next = Q(r-2**k, 2**k)
    return Counter({k: 1-at_next, k+1: at_next})


def path_scales():
    for d in range(1, 164):
        for stop in range(d+1):
            start = 0
            for k in reversed(range(d.bit_length())):
                w = 2**k
                if stop & w:
                    check('aligned dyadic piece', start % w == 0 and start+w <= d)
                    check('reflected piece', d-start-w >= 0)
                    start += w
            check('complete prefix', start == stop)
        p, q = weights(d), weights(d+1)
        check('interpolation normalization', sum(p.values()) == sum(q.values()) == 1)
        check('interpolation variation', d*sum(abs(p[k]-q[k]) for k in p.keys() | q.keys()) <= 4)
        for k in p.keys() | q.keys():
            if p[k] != q[k]:
                check('local terminal step', 2**k <= 4*d and d <= 2*2**k)
    for k in range(1, 18):
        w = 2**k
        cube = (2*w+1)**4
        common = 2*w*(2*w+1)**3
        move = 2*Q(cube-common, cube)
        check('translated probability', move == Q(2, 2*w+1) <= Q(1, w))
        # Signed cancellation permits removing the intermediate site in the changed layer.
        for u in (3, 5, -11):
            old = sum(i**2 + 7*i for i in range(-w, w+1))
            new = sum(i**2 + 7*i for i in range(1-w, w+2))
            changed = ((w+1)**2 + 7*(w+1)-u) - (w*w-7*w-u)
            check('path removal', new-old == changed)


def trace_difference():
    # Left multiplication by any unit quaternion is a real orthogonal matrix.
    basis = [one, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    examples = [tuple(t for e in basis for t in mul(x, e)) for x in basis + [
        (Q(3, 5), 0, Q(4, 5), 0), (Q(1, 2),)*4]]
    for u in examples:
        for v in examples:
            a = sub(u, v)
            for w in examples:
                b = sub(w, v)
                trace = sum(i*j for i, j in zip(w, a))
                correction = sum(i*j for i, j in zip(b, a))
                check('orthogonal trace', trace == -Q(1, 2)*norm2(a) + correction)
                check('trace remainder', correction**2 <= norm2(a)*norm2(b))


def powers():
    # Exact formal powers of beta and ell, written as tuples.
    def power(p, i):
        return tuple(x*i for x in p)

    def times(*ps):
        return tuple(map(sum, zip(*ps)))

    q = (Q(-1, 2), 1)
    cutoff = power(q, -1)
    h = (Q(-1, 2), Q(1, 2))
    defect = times(power(cutoff, 3), power(h, 3))
    chord = times(cutoff, (Q(-1, 2), 0))
    check('largest rectangle', defect < chord)
    allowance = (-1, 3)
    bad_shell_square = times(allowance, (-1, 0))
    check('disjoint residual squares', times(bad_shell_square, (0, 1)) == power(q, 4))
    check('cutoff trace', power(q, 3) < (-1, 0))
    check('rank closure', times(q, (0, 1), (Q(-1, 2), 0)) == power(q, 2))
    check('low-count gain', power(q, 4) < (Q(-8, 5), 0))
    check('signed-change allowance', (-1, 2) < allowance)


if __name__ == '__main__':
    midpoint()
    path_scales()
    trace_difference()
    powers()
    print('Wilson path checks', sum(counts.values()), dict(counts))

