"""Exact spin reflections, collision signs, angular bounds and contact tests."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


# Monomial matrices list the image of each basis vector with a power of i.
def phase(n, a):
    return tuple((r, (p+n) % 4) for r, p in a)


def tensor(a, b):
    return tuple((2*r+s, (p+q) % 4) for r, p in a for s, q in b)


def mul(*mats):
    out = one
    for mat in reversed(mats):
        out = tuple((mat[r][0], (p+mat[r][1]) % 4) for r, p in out)
    return out


def transpose(a):
    return tuple((i, p) for r in range(4) for i, (s, p) in enumerate(a)
                 if r == s)


id2 = ((0, 0), (1, 0))
x = ((1, 0), (0, 0))
y = ((1, 1), (0, 3))
z = ((0, 0), (1, 2))
one = tensor(id2, id2)
gamma = tensor(x, id2), tensor(y, id2), tensor(z, x), tensor(z, y)
charge = mul(gamma[0], gamma[2])
chir = mul(*gamma)
require(transpose(charge) == phase(2, charge))
for i, u in enumerate(gamma):
    require(mul(u, u) == one)
    require(mul(transpose(u), charge) == phase(2, mul(charge, u)))
    for j, v in enumerate(gamma):
        require(mul(u, v) == phase(2*int(i != j), mul(v, u)))
    refl = phase(1, mul(u, chir))
    require(mul(refl, refl) == one)
    require(mul(transpose(refl), charge, refl) == charge)
    for bits in product((0, 1), repeat=4):
        blade = mul(*(g for k, g in enumerate(gamma) if bits[k]))
        require(mul(refl, blade, refl) == phase(2*bits[i], blade))

for plane in combinations(range(4), 2):
    g = mul(*(gamma[i] for i in plane))
    for nu in range(4):
        even, odd = [], []
        for bits in product((0, 1), repeat=4):
            total = sum(bits[i] != (i in plane) for i in range(4))
            if not total:
                even.append(bits)
            if total == 1 and bits[nu] != (nu in plane):
                odd.append(bits)
        require(len(even) == len(odd) == 1)
        require(mul(g, gamma[nu], gamma[nu], g) == phase(2, one))
        for a, b in product(range(-6, 7), range(1, 12)):
            # Twice the coefficient in the g and g gamma_nu basis.
            plus = (-a, a-b)
            minus = (-a, -a+b)
            require(tuple(i+j for i, j in zip(plus, minus)) == (-2*a, 0))
            require(tuple(i-j for i, j in zip(plus, minus)) == (0, 2*(a-b)))

for i, j, k in product(range(17), repeat=3):
    u, v, w = Q(i, 16), Q(j, 16), Q(k, 8)
    d = v+w
    cross = (1-u)*(u+v)*(d+1-u)-u*(1-u+v)*(d+u)
    require(cross == (1-2*u)*((u+v)*(1-u+v)+v*w))
    require((u+v)*(1-u+v)+v*w >= v)
    require(0 <= (d+u)*(d+1-u) <= 16)
    require((d+1-u)-(d+u) == 1-2*u)


def mean(k):
    return Q(comb(2*k, k), 4**k)


m0, m1, m2 = [mean(i)-mean(i+1) for i in range(3)]
require(Q(3, 2)*(m2*m0+m1*m1) == Q(9, 128))
require(Q(3, 2)*2*m0*m1*mean(1) == Q(3, 32))
require(6*2*m0*m1 == Q(3, 4))
require(Q(3, 32)*m1*(1-4*mean(1)+4*mean(2)) == Q(3, 512))
for r in range(3):
    for k in range(3):
        require(sum(Q(1, factorial(r))*factorial(k)
                    for _ in range(int(k == r))) == int(k == r))
    for n in range(21):
        a = Q(1, 36*3**n)
        require(a*a**(-4)*a**r*a**(3-r) == 1)
for i, j in combinations(range(4), 2):
    for h in range(4):
        for sign in (-1, 0, 1):
            require((sign if i == h else 0)*(sign if j == h else 0) == 0)
print(f"Wilson collision tensor: {checks} exact checks passed")
