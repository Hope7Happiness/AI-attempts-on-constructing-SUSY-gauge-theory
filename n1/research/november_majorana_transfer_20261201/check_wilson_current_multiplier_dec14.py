"""Exact finite diagnostics for current transport, issue 270."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

counts = Counter()


def test(key, result):
    if not result:
        raise AssertionError((key, counts[key]))
    counts[key] += 1


# A transverse singular pair, with rational square root of 4 + c^2.
for i in range(1, 14):
    t = Q(i, 20)
    c = 4*t/(1-t*t)
    x = c*c
    h = c*2*(1+t*t)/(1-t*t)
    test("singular values", h*h == x*(x+4))
    m11, m12 = 1+x/2, -2*c
    m21, m22 = -(1+x/4)*c/2, 1+x/2
    test("inverse", m11*m22-m12*m21 == 1)
    for sign in (-1, 1):
        # Both columns multiplied by the same sqrt(h).
        a, b = c, sign*h/4
        r = 1+x/2-sign*h/2
        test("polarization", m11*a+m12*b == r*a and m21*a+m22*b == r*b)
        for lam in (Q(1), Q(2), Q(7, 3), Q(23, 19)):
            factor = lam**(-sign)
            for f, p in product(range(-2, 3), repeat=2):
                test("tensor factor", factor*((f*m11+p*m21)*a+(f*m12+p*m22)*b)
                     == r*factor*(a*f+b*p))
    for f, p in product(range(-4, 5), repeat=2):
        d = p+c*f/4
        after = d-c*f/2
        new_f = f-2*c*after
        new_p = after-c*new_f/4
        test("ordered successor", (new_f, new_p)
             == (m11*f+m12*p, m21*f+m22*p))


for a, b in product(range(1, 16), repeat=2):
    li, lj = Q(a, 7), Q(b, 7)
    s = lj/(li+lj)
    test("bounded error square", li*lj/(li+lj)**2 <= Q(1, 4))
    for w, y in product(range(-3, 4), repeat=2):
        r = (lj*w-li*y)/(li+lj)
        test("direct", r == s*w-(1-s)*y)
        # Adjoint transition goes in the opposite direction.
        test("adjoint", r == (1-li/(li+lj))*w-li/(li+lj)*y)


# Total kinetic interval banding for all shifts in a finite cube.
beta = 400
for ls, shifts in product(product(range(5), repeat=3), product(range(-2, 3), repeat=3)):
    outs = tuple(a+b for a, b in zip(ls, shifts))
    if min(outs) < 0:
        continue
    n = max(1, sum(map(abs, shifts)))
    bound = max((*ls, *outs))
    width = Q(n*(bound+1), beta)
    u, v = (sum(Q(i*(i+2), 2*beta) for i in x) for x in (ls, outs))
    test("Casimir increments", abs(v-u) <= width)
    test("adjacent intervals", abs(v//width-u//width) <= 1)
    edge = min(u//width, v//width)*width
    test("rectangular shift", u-edge < 2*width and v-edge < 2*width)
    err = Q(sum(i**2 for i in outs)-sum(i**2 for i in ls), beta**2)
    d = v-u-err
    test("linear remainder", (1+d/2)-(1-d/2+v-u) == -err)


# CAR and a noncommuting boson pair, checked in both possible orders.
def mul(x, y):
    return tuple(tuple(sum(u*v for u, v in zip(row, col)) for col in zip(*y))
                 for row in x)


def add(x, y, f=1):
    return tuple(tuple(i+f*j for i, j in zip(a, b)) for a, b in zip(x, y))


def kron(x, y):
    return tuple(tuple(i*j for i in a for j in b) for a in x for b in y)


ann = ((0, 1), (0, 0))
cre = tuple(zip(*ann))
parity = ((1, 0), (0, -1))
one = ((1, 0), (0, 1))
ferm = (kron(ann, one), kron(cre, one), kron(parity, ann), kron(parity, cre))
for i, j in product(range(4), repeat=2):
    x, y = ferm[i], ferm[j]
    xy, yx = mul(x, y), mul(y, x)
    car = add(xy, yx)
    test("canonical contact", car == (kron(one, one) if i == (j ^ 1)
                                      else add(xy, xy, -1)))
    for k, m in product(range(-2, 3), repeat=2):
        a, b = ((k, 1), (1, -k)), ((0, m), (-m, 0))
        lhs = add(kron(mul(a, b), xy), kron(mul(b, a), yx))
        rhs = add(kron(mul(a, b), car), kron(add(mul(b, a), mul(a, b), -1), yx))
        test("ordered contacts", lhs == rhs)


# A fourth-root transform, Gaussian integers stored as pairs.
def dot(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def conj(x):
    return x[0], -x[1]


def total(items):
    z = tuple(items)
    return sum(x[0] for x in z), sum(x[1] for x in z)


def fft(a, k):
    return total(dot(t, ((1, 0), (0, 1), (-1, 0), (0, -1))[k*x % 4])
                 for x, t in enumerate(a))


for i, j in product(range(-5, 6), repeat=2):
    f = [(i*t+1, t+j) for t in range(4)]
    q = [(j*t+2, i-t) for t in range(4)]
    a = [(t**2-j, i+2*t) for t in range(4)]
    g = [(2*t+i, j*t-1) for t in range(4)]
    direct = total(dot(dot(conj(f[x]), q[y]), dot(a[w], g[(w+y-x) % 4]))
                   for x, y, w in product(range(4), repeat=3))
    spec = total(dot(dot(conj(fft(f, k)), fft(q, k)), dot(fft(a, k), fft(g, -k)))
                 for k in range(4))
    test("Fourier signs", spec == dot((4, 0), direct))
    test("trace pairing", sum(dot(z, conj(z))[0] for z in f)*4
         == sum(dot(fft(f, k), conj(fft(f, k)))[0] for k in range(4)))


print(dict(counts))
print(sum(counts.values()), "exact checks passed")
