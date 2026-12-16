"""Exact checks of mixed line weights and dyadic differences, issue 305."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def line_weights():
    for a, b, c, d in product(range(-2, 3), repeat=4):
        norm = a*a+b*b+c*c+d*d
        # Quaternion as complex 2x2. Tuples store real and imaginary parts.
        mat = [(a, b), (c, d), (-c, d), (a, -b)]
        test('half trace', sum(x*x+y*y for x, y in mat) == 2*norm)
        det = (a*a+b*b)-(-c*c-d*d)
        test('determinant', det == norm)
    for a, b, c, d in product(range(1, 5), repeat=4):
        p = [F(a, a+b), F(b, a+b)]
        q = [F(c, c+d), F(d, c+d)]
        full = sum(x*y for x, y in product(p, q))
        test('two lines', full == 1 and sum(x*y for x, y in zip(p, q)) > 0)
    for h, l in product(range(5), repeat=2):
        test('one each', (1-h == 1-l >= 0) == ((h, l) in ((0, 0), (1, 1))))


def fourier():
    coeff = Counter()
    for i, j in product(range(4), repeat=2):
        coeff[i-j] += (-1)**(i+j)*comb(3, i)*comb(3, j)
    test('cosines', [coeff[0]]+[2*coeff[k] for k in range(1, 4)] ==
         [20, -30, 12, -2])
    test('conjugate', all(coeff[-k] == coeff[k] for k in coeff))
    test('diagonal', sum(coeff.values()) == 0)
    # Exact pair of integers for a Gaussian integer.
    def mul(u, v):
        a, b = u
        c, d = v
        return a*c-b*d, a*d+b*c

    def sub(u, v):
        return u[0]-v[0], u[1]-v[1]

    def sq(u):
        return u[0]**2+u[1]**2

    columns = [(1, 0), (-1, 0), (0, -1), (0, 1)]
    for seed in range(1, 50):
        total = direct = 0
        for i, j in product(range(4), repeat=2):
            a, b = columns[i], columns[j]
            v = ((i-j)*seed+1, j-seed)
            z = v
            for _ in range(3):
                z = sub(mul(a, z), mul(z, b))
            test('ad cubed', sq(z) == sq(v)*sq(sub(a, b))**3)
            total += sq(z)
            direct += sq(v)*sq(sub(a, b))**3
        test('matrix', total == direct)


def levels():
    for N in (32, 96, 288, 864, 2592, 7776, 23328):
        J = (N//2).bit_length()-1
        for a in range(1, N//2+1):
            j = (N//(2*a)).bit_length()-1
            test('mesh', 0 <= j <= J and N < 4*a*2**j <= 2*N)
        for r in range(J+1):
            low = sum((1+i)**2*4**i for i in range(r+1))
            high = sum(F((1+i)**2, 16**i) for i in range(r+1, J+1))
            test('lower sum', low <= F(4, 3)*(1+r)**2*4**r)
            test('upper sum', high <= F((1+r)**2, 16**r))


if __name__ == '__main__':
    line_weights()
    fourier()
    levels()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
