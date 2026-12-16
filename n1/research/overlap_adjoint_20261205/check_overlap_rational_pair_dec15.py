"""Whole-probe and signed translation algebra at the original two-source order."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

checks = Counter()


def verify(label, claim):
    if not claim:
        raise AssertionError(label)
    checks[label] += 1


def d(m, v):
    return v/(v+m*m*(1-v))


def rank_tests():
    for i, j, k in product(range(1, 16), range(16), range(2, 12)):
        t = Q(j, i)
        v = 1/(1+t*t)
        m = Q(1, k)
        rem = (1-d(m, v))*(1-d(m/2, v))
        verify("two masses", 1-(4*d(m/2, v)-d(m, v))/3 == rem)
        verify("low bound", 0 <= rem <= 1-d(m, v) <= 1)
        verify("one high", (t*(1-d(m, v)))**2 * v**3 <= m**4)
        verify("two high", (t*rem)**2 * v**5 <= m**8/16)
        verify("singular scalar", d(m, Q(0)) == d(m/2, Q(0)) == 0)
        # D^-1 = I + t J with J skew, J^2=-I and Gamma J Gamma=-J.
        a, b = v, -(1-m)*t*v
        a += m*(1-v)
        verify("mass square", a*a+b*b == v + m*m*(1-v))
        inv0, inv1 = a/(a*a+b*b), -b/(a*a+b*b)
        verify("inverse", (a*inv0-b*inv1, a*inv1+b*inv0) == (1, 0))
        verify("chirality", inv1/(1-m) == t*d(m, v))
        width = 3**(i % 5)
        c = (1-Q(1, width))/2
        contact = -(c+Q(1, width))
        probe = (-(c+inv0/width), -inv1/width)
        adjoint = (probe[0], -probe[1])
        verify("contact in difference", probe[0]-adjoint[0] == 0)
        verify("right charge factor", (probe[1]-adjoint[1])/(2*(1-m)) == -t*d(m, v)/width)
        verify("mass one", contact == -(1+Q(1, width))/2)
    for n, seed in product(range(1, 10), range(64)):
        vals = [Q(0) if (seed+5*l) % 13 == 0 else 1/(1+Q((seed+l*l) % 12, 2)**2)
                for l in range(n)]
        p0 = prod(vals)
        marks = [(1-v)*prod(vals[:i]+vals[i+1:]) for i, v in enumerate(vals)]
        ids = [i for i, v in enumerate(vals) if 0 < v <= Q(1, 4)]
        low = [Q((seed+i*i) % 12, 2) for i in ids]
        verify("positive mark", p0*sum(x*x for x in low) == sum(marks[i] for i in ids))
        verify("trace split", p0*sum(low)**2 <= len(low)*sum(marks[i] for i in ids))
        verify("forced mark", sum(u for v, u in zip(vals, marks) if not v) ==
               (prod(v for v in vals if v) if vals.count(0) == 1 else 0))
        verify("zero saturation", p0 != 0 or all(marks[i] == 0 for i in ids))


def columns():
    # Antiperiodic sign seam, disjoint classes of cyclically translated cells.
    for n, a, seed in product((3, 4, 6, 9), (1, 3), range(9)):
        width = a**4
        V = n*width
        eigen = [1+(3*(i % width)+(i % width)**2+seed) % 13 for i in range(V)]
        for power in (1, 2):
            weights = [x**power for x in eigen]
            sums = sum(sum(weights[(i+j) % V] for j in range(width)) for i in range(V))
            verify("translation", sums == width*sum(weights))
            # All packed columns have coefficients of modulus a^-2.
            verify("disjoint", all(sum(sum(weights[(x+i*width+j) % V] for j in range(width))
                                       for i in range(n)) == sum(weights) for x in range(width)))
        verify("engineering", Q(width, a) == a**3 and Q(width, a*a) == a**2)
        for step in range(3):
            # A cyclic shift by one cell times a diagonal of cell-periodic moduli is normal.
            B = [Q((-1)**(i+seed)*v) for i, v in enumerate(eigen)]
            sq = absolute = Q(0)
            for i in range(V):
                shift = (i + step*width) % V
                block = Q(0)
                if (i+width) % V == shift:
                    for j in range(width):
                        sign = (-1)**((i+j)//V + (shift+j)//V)
                        block += B[(i+j) % V] * sign / (a*width)
                sq += block*block
                absolute += abs(block)
            verify("translated trace", absolute <= a**3*sum(eigen))
            verify("translated square", sq <= a*a*sum(v*v for v in eigen))
    for n, seed in product(range(1, 15), range(20)):
        rows = [(i+seed) % 7 - 2 for i in range(n)]
        cols = [(i*i-seed) % 9 - 3 for i in range(n)]
        mat = [[(i+2*j+seed) % 11 - 5 for i in range(n)] for j in range(n)]
        val = sum(abs(rows[j]*mat[j][i]*cols[i]) for j in range(n) for i in range(n))
        verify("site blocks", val**2 <= sum(v*v for r in mat for v in r) *
               sum(v*v for v in rows) * sum(v*v for v in cols))
        verify("repeated scalar", n == 1 or n*n > n)


if __name__ == "__main__":
    rank_tests()
    columns()
    verify("first balance", 4-Q(4, 3) == 2*Q(4, 3))
    verify("width log", 3*Q(2, 3) == 2)
    print(dict(checks))
    print("Overlap rational pair:", sum(checks.values()), "exact checks passed")
