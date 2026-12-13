"""Exact Gaussian-integer compression and scalar Majorana checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


counts = Counter()


def check(label, test):
    if not test:
        raise ArithmeticError(label)
    counts[label] += 1


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, b*c+a*d


def dot(x, y):
    pairs = [mul(v, w) for v, w in zip(x, y, strict=True)]
    return tuple(map(sum, zip(*pairs)))


def tr(a):
    return list(zip(*a))


def adj(a):
    return [[(x, -y) for x, y in r] for r in tr(a)]


def mm(a, b):
    return [[dot(r, s) for s in tr(b)] for r in a]


def square(z):
    return z[0]**2+z[1]**2


def hs(a):
    return sum(square(z) for row in a for z in row)


def diff(z, w):
    return z[0]-w[0], z[1]-w[1]


def ident(n, scale):
    return [[(scale*(i == j), 0) for j in range(n)] for i in range(n)]


def unit(n, seed):
    # Unitary after division by five. The two columns include phases.
    h = ident(n, 5)
    for i in range(0, n-1, 2):
        h[i][i] = h[i+1][i+1] = (3, 0)
        h[i][i+1] = h[i+1][i] = (0, 4)
    a = [h[(i+seed) % n] for i in range(n)]
    check("unitarity", mm(a, adj(a)) == ident(n, 25))
    return a


different = 0
for n, k, seed in product((3, 4, 6), (1, 3, 5, 8), range(11)):
    u, h = unit(n, 1+seed), unit(k, 2*seed)
    sigma = [(i*7+seed*i*i+3*seed) % 9 if i < k else 0 for i in range(n)]
    s = [[(sigma[i]*(i == j), 0) for j in range(k)] for i in range(n)]
    t = mm(mm(u, s), adj(h))                   # 25 times the substitution
    y = [[((7*i+5*j+seed) % 11-5, (seed*i+3*j*i+4) % 9-4)
          for j in range(n)] for i in range(n)]
    g = mm(mm(tr(u), y), u)                   # 25 times the rotated matrix
    z = mm(mm(tr(t), y), t)                   # 625 times the compression
    different += (z != mm(mm(adj(t), y), t))
    check("rotated", hs(g) == 25**2*hs(y))
    lhs = sum(sigma[i]**2*sigma[j]**2*square(g[i][j])
              for i, j in product(range(n), repeat=2))
    check("rectangle", hs(z) == 25**2*lhs)
    skew = [[diff(x, w) for x, w in zip(a, b)]
            for a, b in zip(z, tr(z))]
    check("two orders", 2*sum(square(skew[i][j]) for i in range(k)
                               for j in range(i+1, k)) == hs(skew))
    check("antisymmetry", hs(skew) <= 4*hs(z))
    rows = [sum(map(square, r)) for r in g+tr(g)]
    cost = sum(v**4*b for v, b in zip(sigma+sigma, rows))
    check("arithmetic", 2*lhs <= cost)
    for tau in range(10):
        excess = sum(max(v**4-tau**4, 0) for v in sigma)
        check("threshold", cost <= 2*(tau**4*hs(g)+excess*max(rows)))
    check("pair case", sum(v**4 for v in sigma)**2 >= sum(v**8 for v in sigma))
check("not adjoint", different > 80)

# Factor C on the left of the doubled quadratic. Test both inverse
# orders for scalar D, including a zero block, then both readouts.
for v, den in product((0, F(1, 5), 1), range(2, 90)):
    m = F(1, den)
    d = m+(1-m)*v
    x, y, z = (1-m)/d, m/d, (m*m/d-1)/(1-m)
    a = [[v+m, m], [m, m-1]]
    b = [[x, y], [y, z]]
    for p, r in ((a, b), (b, a)):
        check("inverse", [[sum(v*w for v, w in zip(i, j)) for j in tr(r)]
                          for i in p] == [[1, 0], [0, 1]])
    check("contact", (1-m)*z == m*m/d-1)
    check("mixed", x+2*y+z == (1/d-1)/(1-m))
    check("raw", x/(1-m) == 1/d)
    check("rank one", x*(z+1/(1-m)) == y*y)

for p, r in product(range(32), range(1, 33)):
    x = F(p, r)
    check("trace", 1+x*x <= (1+x)**2)
    check("log derivative", x/(1+x*x) <= 1)

# Scaling of the squared exceptional price. a/m <= (a E)/u0^2.
for den, i, j, k in product((4, 8, 16, 32), range(1, 7), range(4), range(4)):
    u2 = F(1, den)
    m = F(1, den**i)
    e2 = u2**2/m**2+u2
    check("gap", j*j/m**2+k*k <= (j*j*e2+k*k)/u2**2)
print("Overlap measurable exterior:", sum(counts.values()), "exact checks passed")
