"""Rational and Gaussian-integer checks of the quadratic Wilson clover formulas."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm

counts = Counter()


def check(tag, ok):
    assert ok, tag
    counts[tag] += 1


def mul(x, y):
    a, b, c, d = x
    z, u, v, w = y
    return (a*z-b*u-c*v-d*w, a*u+b*z+c*w-d*v,
            a*v-b*w+c*z+d*u, a*w+b*v-c*u+d*z)


def conj(x):
    return (x[0], -x[1], -x[2], -x[3])


def endpoints():
    # U(s) = exp(s T_j) U or U exp(s T_j); similarly at V.
    basis = [tuple(F(j == k) for j in range(4)) for k in range(4)]
    units = basis + [tuple(F(i, 2) for i in row)
                     for row in product((-1, 1), repeat=4)]
    for U, V in product(units, repeat=2):
        for right in (False, True):
            def loop(U, V):
                return mul(conj(U), V) if right else mul(V, conj(U))

            def act(U, T):
                return mul(U, T) if right else mul(T, U)

            q = loop(U, V)
            check("unit", mul(q, conj(q)) == basis[0])
            for use_v in (False, True):
                for beta in (4, 11, 137):
                    remainder = F(0)
                    full = F(0)
                    for j in range(1, 4):
                        T = tuple(i/2 for i in basis[j])
                        if use_v:
                            first = loop(U, act(V, T))[0]
                            second = loop(U, act(act(V, T), T))[0]
                        else:
                            first = loop(act(U, T), V)[0]
                            second = loop(act(act(U, T), T), V)[0]
                        check("first", first == (-1 if use_v else 1)*q[j]/2)
                        check("second", second == -q[0]/4)
                        # Divide the twice differentiated kernel by 4 beta k_beta.
                        term = (second+beta*first**2)/4
                        check("endpoint", term + q[0]/16 == beta*q[j]**2/16)
                        full += term
                        remainder += beta*q[j]**2/16-term
                    check("contact", remainder == 3*q[0]/16)
                    check("color", full+remainder == beta*(1-q[0]**2)/16)


def transpose(a):
    return [list(x) for x in zip(*a)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in transpose(b)] for row in a]


def direct_sum():
    # Exact row/direct sum/column for noncommuting 2x2 factors.
    for n in range(1, 12):
        for r in range(1, 13):
            blocks = [[[i+1, i-r], [r+i*i, 2-r]] for i in range(n)]
            diag = [[blocks[i//2][i % 2][j % 2] if i//2 == j//2 else 0
                     for j in range(2*n)] for i in range(2*n)]
            d = [[[0, r-i], [i-r, 0]] for i in range(n)]
            f = [[[i+1, 0], [0, i-2]] for i in range(n)]
            for left, right in product((d, f), repeat=2):
                x = [[(-1)**i*(i+1)*z for i, a in enumerate(left) for z in a[k]]
                     for k in range(2)]
                y = [[(i+1)*z for z in row] for i, a in enumerate(right) for row in a]
                z = mm(mm(x, diag), y)
                pieces = [mm(mm(a, b), c) for a, b, c
                          in zip(left, blocks, right, strict=True)]
                for i, j in product(range(2), repeat=2):
                    check("blocks", z[i][j] == sum((-1)**k*(k+1)**2*p[i][j]
                                                   for k, p in enumerate(pieces)))
                if left == d:
                    gram = mm(x, transpose(x))
                    scalar = sum((i+1)**2*(r-i)**2 for i in range(n))
                    check("gram", gram == [[scalar, 0], [0, scalar]])
    for N in range(3, 360):
        check("direct cost", N**3 <= 2**(2*N))


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def times(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def star(a):
    return a[0], -a[1]


def scale(a, b):
    return a[0]*b, a[1]*b


def total(xs):
    ans = (0, 0)
    for x in xs:
        ans = add(ans, x)
    return ans


def gram(u, v):
    return total(times(a, star(b)) for a, b in zip(u, v, strict=True))


def fourier():
    # The four clover paths, independently accumulated at their signed link origins.
    zero = (0, 0)
    one = (1, 0)
    roots = [one, (0, 1), (-1, 0), (0, -1)]
    planes = list(combinations(range(4), 2))
    for N in (2, 4):
        common = lcm(*range(1, 17))
        values = [[zero]*6 for _ in range(6)]
        for p in product(range(N), repeat=4):
            z = [roots[i*(4//N)] for i in p]
            delta = [add(a, (-1, 0)) for a in z]
            den = gram(delta, delta)[0]
            if not den:
                continue
            curl, dressed = [], []
            for mu, nu in planes:
                row = [zero]*4
                row[mu], row[nu] = scale(delta[nu], -1), delta[mu]
                curl.append(row)
                weight = times(add(one, star(z[mu])), add(one, star(z[nu])))
                q = [times(weight, a) for a in row]
                dressed.append(q)
                check("symbol", gram(q, q) ==
                      ((2+2*z[mu][0])*(2+2*z[nu][0])*
                       (4-2*z[mu][0]-2*z[nu][0]), 0))
                route = [(mu, 1), (nu, 1), (mu, -1), (nu, -1)]
                observed = [zero]*4
                for j in range(4):
                    phase = one
                    for axis, direction in route[j:]+route[:j]:
                        if direction == -1:
                            phase = times(phase, star(z[axis]))
                        observed[axis] = add(observed[axis], scale(phase, direction))
                        if direction == 1:
                            phase = times(phase, z[axis])
                    check("closed", phase == one)
                check("corners", q == observed)
            P = [[gram(x, y) for y in curl] for x in curl]
            check("rank", sum(P[i][i][0] for i in range(6)) == 3*den)
            for i, j in product(range(6), repeat=2):
                check("projection", gram(P[i], P[j]) == scale(P[i][j], den))
                val = gram(dressed[i], dressed[j])
                values[i][j] = add(values[i][j], scale(val, common//den))
                check("row norm", gram(dressed[i], dressed[i])[0] <= 16*den)
        for i, j in product(range(6), repeat=2):
            if i != j:
                check("reflection", values[i][j] == zero)
            else:
                check("axes", values[i][j] == values[0][0])
                expected = F(3*values[i][j][0], 16*common*N**4)
                check("color average", (expected == 0 if N == 2 else 0 < expected < 3))


if __name__ == "__main__":
    endpoints()
    direct_sum()
    fourier()
    print("Wilson quadratic clover checks", dict(counts))
    print("PASS", sum(counts.values()), "exact checks")
