"""Exact clover and six-hop checks. Li Botao, OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product
from math import factorial

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c*t for t in x)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def multiply(x, y):
    a, b, c, d = x
    w, i, j, k = y
    return (a*w-b*i-c*j-d*k, a*i+b*w+c*k-d*j,
            a*j+c*w+d*i-b*k, a*k+d*w+b*j-c*i)


def inverse(x):
    return (x[0], -x[1], -x[2], -x[3])


def mean(law):
    return tuple(sum(p*t for p, t in zip((p for p, _ in law), coord))
                 for coord in zip(*(x for _, x in law)))


e = (1, 0, 0, 0)
Q8 = [tuple(s*int(i == j) for i in range(4)) for j in range(4) for s in (1, -1)]
bases = [e, Q8[2], Q8[4], Q8[6], (F(1, 2),)*4]
for h in (F(0), F(1, 8), F(1, 2), F(9, 10), F(1)):
    law = [((1-h)/8 + h*(q == e), q) for q in Q8]
    check(mean(law) == scale(h, e))
    for a, b in product(bases, repeat=2):
        means = [(p, scale(h**3, multiply(multiply(a, q), b))) for p, q in law]
        first = mean(means)
        check(first == scale(h**4, multiply(a, b)))
        var = sum(p*dot(x, x) for p, x in means) - dot(first, first)
        check(var == h**6*(1-h*h))
        for c in bases:
            for inv in (True, False):
                other = [(p, scale(h**3, multiply(c, inverse(q) if inv else q)))
                         for p, q in law]
                cov = sum(p*dot(x[1:], y[1:]) for (p, x), (_, y) in zip(means, other))
                cov -= dot(first[1:], mean(other)[1:])
                check(abs(cov) <= var)
    check(1-h**8+2*h**6*(1-h*h) <= 12*(1-h))
    check((1-h**4)**2 <= 16*(1-h)**2)


def hop(q, w):
    return multiply(multiply(q, (0,)+w), inverse(q))[1:]


for u in (F(0), F(1, 5), F(1, 3), F(2, 3), F(1)):
    law = [((1-u)/8+u*(q == e), q) for q in Q8]
    for seed in range(23):
        ws = [tuple(((seed+1)*(j+1)+i*i+3*j) % 11-5 for j in range(3)) for i in range(6)]
        means = []
        actual = 0
        for i, w in enumerate(ws):
            base = bases[(seed+i) % len(bases)]
            v = hop(base, w)
            changes = [(p, scale(F(1, 2), add(v, scale(-1, hop(q, v))))) for p, q in law]
            m = mean(changes)
            check(m == scale((1-u)/2, v))
            actual += sum(p*dot(x, x) for p, x in changes)
            actual += 2*sum(dot(m, other) for other in means)
            means.append(m)
        D = tuple(sum(row[j] for row in means) for j in range(3))
        total = sum(dot(w, w) for w in ws)
        check(actual == (1-u*u)*total/4 + dot(D, D))
        check(6*actual <= (F(3, 2)*(1-u**2)+9*(1-u)**2)*total)
    check(F(3, 2)*(1-u**2)+9*(1-u)**2 == 3*(1-u)+F(15, 2)*(1-u)**2)
    check(3*(1-u)+F(15, 2)*(1-u)**2 <= 18*(1-u))
for k in range(26):
    ak = F(factorial(2*k), 4**k*factorial(k))
    ap = F(factorial(2*k+2), 4**(k+1)*factorial(k+1))
    check(ap == (k+F(1, 2))*ak)
    for p in range(1, k+2):
        check(-p-k-2+p == -k-2)
check(2*3*12*2 == 4*6**2)
check(8*3*4*2 == 192 and 18*5 == 90 and 4*F(9, 4) == 9)
print("Wilson magnetic increments:", checks, "exact checks")
