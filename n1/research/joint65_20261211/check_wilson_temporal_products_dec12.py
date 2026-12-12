"""Finite exact identities for signed temporal moments and current placements."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import prod, factorial, comb

cnt = Counter()


def test(name, condition):
    assert condition, name
    cnt[name] += 1


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def add(a, b, u=1):
    return tuple(tuple(x+u*y for x, y in zip(row, col)) for row, col in zip(a, b))


def adj(a):
    return tuple(zip(*a))


def diag(a):
    return tuple(tuple(x if i == j else 0 for j in range(len(a))) for i, x in enumerate(a))


def det(a):
    return sum((-1)**sum(i > j for i, j in combinations(p, 2))
               * prod(r[i] for r, i in zip(a, p)) for p in permutations(range(len(a))))


def tr(a):
    return sum(x[i] for i, x in enumerate(a))


def power(a, n):
    v = diag([1]*len(a))
    for _ in range(n):
        v = mul(v, a)
    return v


def bessel():
    # Multiply exp(b cos(theta)) by powers of (1-cos(theta)).
    # Fourier difference of orders l and l+2 divided by l+1 equals
    # the SU(2) convolution multiplier. Test after formal differentiation.
    def cosine(n, l):
        return F(comb(n, (n-l)//2), 2**n) if n >= abs(l) and not (n-l) % 2 else F(0)

    def coefficient(n, l):
        return (cosine(n, l)-cosine(n, l+2))/(l+1)

    for l in range(16):
        for n in range(38):
            j = (n-l)//2
            exact = (F(1, 2**n*factorial(j)*factorial(j+l+1))
                     if j >= 0 and n == l+2*j else 0)
            test('Bessel coefficients', coefficient(n, l)/factorial(n) == exact)
            for d in range(6):
                series = sum((-1)**i*comb(d, i)*coefficient(n+i, l) for i in range(d+1))
                def weighted(r):
                    return sum(F((-1)**i*comb(d, i)*comb(i, h), 2**i)
                               * cosine(n, r-i+2*h)
                               for i in range(d+1) for h in range(i+1))
                test('repeated deficit', series == (weighted(l)-weighted(l+2))/(l+1))
    for u in range(2, 44):
        for v in range(1, u):
            beta, nu, B = u*u-v*v, 2*u*v, u*u+v*v
            test('saddle', nu**2 <= 2*B*(B-beta) and nu**2+beta**2 == B**2)


def gaussians():
    # Compress the orthogonal complement of one direction.
    for k in range(1, 5):
        I = diag([1]*k)
        for rank in (0, 1):
            a = list(range(1, k+1))
            Q = tuple(tuple(F(rank*x*y, sum(z*z for z in a)) for x in a) for y in a)
            P = add(I, Q, -1)
            test('projection', mul(P, P) == P)
            for z in product((F(-2, 7), F(0), F(1, 9), F(1, 3)), repeat=k):
                Z = diag(z)
                d = det(add(I, Z, -1))
                f = det(add(I, mul(Q, diag([x/(1-x) for x in z]))))
                test('complement determinant', d*f == det(add(I, mul(P, Z), -1)))
    for n in (3, 4, 8, 16, 32):
        x = F(n**4-1, 2*n**4)
        # Independent even moments of three normals.
        m = lambda j: F(factorial(2*j), 2**j*factorial(j))
        for d in range(15):
            left = sum(comb(d, i)*comb(d-i, j)*m(i)*m(j)*m(d-i-j)
                       for i in range(d+1) for j in range(d-i+1))*(x/2)**d
            test('Gaussian deficit', left == x**d*prod(F(3, 2)+r for r in range(d)))


def words():
    c = ((0, 1), (0, 0))
    C = ((1, 0), (0, 1))
    D = ((0, 1), (-1, 0))
    kron = lambda a, b: tuple(tuple(a[i][j]*b[k][l] for j, l in product(range(2), repeat=2))
                               for i, k in product(range(2), repeat=2))
    a, b = kron(C, c), kron(D, C)
    test('contact', add(mul(a, adj(a)), mul(adj(a), a)) == diag([1]*4))
    test('coincident square', mul(a, a) == diag([0]*4))
    test('commutation', mul(a, b) == mul(b, a))
    for j in range(1, 9):
        H = ((2, j, 1, 0), (1, -1, 1, 2), (0, 3, 0, 1), (-2, 0, 0, 1))
        T = mul(adj(H), H)
        comm = add(mul(b, T), mul(T, b), -1)
        x, y = mul(a, T), mul(T, adj(a))
        test('annihilation placement',
             add(mul(b, x), mul(x, b)) == add(add(mul(b, x), mul(b, x)), mul(a, comm), -1))
        test('creation placement', add(mul(b, y), mul(y, b)) ==
             add(add(mul(y, b), mul(y, b)), mul(comm, adj(a))))
        X = add(mul(a, b), diag((1, 0, 2, -1)))
        for q in (2, 4, 6, 8, 10, 12):
            # rho is T^q before its scalar normalization
            M = mul(X, T)
            test('noncommuting Holder', tr(power(mul(adj(M), M), q//2))
                 <= tr(mul(power(T, q), power(mul(adj(X), X), q//2))))


def gaps():
    for n in range(6, 25):
        for d in range(3, n+1):
            for beta in (4, 5, 8, 10, 15, 48):
                cost = F(d, 2*n) if 2*n <= d*beta else F(1, n)
                test('cost', cost <= F(d-1, n))
                test('square', (F(2*n, d) if 2*n <= d*beta else beta)
                     <= 2*min(beta, F(n, d)))
        for k in range(2, min(n//3, 5)+1):
            cases = 0
            for cuts in combinations(range(3, n-2), k-1):
                g = tuple(y-x for x, y in zip((0,)+cuts, cuts+(n,)))
                if min(g) < 3:
                    continue
                cases += 1
                for shifts in product(range(3), repeat=k):
                    s = [2*x+v-u for x, u, v in zip(g, shifts, shifts[1:]+shifts[:1])]
                    test('cyclic payment', sum(s) == 2*n and all(v >= x for x, v in zip(g, s)))
            test('ordered count', cases == comb(n-3*k+k-1, k-1))
            test('contact union', n**k-n*cases*factorial(k-1) <= comb(k, 2)*5*n**(k-1))


if __name__ == '__main__':
    bessel()
    gaussians()
    words()
    gaps()
    print('Wilson temporal products', dict(cnt), 'total', sum(cnt.values()))
