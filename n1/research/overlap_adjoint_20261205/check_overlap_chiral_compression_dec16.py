"""Exact real quaternionic-scalar tests. Each coordinate carries two spins."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    return [[sum(s*t for s, t in zip(x, y)) for y in transpose(b)] for x in a]


def sub(a, b):
    return [[s-t for s, t in zip(x, y)] for x, y in zip(a, b)]


def square_norm(a):
    return sum(v*v for row in a for v in row)


def circle(a):
    assert mul(transpose(a), a) == [[(v+a[j][i])/2 for j, v in enumerate(row)]
                                    for i, row in enumerate(a)]


def fixture(seed, rank):
    o = [[F(i == j) for j in range(4)] for i in range(4)]
    for k, (i, j) in enumerate([(0, 1), (2, 3), (0, 2), (1, 3), (1, 2), (0, 3)]):
        t = F(seed + k, 7 + 2*k)
        c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        o[i], o[j] = ([c*x-s*y for x, y in zip(o[i], o[j])],
                      [s*x+c*y for x, y in zip(o[i], o[j])])
    h = mul([[v if j < rank else -v for j, v in enumerate(row)] for row in o],
            transpose(o))
    return [[((i == j) + (1 if i < 2 else -1)*v)/2 for j, v in enumerate(row)]
            for i, row in enumerate(h)]


def step(a, k):
    d = a[k][k]
    assert 0 < d <= 1
    s = [[v-a[i][k]*a[k][j]/d for j, v in enumerate(row) if j != k]
         for i, row in enumerate(a) if i != k]
    circle(s)
    return s, d


def shrink(a):
    circle(a)
    b, d = step(a, 0)
    s, e = step(b, 2)
    b2, e2 = step(a, 3)
    s2, d2 = step(b2, 0)
    assert s2 == s and d*e == d2*e2 == a[0][0]*a[3][3]-a[0][3]*a[3][0]
    return s, d*e


def main():
    models = []
    for seed, rank in product(range(1, 11), (1, 2, 3)):
        a = fixture(seed, rank)
        s, rho = shrink(a)
        models.append((rank, a, s, rho))
    comparisons = 0
    for (r, a, s, rho), (q, b, t, mu) in combinations_with_replacement(models, 2):
        x, y = sub(a, b), sub(s, t)
        # Both squared Hilbert-Schmidt norms double under spin replication.
        assert rho*mu*square_norm(y)**2 <= square_norm(x)**2
        if r != q:
            # Mismatched ranks give operator distance one on both sides.
            assert rho*mu <= 1
        elif r == 2:
            # Squared singular values of x: l,l,m,m before spin doubling.
            total = square_norm(x)/2
            disc = square_norm(mul(transpose(x), x))-total**2
            assert disc >= 0
            target = rho*mu*(square_norm(y)/2)**2
            residual = 4*target-total**2-disc
            assert residual <= 0 or residual**2 <= 4*total**2*disc
        else:
            assert not square_norm(y)
        comparisons += 1
    for size, inverse_angle in product(range(2, 18), (3, 7, 11, 101)):
        c = F(inverse_angle**2-1, inverse_angle**2+1)
        d = F(1, size**2)
        ratio_sq = (1-c*c)/(1-(1-d+d*c)**2)
        assert d*ratio_sq == (1+c)/(2-d*(1-c)) <= 1
    print(f"PASS: {len(models)} double-pivot fixtures, {comparisons} "
          "norm comparisons in both norms, 64 sharpness checks")


if __name__ == "__main__":
    main()
