"""Small rational tests for pairs.md. No sampling of the gauge measure."""
from fractions import Fraction as F
from random import Random

rng = Random(241206)


def mat(n, m, f):
    return [[F(f(i, j)) for j in range(m)] for i in range(n)]


def minus(a, b):
    return [[x-y for x, y in zip(u, v)] for u, v in zip(a, b)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(u, v)) for v in zip(*b)] for u in a]


def comm(p, x):
    return minus(mul(p, x), mul(x, p))


def det(a):
    if not a:
        return F(1)
    return sum((-1)**j*x*det([v[:j]+v[j+1:] for v in a[1:]])
               for j, x in enumerate(a[0]) if x)


def inverse(a):
    v = det(a)
    assert v
    return mat(len(a), len(a), lambda i, j: (-1)**(i+j) *
               det([r[:i]+r[i+1:] for r in a[:j]+a[j+1:]])/v)


def spectral():
    # Each scalar represents a quaternion times the identity. Two copies
    # reproduce complex multiplicity. Kernels are paired at both ends.
    total = 0
    n = 6
    p = mat(n, n, lambda i, j: (-1)**(i//2) * (i == j))
    one = mat(n, n, lambda i, j: i == j)
    for a, b, c in [(0, 1, 2), (1, 0, 0), (F(3, 7), 0, 2), (0, 0, 0)]:
        d, k, z = (mat(n, n, lambda i, j: 0) for _ in range(3))
        for i, t in enumerate((a, b, c)):
            if t == 0:
                z[2*i][2*i] = z[2*i+1][2*i+1] = F(1)
                continue
            u = F(t*t, 1+t*t)
            d[2*i][2*i] = d[2*i+1][2*i+1] = u
            d[2*i][2*i+1], d[2*i+1][2*i] = u/t, -u/t
            k[2*i][2*i+1], k[2*i+1][2*i] = -F(1, t), F(1, t)
        for _ in range(5):
            v = [rng.randint(1, 3) for _ in range(n//2)]
            norm = sum(x*x for x in v)
            h = mat(n, n, lambda i, j: (i == j)-F(2*v[i//2]*v[j//2], norm)
                    if i % 2 == j % 2 else 0)
            d, k, z = (mul(mul(h, q), h) for q in (d, k, z))
            assert mul(d, k) == minus(minus(one, z), d)
            assert mul(k, d) == mul(d, k)
            lhs = mul(mul(d, comm(p, k)), d)
            rhs = minus(minus(mul(mul(z, p), d), mul(mul(d, p), z)), comm(p, d))
            assert lhs == rhs
            total += 1
    return total


def schur():
    total = 0
    for hp, hm, m in [(0,0,0), (0,0,1), (0,2,0), (2,0,0), (1,1,1), (2,0,1)]:
        n = hp+hm+m
        for _ in range(25):
            a = mat(n, n, lambda i, j: 0 if i >= hp+m and j >= hm+m
                    else rng.randint(-3, 3))
            r = mat(1, n, lambda i, j: rng.randint(-3, 3))
            c = mat(n, 1, lambda i, j: rng.randint(-3, 3))
            b = rng.randint(-3, 3)
            if not det(a):
                continue
            bigger = [row+x for row, x in zip(a, c)]+[r[0]+[F(b)]]
            correction = mul(mul(r, inverse(a)), c)[0][0] if n else 0
            assert det(bigger)**2 == det(a)**2*(b-correction)**2
            total += 1
    return total


def thresholds():
    t = F(1, 13)
    assert 2*t-13*t*t == t
    total = 0
    for k in (2, 4, 12, 228, 1024, 6*32**4):
        delta = F(1, 128*k)
        for i in range(16, 23):
            n = 32*3**i
            d = 12*n**4
            lost = 12*(k-2)*(1+n*delta/2)**4
            assert n*delta > 1
            assert 12*(k-2)+4*lost <= F(d, 8*26**2)
            for s in (2, 3):
                assert F(2*n, n//32+1)**2 * F(n**2, n**s) >= F(1, n**(s-2))
                total += 1
    return total


if __name__ == "__main__":
    print("Commutators, augmented minors, thresholds:", spectral(), schur(), thresholds())
