"""Exact finite checks of the variational lower estimate for Issue 305.

OpenAI Codex GPT-6 /root/overlap under Li Botao. The resolvent fixtures
are finite algebra tests, not samples of the thermal gauge probability.
"""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product

checks = {}


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    checks[label] = checks.get(label, 0) + 1


def matrix(n, f):
    return tuple(tuple(F(f(i, j)) for j in range(n)) for i in range(n))


def identity(n):
    return matrix(n, lambda i, j: int(i == j))


def transpose(a):
    return tuple(zip(*a))


def scale(x, a):
    return tuple(tuple(x*v for v in row) for row in a)


def add(*args):
    return tuple(tuple(sum(v) for v in zip(*rows)) for rows in zip(*args))


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, *more):
    for b in more:
        columns = transpose(b)
        a = tuple(tuple(sum(v*w for v, w in zip(row, col) if v and w)
                        for col in columns) for row in a)
    return a


def inverse(a):
    n = len(a)
    work = [list(row + extra) for row, extra in zip(a, identity(n))]
    for i in range(n):
        pivot = next(k for k in range(i, n) if work[k][i])
        work[i], work[pivot] = work[pivot], work[i]
        row = [x/work[i][i] for x in work[i]]
        work[i] = row
        for k in range(n):
            if k != i:
                work[k] = [v-work[k][i]*w for v, w in zip(work[k], row)]
    return tuple(tuple(row[n:]) for row in work)


def color(a):
    return matrix(len(a)//3, lambda i, j: sum(a[3*i+k][3*j+k] for k in range(3)))


def rotation(axis, t):
    t = F(t)
    c = (1-t*t)/(1+t*t)
    s = 2*t/(1+t*t)
    j, k = (axis+1) % 3, (axis+2) % 3
    a = [list(row) for row in identity(3)]
    a[j][j], a[k][k], a[j][k], a[k][j] = c, c, s, -s
    return tuple(tuple(row) for row in a)


def resolvents():
    unit = identity(3)
    for i in range(1, 8):
        # Three sites, signed last edge, two nonunitary site multipliers.
        links = [rotation(j, F(i, i+j+1)) for j in range(3)]
        for link in links:
            check("rotation", mul(link, transpose(link)) == unit)
        mixing = F(i, 9)
        frames = [unit, add(scale(mixing, links[0]), scale(1-mixing, links[1])),
                  add(scale(mixing, unit), scale(1-mixing, links[2]))]
        Q = matrix(9, lambda j, k: frames[j//3][j%3][k%3] if j//3 == k//3 else 0)
        u = color(mul(transpose(Q), Q))
        check("nonunitary", u[0][0] == 3 and u[1][1] < 3 and u[2][2] < 3)
        for sign in (-1, 1):
            base = ((2, -1, -sign), (-1, 1, -1), (-sign, -1, 3))

            def edge(a, b):
                if a == b:
                    return unit
                if b == (a+1) % 3:
                    return links[a]
                return transpose(links[b])

            def traced_error(a, b):
                diff = sub(mul(edge(a, b), frames[b]), frames[a])
                return -F(base[a][b], 2)*sum(x*x for row in diff for x in row)

            h0 = matrix(9, lambda j, k: base[j//3][k//3]*unit[j%3][k%3])
            h = matrix(9, lambda j, k: base[j//3][k//3]*edge(j//3, k//3)[j%3][k%3])
            E = sub(mul(h, Q), mul(Q, h0))
            W = matrix(3, traced_error)
            commutator = sub(mul(base, u), mul(u, base))
            lhs = color(mul(transpose(Q), E))
            check("color", lhs == add(scale(F(1, 2), commutator), W))
            check("color", lhs != W)
            for z in (-7, 6):
                R = inverse(sub(scale(z, identity(9)), h))
                R0 = inverse(sub(scale(z, identity(9)), h0))
                r = inverse(sub(scale(z, identity(3)), base))
                check("resolvent", sub(mul(R, Q), mul(Q, R0)) == mul(R, E, R0))
                check("resolvent", mul(r, commutator, r) == sub(mul(r, u), mul(u, r)))
                whole = color(mul(transpose(Q), R, Q))
                symmetric = scale(F(1, 2), add(mul(u, r), mul(r, u)))
                remainder = color(mul(R0, transpose(E), R, E, R0))
                check("resolvent", whole == add(symmetric, mul(r, W, r), remainder))
                check("resolvent", whole != symmetric)


def quartet_tests():
    # The row norm here is that of a diagonal plus a cyclic off-diagonal.
    grid = (F(0), F(1, 91), F(1, 5), F(1, 2), F(13, 15), F(1))
    for values in combinations_with_replacement(grid, 5):
        coefficients = [F(1)]
        for v in values:
            coefficients = [a*v+b*(1-v) for a, b in
                            zip(coefficients+[0], [0]+coefficients)]
        for diagonal, off in [(F(1), F(1, 3)), (F(3), F(-1, 5)),
                              (F(7, 4), F(1, 13)), (F(2), F(0))]:
            norm_bound = abs(diagonal)+abs(off)
            functional = F(0)
            for v in values:
                for k in range(4):
                    a = diagonal*(4-k)/4
                    row = 2*a-v*(a*a+off*off)
                    check("row", row <= 2*norm_bound and v*row <= 1)
                    functional += row
            for j in range(len(values)):
                lower = coefficients[j]*(functional/4-len(values)-2*j*norm_bound)
                check("quartet", (j+1)*coefficients[j+1] >= lower)
        if all(values):
            check("free", coefficients[1]/coefficients[0] == sum(1/v-1 for v in values))


def cutoff():
    for i in range(1, 51):
        q = F(1, 2**i)
        for j in range(0, 10):
            density = F(j, 80)**4
            L = 1/(8*max(q, F(j, 80)))
            check("scale", L**-2 + density*L**2 <= 65*(q*q + F(j, 80)**2))
            check("scale", 4*L <= 1/(2*q))
        for p in range(3, 16):
            exponent = F(p, 2*p+1)
            check("scale", 1-exponent/p == 2*exponent)
    # Pair opposite jumps before estimating the cutoff error.
    for t, k, g, dg in product(range(1, 6), repeat=4):
        L = F(10*t)
        f0 = F(g)/L**2
        delta = F(k*dg)/L**3
        slope, remainder = F(k)/L, F(k*k)/L**2
        tested = (slope+remainder)*(f0+delta)+(-slope+remainder)*(f0-delta)
        check("cutoff", tested == 2*remainder*f0 + 2*slope*delta)


if __name__ == "__main__":
    resolvents()
    quartet_tests()
    cutoff()
    print(checks)
    print(sum(checks.values()), "exact variational checks passed")
