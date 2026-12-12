"""Exact finite checks for the pure rectangular transfer calculation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial, prod

checks = Counter()


def ok(key, condition):
    assert condition, key
    checks[key] += 1


def paths(d):
    cuts = sorted({F(j, i) for i in range(1, d//2+2) for j in range(i+1)})
    ranges = list(zip(cuts, cuts[1:]))
    for (a, aa), (b, bb) in product(ranges, repeat=2):
        x = [0]*3
        edges = []
        history = []
        for j in range(d):
            current, nxt = min(j, d-j), min(j+1, d-j-1)
            edges.append((tuple(x), 0, 1))
            x[0] += 1
            target = [x[0], int(a*nxt), int(b*nxt)]
            for i in ((1, 2) if current <= nxt else (2, 1)):
                step = target[i]-x[i]
                if not step:
                    continue
                assert abs(step) == 1
                edges.append((tuple(x), i, step))
                x[i] += step
                if history and history[-1] == (i, -step):
                    history.pop()
                else:
                    history.append((i, step))
        ok('endpoints', x == [d, 0, 0])
        ok('transverse retrace', not history)
        yield (aa-a)*(bb-b), edges


def positive(x, i, sign):
    return tuple(t-int(j == i and sign == -1) for j, t in enumerate(x)), i


def path_test():
    for d in range(1, 19):
        prob = Counter()
        total = 0
        for w, sequence in paths(d):
            total += w
            touched = [positive(*e) for e in sequence]
            ok('simple', len(set(touched)) == len(sequence) <= 3*d)
            for x in touched:
                prob[x] += w
            ok('width-one strips', sum(i != 0 for _, i, _ in sequence) <= 2*d)
        ok('unit mass', total == 1)
        ok('congestion', sum(x*x for x in prob.values()) <= 40)
        ok('support', len(prob) <= 3*(d+1)**3)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def quat(a, b):
    return (a[0]*b[0]-dot(a[1:], b[1:]),) + tuple(
        a[0]*b[i+1]+b[0]*a[i+1]+a[1+(i+1)%3]*b[1+(i+2)%3]
        -a[1+(i+2)%3]*b[1+(i+1)%3] for i in range(3))


def product_and_tangent(x, delta):
    v, w = (1, 0, 0, 0), (0, 0, 0, 0)
    for a, b in zip(x, delta):
        v, w = quat(v, a), tuple(u+z for u, z in zip(quat(w, a), quat(v, b)))
    return v, w


def taylor():
    I = (1, 0, 0, 0)
    for d in range(1, 14):
        for p in (3, 17, 101, 769):
            u, v = F(p*p-1, p*p+1), F(2*p, p*p+1)
            x = [(u,)+(0,)*(j % 3)+(v,)+(0,)*(2-j % 3) for j in range(d)]
            y = [I]*d
            delta = [tuple(j-k for j, k in zip(a, b)) for a, b in zip(x, y)]
            X, gx = product_and_tangent(x, delta)
            Y, gy = product_and_tangent(y, delta)
            for a, b, c, e in zip(X, Y, gx, gy):
                ok('first remainder', abs(a-b-c) <= d*sum(dot(t, t) for t in delta))
                ok('quartic remainder', abs((a-b)**2-c*e) <= d**3*sum(dot(t, t)**2 for t in delta))


def determinant(a):
    z = [list(row) for row in a]
    result = 1
    for i in range(len(z)):
        if z[i][i] == 0:
            return 0
        result *= z[i][i]
        for j in range(i+1, len(z)):
            c = F(z[j][i], z[i][i])
            for k in range(i, len(z)):
                z[j][k] -= c*z[i][k]
    return result


def gram():
    # Three points. A Gaussian enclosure with the subtracted row error
    # bounds the exact 6 by 6 real symmetric Gram matrix from below.
    points = ((0, 0), (1, 0), (0, 1))
    for beta in (1, 2, 3, 5):
        errors = {}
        values = {}
        for n in range(3):
            u = F(beta*n, 2)
            values[n] = sum((-u)**j/factorial(j) for j in range(63))
            errors[n] = u**63/factorial(63)
        for g in permutations(((1, 1), (0, -1), (2, 1))):
            matrix = []
            for i in range(6):
                row = []
                error = F(0)
                for j in range(6):
                    x, y = points[i%3], points[j%3]
                    dx = tuple(a-b for a, b in zip(x, y))
                    r, s = dot(dx, g[i%3]), dot(dx, g[j%3])
                    coeff = ((1, s), (-r, F(dot(g[i%3], g[j%3]), beta)-r*s))[i//3][j//3]
                    row.append(coeff*values[dot(dx, dx)])
                    error += abs(coeff)*errors[dot(dx, dx)]
                row[i] -= error
                matrix.append(row)
            ok('mixed symmetry', all(matrix[i][j] == matrix[j][i] for i in range(6) for j in range(6)))
            for h in range(1, 7):
                ok('mixed Gram', determinant([r[:h] for r in matrix[:h]]) > 0)


def spectrum():
    # Nonnegative kernels with negative eigenvalues. Complete bipartite
    # pairs and the off-diagonal matrix on a clique have known spectra.
    for a, b, c in product(range(1, 6), repeat=3):
        v = [a, -a, b, -b, 2*c, -c, -c]
        m = lambda k: sum(abs(x)**k for x in v)
        for n in range(4, 26, 2):
            for p in (n-1, n+1):
                ok('odd trace', 0 <= sum(x**p for x in v))
                ok('odd comparison', m(p) <= 2*sum(x**p for x in v if x >= 0))
            ok('even interpolation', m(n)**2 <= m(n-1)*m(n+1))
    for B in (8, 12, 14, 16, 20, 32):
        for v in ((1, 1, 2), (2, 3, 5, 11), (1, 2, 3, 4, 5)):
            z = lambda n: sum(x**n for x in v)
            a = prod(F(z(n-2)*z(n+2), z(n)**2) for n in range(B, 2*B+1, 2))
            ok('telescoping', a == F(z(B-2)*z(2*B+2), z(B)*z(2*B)))
            ok('secants', a**B <= F(z(B//2)**2, z(B))**2)
            for n in range(B, 2*B+1, 2):
                for j in (n-1, n, n+1):
                    ok('local convexity', 1 <= F(z(j-1)*z(j+1), z(j)**2)
                       <= F(z(n-2)*z(n+2), z(n)**2))


if __name__ == '__main__':
    path_test()
    taylor()
    gram()
    spectrum()
    print('fan rectangles', dict(checks), 'total', sum(checks.values()))
