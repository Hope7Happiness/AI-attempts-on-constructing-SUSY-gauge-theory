"""Rectangular words. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def adj(a):
    return tuple(zip(*a))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mul(a, b):
    return tuple(tuple(dot(x, y) for y in adj(b)) for x in a)


def add(*aa):
    return tuple(tuple(map(sum, zip(*r))) for r in zip(*aa))


def scale(t, a):
    return tuple(tuple(t*x for x in row) for row in a)


def sub(a, b):
    return add(a, scale(-1, b))


def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def pos(a):
    return adj(a) == a and a[0][0] >= 0 and a[1][1] >= 0 and det(a) >= 0


def gram(a):
    return mul(adj(a), a)


def hs(a):
    return sum(dot(r, r) for r in a)


unit = ((1, 0), (0, 1))
zero = scale(0, unit)
d = F(1, 5)
T = [((1, 0), (0, 0)), ((0, 2), (0, 0)),
     ((0, 0), (3*d, 4*d)), ((0, 0), (-8*d, 6*d))]
H = add(*(gram(t) for t in T))
check(H[0][1] != 0)
h = 5
check(add(*(gram(adj(t)) for t in T)) == scale(h, unit))
for i, t in enumerate(T):
    check(hs(t) <= 12)
    for j, s in enumerate(T):
        if i == j:
            continue
        if i//2 == j//2:
            check(mul(t, adj(s)) == zero)
        check(hs(add(t, s)) == hs(t)+hs(s))


def B(g):
    return add(*(scale(x, t) for x, t in zip(g, T)))


for lam in [5, 25, 125]:
    a = add(H, scale(lam, unit))
    w2 = scale(1/det(a), ((a[1][1], -a[0][1]), (-a[1][0], a[0][0])))
    check(mul(a, w2) == unit)
    check(pos(sub(scale(F(1, lam), unit), w2)))
    check(mul(mul(T[0], w2), adj(T[1])) != zero)
    for g in product(range(-2, 3), repeat=4):
        X2 = mul(mul(B(g), w2), adj(B(g)))
        cap = F(h, lam)*max(x*x for x in g)
        check(all(X2[i][i] <= cap for i in range(2)))
        second = add(*(mul(mul(adj(t), X2), t) for t in T))
        check(pos(sub(scale(cap, H), second)))
        first = add(*(mul(mul(adj(B(g)), mul(mul(t, w2), adj(t))), B(g)) for t in T))
        check(pos(sub(scale(F(h, lam), gram(B(g))), first)))

signs = list(product([-1, 1], repeat=4))
check(add(*(gram(B(g)) for g in signs)) == scale(len(signs), H))
for g, y in product(signs, repeat=2):
    x, z = B(g), B(y)
    difference = sub(gram(x), gram(z))
    term = mul(adj(add(x, z)), sub(x, z))
    check(scale(2, difference) == add(term, adj(term)))

# Conditional Jensen for the squared norm and a maximum over coordinate tests.
def test(g):
    b = B(g)
    return max(dot(col, col) for col in adj(b))


for g in product([-1, F(-1, 3), 0, F(1, 2), 1], repeat=4):
    probs = []
    for z in signs:
        pr = F(1)
        for x, y in zip(z, g):
            pr *= (1+x*y)*F(1, 2)
        probs.append(pr)
    check(sum(probs) == 1)
    check(B(g) == add(*(scale(p, B(z)) for p, z in zip(probs, signs))))
    check(test(g) <= dot(probs, map(test, signs)))
    check(hs(B(g)) <= 12*dot(g, g))
print("Overlap rectangular words:", checks, "exact checks")
