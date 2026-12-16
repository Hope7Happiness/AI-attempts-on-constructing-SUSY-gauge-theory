"""Reproduce the algebra in overlap/README.md with the Python standard library."""

import itertools
import math
from fractions import Fraction as F


def extend(poly, slot, choices):
    """Multiply in one factor. The low variables form a bit mask."""
    out = {}
    for (mask, count), old in poly.items():
        for low, high, value in choices:
            key = mask | (low << slot), count + high
            out[key] = out.get(key, 0) + old * value
    return out


def evaluate(poly, strength):
    return sum(a * strength ** (m.bit_count() + c)
               for (m, c), a in poly.items())


def algebra():
    n = 0
    for vs in itertools.combinations_with_replacement(
            (F(0), F(1, 31), F(1, 4), F(1, 3), F(4, 5), F(1)), 4):
        for d, h in ((F(1, 8), F(1, 4)), (F(1, 4), F(1, 4)),
                     (F(1, 32), F(1, 2))):
            actual = inflated = {(0, 0): F(1)}
            a_list = []
            b_list = []
            for i, v in enumerate(vs):
                w = 1 - v
                a = d**4 * w**2 / ((v+h*h*w)*(v+2*h*h*w))
                b = d**4 * w**2 / (v + d*d*w)
                assert 0 <= v*a <= b <= d*d*w
                assert a <= d**4 / (2*h**4)
                assert a == (d**4 / h**2) * (
                    w/(v+h*h*w) - w/(v+2*h*h*w))
                choices = [(0, 0, v), (1, 0, b-v*a), (0, 1, v*a)]
                actual = extend(actual, i, choices)
                inflated = extend(inflated, i, choices + [(1, 1, (b-v*a)*a)])
                a_list.append(a)
                b_list.append(b)
            assert all(inflated[k] >= v for k, v in actual.items())
            for y in (F(1, 31), F(1, 8), F(1, 4)):
                full = math.prod(v+y*b for v, b in zip(vs, b_list))
                low = math.prod(v+y*(b-v*a) for v, a, b in zip(vs, a_list, b_list))
                high = math.prod(1+y*a for a in a_list)
                assert evaluate(actual, y) == full > 0
                assert evaluate(inflated, y) == low * high >= full
                keep = [y*b/(v+y*b) for v, b in zip(vs, b_list)]
                assert sum(keep) >= sum(y*a/(1+y*a) for a in a_list)
                assert sum(keep) >= y*sum(a_list) - y*y*sum(a*a for a in a_list)
                assert sum((m.bit_count()+c) * a * y**(m.bit_count()+c)
                           for (m, c), a in actual.items()) == full*sum(keep)
                # Union bound under the normalized inflated law.
                assert (low*high-full)/(low*high) <= y*sum(
                    k*a for k, a in zip(keep, a_list))
                # Equality in mass factors using sum and product of roots.
                for v, a in zip(vs, a_list):
                    w = 1-v
                    assert ((1+y*a)*(v+h*h*w)*(v+2*h*h*w)
                            == v*v+3*v*w*h*h+(2*h**4+y*d**4)*w*w)
                n += 1
    return n


def kron(x, y):
    return [[x[i//2][j//2]*y[i % 2][j % 2] for j in range(4)] for i in range(4)]


i2 = [[1, 0], [0, 1]]
sx = [[0, 1], [1, 0]]
sy = [[0, -1j], [1j, 0]]
sz = [[1, 0], [0, -1]]
gammas = [kron(sx, p) for p in (sx, sy, sz)] + [kron(sy, i2)]
perms = [(p, (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)))
         for p in itertools.permutations(range(4))]


def determinant(a):
    return sum(sign * math.prod(a[i][p[i]] for i in range(4))
               for p, sign in perms)


def block(p):
    """One complete spin block at charged or neutral thermal momentum."""
    scalar = 3-sum(math.cos(x) for x in p)
    s = [math.sin(x) for x in p]
    radius = math.sqrt(scalar**2 + sum(x*x for x in s))
    mat = [[((i == j)*(1+scalar/radius)
             + 1j*sum(t*gamma[i][j] for t, gamma in zip(s, gammas))/radius)/2
            for j in range(4)] for i in range(4)]
    v = (1 + scalar/radius)/2
    for i in range(4):
        for j in range(4):
            actual = sum(mat[k][i].conjugate()*mat[k][j] for k in range(4))
            assert abs(actual - (i == j)*v) < 1e-13
    return mat, v


def flat_boxes():
    blocks = boxes = 0
    worst = 0.0
    for N in (2, 4):
        for phase in (0, math.pi/2, math.pi):
            matrices = []
            for n in itertools.product(range(N), repeat=4):
                for color in (-1, 0, 1):
                    p = [2*math.pi*j/N for j in n]
                    p[-1] += (math.pi + color*phase)/N
                    matrices.append(block(p))
            assert len(matrices) == 3 * N**4
            blocks += len(matrices)
            vs = [v for _, v in matrices]
            assert vs.count(0) == (2 if phase == math.pi else 0)

            def log_pf(m2):
                # det D_m on every spin block, positive Majorana orientation.
                m = math.sqrt(m2)
                terms = []
                for mat, _ in matrices:
                    M = [[m*(i == j)+(1-m)*mat[i][j]
                          for j in range(4)] for i in range(4)]
                    det = determinant(M)
                    assert det.real > 0 and abs(det.imag) < 1e-12
                    terms.append(math.log(det.real)/2)
                return math.fsum(terms)

            d, h = 1/N, 0.55
            for y in (0.047, 0.25):
                root = math.sqrt(h**4 - 4*y*d**4)
                log_H = (log_pf((3*h*h+root)/2) + log_pf((3*h*h-root)/2)
                         - log_pf(h*h) - log_pf(2*h*h))
                log_P = (log_pf(d*d*(1+math.sqrt(1-4*y))/2)
                         + log_pf(d*d*(1-math.sqrt(1-4*y))/2) - log_pf(d*d))
                direct_H = math.fsum(math.log1p(y*d**4*(1-v)**2 /
                                    ((v+h*h*(1-v))*(v+2*h*h*(1-v)))) for v in vs)
                direct_P = math.fsum(math.log(v+y*d**4*(1-v)**2 /
                                    (v+d*d*(1-v))) for v in vs)
                worst = max(worst, abs(log_H-direct_H), abs(log_P-direct_P))
            boxes += 1
    assert worst < 1e-10
    return boxes, blocks, worst


if __name__ == "__main__":
    print("Exact spectral cases:", algebra())
    print("Thermal boxes, spin blocks, max log error:", flat_boxes())
