"""Finite checks for the overlap pressure chart. No asymptotic sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

checks = Counter()


def ok(label, valid):
    assert valid, label
    checks[label] += 1


def path(start, runs):
    # Ordered positive edges with their signs. Cancel only adjacent inverses.
    x = list(start)
    word = []
    for axis, distance in runs:
        sign = 1 if distance > 0 else -1
        for _ in range(abs(distance)):
            x[axis] += min(0, sign)
            edge = (tuple(x), axis)
            if word and word[-1] == (edge, -sign):
                word.pop()
            else:
                word.append((edge, sign))
            x[axis] += max(0, sign)
    return tuple(x), word


def step(start, runs, i, u):
    original = list(enumerate(runs))+[(i, u)]
    target, word = path(start, original)
    for j in reversed(range(i+1, 4)):
        # Exchanging two entire runs inserts a rectangular loop at the prefix.
        prefix, first, second, suffix = original[:j], original[j], original[j+1], original[j+2:]
        ok('tested directions', first[0] in (1, 2, 3) and second == (i, u))
        loop = [first, second, (j, -first[1]), (i, -u)]
        y, _ = path(start, prefix)
        z, rectangle = path(y, loop)
        ok('one whole rectangle', z == y and len(rectangle) ==
           (2*(abs(first[1])+abs(u)) if first[1] else 0))
        ok('free group exchange', path(start, prefix+loop+[second, first]+suffix)
           == (target, word))
        original[j], original[j+1] = second, first
        _, word = path(start, original)
    direct = list(enumerate(runs))
    direct[i] = (i, runs[i]+u)
    ok('final cancellation', path(start, direct) == (target, word))


def chart_checks():
    for runs in product(range(4), repeat=4):
        for i in range(4):
            for u in (-2, -1, 1, 2):
                if 0 <= runs[i]+u <= 3:
                    step((0,)*4, runs, i, u)
    for runs in product((-2, -1, 0, 1, 2), repeat=4):
        for i in range(4):
            for u in (-1, 1):
                if abs(runs[i]+u) <= 2:
                    step((3,)*4, runs, i, u)
    for r in range(1, 15):
        for size in (2*r, 2*r+1, 3*r+2):
            weights = []
            for x in range(size):
                raw = [max(0, r-abs(a-x)) for a in range(size)]
                ok('inward half', 2*sum(raw) >= r**2)
                v = [F(w, sum(raw)) for w in raw]
                ok('partition', sum(v) == 1)
                if weights:
                    diff = sum(abs(s-t) for s, t in zip(weights, v))
                    common = sum(min(s, t) for s, t in zip(weights, v))
                    ok('unmatched mass', diff == 2*(1-common) and diff*r <= 4)
                weights = v
    for ell in range(2, 44):
        for period in range(2*ell, 25*ell):
            q, rem = divmod(period, ell)
            cells = [ell]*(q-1)+[ell+rem]
            ok('open partition', sum(cells) == period and max(cells) < 2*ell
               and 3*ell*cells.count(ell) >= period)


def determinant(matrix):
    n = len(matrix)
    return sum((-1)**sum(p[i] > p[j] for j in range(n) for i in range(j))
               * prod(matrix[i][p[i]] for i in range(n)) for p in permutations(range(n)))


def jacobian_checks():
    # Rational local angle chart on a four-cycle, frames depending on all inputs.
    # At input x the angle displacement is (z-1)(x-g_head(x)+g_tail(x)).
    for x in product((F(-1, 5), F(1, 9), F(1, 4)), repeat=4):
        dg = [[(i+1)*x[j]+int(i == j) for j in range(4)] for i in range(4)]
        dx = [[int(i == j)-dg[(i+1) % 4][j]+dg[i][j] for j in range(4)]
              for i in range(4)]
        for loss in (F(1, 64), F(1, 128), F(1, 4096)):
            df = [[int(i == j)-loss*dx[i][j] for j in range(4)] for i in range(4)]
            bound = loss*max(sum(map(abs, row)) for row in dx)
            ok('tangent shift', bound < F(1, 2))
            ok('Haar Jacobian model', (1-bound)**4 <= determinant(df) <= (1+bound)**4)
            ok('closed path scaling', all(sum(df[i][j] for i in range(4)) == 1-loss
                                         for j in range(4)))


def spectrum_checks():
    for v in range(41):
        # Unit circle parameter for 2D-1, including both real endpoints.
        z = F(v, 40)
        real = z*z/(1+z*z)
        imag = z/(1+z*z)
        for a, b in ((real, imag), (1-real, -imag)):
            prev = F(0)
            for j in range(65):
                m = F(j, 64)
                value = (m+(1-m)*a)**2+((1-m)*b)**2
                ok('overlap mass', prev <= value == m*m+(1-m*m)*(a*a+b*b) <= 1)
                prev = value
    # Rational Taylor coefficients of the three subtractions and the log.
    for power in range(1, 10):
        log_coeff = F((-1)**(power-1), power)
        counter = {1: -1, 2: F(1, 2), 3: F(-1, 3)}.get(power, 0)
        ok('subtractions', (log_coeff+counter == 0) == (power < 4))
    for k in range(1, 101):
        beta = 2**(4*k)
        d = F(1, 2**k)
        ell = 1
        while 3*ell*(1+4*k) <= beta:
            ell *= 3
        r = 2**k
        ok('ternary choice', ell*(1+4*k) <= beta < 3*ell*(1+4*k))
        ok('spectral costs', d**4 == F(1, beta) and F(1, beta**2)/d <= F(1, beta))
        ok('ray and chart costs', F(r*ell, beta**6) <= F(1, beta**4))
        ok('bump cost', r*r*r*(1+4*k) <= 4*beta)


if __name__ == '__main__':
    chart_checks()
    jacobian_checks()
    spectrum_checks()
    print(dict(checks))
    print(sum(checks.values()), 'exact finite checks passed')
