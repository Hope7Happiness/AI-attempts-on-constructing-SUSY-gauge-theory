"""Exact replay for checkerboard mass scans and the prescribed-root dimer."""
from fractions import Fraction as F
from math import prod


def pfaffian(rows):
    """Alternating Gaussian elimination over the rationals."""
    mat = [list(map(F, row)) for row in rows]
    size = len(mat)
    assert not size % 2
    assert all(mat[i][j] == -mat[j][i] for i in range(size) for j in range(size))
    pf = F(1)
    for k in range(0, size, 2):
        j = next((j for j in range(k + 1, size) if mat[k][j]), None)
        if j is None:
            return F(0)
        if j != k + 1:
            mat[k + 1], mat[j] = mat[j], mat[k + 1]
            for row in mat:
                row[k + 1], row[j] = row[j], row[k + 1]
            pf = -pf
        pivot = mat[k][k + 1]
        pf *= pivot
        for i in range(k + 2, size):
            for j in range(i + 1, size):
                mat[i][j] -= (mat[k][i] * mat[k + 1][j]
                              - mat[k][j] * mat[k + 1][i]) / pivot
                mat[j][i] = -mat[i][j]
    return pf


def dimer_pf(ti, tj, a, b, label):
    # Matrix of T-K on six coordinates per endpoint.
    block = [[F(0) for _ in range(12)] for _ in range(12)]
    for i in range(6):
        block[i][i] = ti
        block[6 + i][6 + i] = tj
        block[i][6 + i] = -1
    if label:
        companion = [[0, 0, b], [1, 0, -a], [0, 1, 0]]
        for offset in (0, 3):
            for i in range(3):
                for j in range(3):
                    block[6 + offset + i][offset + j] = -companion[i][j]
    # C D, with the two Majorana copies grouped. Pf(C)=(-1)^(12*11/2)=1.
    mat = [[0] * 24 for _ in range(24)]
    for i in range(12):
        for j in range(12):
            mat[i][12 + j] = block[j][i]
            mat[12 + j][i] = -block[j][i]
    return pfaffian(mat)


def interpolation_sum(xs):
    return sum(1 / prod(abs(x - y) for y in xs if x != y) for x in xs)


def check_interpolation():
    # Lobatto nodes for degrees 1 through 3 are all rational.
    for k, fractions in enumerate(([0, 1], [0, F(1, 2), 1],
                                   [0, F(1, 4), F(3, 4), 1]), start=1):
        for length in (F(1, 7), F(1), F(9, 2)):
            xs = [length * F(r) for r in fractions]
            expected = F(2 ** (2 * k - 1), 1) / length ** k
            assert interpolation_sum(xs) == expected
            # Insert two gaps into the support of cumulative sublevel length.
            expanded = [x + (x > length / 5) + (x > 2 * length / 3) for x in xs]
            assert interpolation_sum(expanded) < expected
    print("PASS interpolation constants and quantile separation in 9 rational cases")


def check_dimer():
    pf_tests = 0
    a = F(1, 100)
    for t0 in (F(4) - F(1, 2592), F(4), F(4) + F(1, 5184)):
        b = 2 * a * t0 ** 2 / 3
        assert a + b < 1
        for label in (0, 1):
            def h(z):
                return z ** 3 + label * (a * z - b)

            for ti, tj in ((F(-2), F(3)), (F(0), F(0)), (t0, t0), (1+t0, t0)):
                observed = dimer_pf(ti, tj, a, b, label)
                assert observed == h(ti * tj) ** 2
                assert dimer_pf(-ti, -tj, a, b, label) == observed
                pf_tests += 2

            # The site source is degree at most six. This derivative rule is exact.
            weights = (-1, 9, -45, 0, 45, -9, 1)
            derivative = sum(weight * dimer_pf(t0 + j, t0, a, b, label)
                             for j, weight in zip(range(-3, 4), weights)) / 60
            pf_tests += len(weights)
            score = derivative / h(t0 * t0) ** 2
            assert score == 2 * t0 * (3 * t0 ** 4 + label * a) / h(t0 * t0)
            assert score == 6 / t0
        for volume in (2, 6, 8):
            for t in (t0 - F(1, 100), t0, t0 + F(1, 100)):
                p0 = t ** 6
                p1 = t ** 6 + a*t*t - b
                p0p = 6*t**5
                p1p = p0p + 2*a*t
                z = (p0**volume + p1**volume) / 2
                e_score = (p0p*p0**(volume-1) + p1p*p1**(volume-1)) / 2
                e_s = 4*a*p1**volume
                e_s_score = 4*a*p1p*p1**(volume-1)
                numerator = z*e_s_score - e_s*e_score
                exact = (2*a * (p0*p1)**(volume-1) * t**5 * (-4*a*t*t + 6*b))
                assert z > 0 and numerator == exact
                assert (numerator == 0) == (t == t0)
                assert 12*(volume-1) + 7 == 12*volume - 5
                assert 2*a*(-4*a) == -(16*a*a)/2
    print(f"PASS {pf_tests} direct 24x24 Pfaffians, local source scores and 27 signed numerators")


if __name__ == "__main__":
    check_interpolation()
    check_dimer()
