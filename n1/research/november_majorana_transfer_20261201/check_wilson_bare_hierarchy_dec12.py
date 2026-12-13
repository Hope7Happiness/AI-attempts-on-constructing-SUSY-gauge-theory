"""Physical powers, odd source signs, translated graphs and diagonals."""
from math import factorial, isqrt
from itertools import permutations, product
from fractions import Fraction as F

passed = 0


def check(ok):
    global passed
    assert ok
    passed += 1


def sign(values):
    return (-1)**sum(x > y for i, x in enumerate(values) for y in values[i+1:])


for k in range(8):
    for pi in permutations(range(k)):
        alternating = tuple(t for i, j in enumerate(pi) for t in (i, k+j))
        tag = (-1)**k * sign(alternating)
        physical = tag * (-1)**(k*(2*k-1))
        check(tag == (-1)**(k*(k+1)//2)*sign(pi))
        check(physical == (-1)**(k*(k-1)//2)*sign(pi))
for k in range(6):
    for l in range(k, 9):
        check(len(set(permutations(range(l), k))) == factorial(l)//factorial(l-k))
for n in range(24):
    a, N = F(1, 36*3**n), 36*3**(2*n)
    check(a*N == 3**n and 36*a*a*N == 1)
    for R in [1, 2, 7]:
        check(a**5*(2*R/a+2)**4 <= a*(2*R+2)**4)
        for k, h, u in product(range(5), repeat=3):
            check(3*k+5*(k+2*h)+8*u == 8*(k+u)+10*h)
            check((a**4*(2*R/a+2)**4)**(k+u) <= (2*R+2)**(4*(k+u)))

# A contact can turn different path words into inverses. Use the
# quaternion group, preserving noncommutative order and repeated edges.
def mul(u, v):
    a, b = abs(u), abs(v)
    s = 1 if u*v > 0 else -1
    if a == 1 or b == 1:
        return s*a*b
    if a == b:
        return -s
    return s*(9-a-b)*(1 if (b-a) % 3 == 1 else -1)


def inv(u):
    return u if abs(u) == 1 else -u


def word(values):
    g = 1
    for t in values:
        g = mul(g, t)
    return g


group = tuple(i for i in range(-4, 5) if i)
for i, j, k in product(group, repeat=3):
    check(mul(i, mul(j, k)) == mul(mul(i, j), k))
    check(word([i, j, k, inv(k), inv(j), inv(i)]) == 1)
for i in group:
    check(sum(mul(x, y) == i for x, y in product(group, repeat=2)) == len(group))
check(sum(mul(x, inv(y)) == 1 for x, y in product(group, repeat=2)) == len(group))


def arc(x, y, links):
    return list(links[x:y]) if x <= y else [inv(t) for t in links[y:x][::-1]]


links = list(group)*2
for x, y, z in product(range(17), repeat=3):
    ends = sorted({x, y, z})
    glued = [word(arc(i, j, links)) for i, j in zip(ends, ends[1:])]
    for i, j in ((x, y), (y, z), (z, x)):
        check(word(arc(i, j, links)) == word(arc(ends.index(i), ends.index(j), glued)))
    check(word(arc(x, y, links)+arc(y, z, links)+arc(z, x, links)) == 1)

# A nonzero integer slope after contact identifications, including when
# multiple original positions coincide. a=1/N, so the test is integral.
for N in range(4, 80):
    for slope, offset in product((-7, -3, -1, 1, 2, 5), (-2*N+1, 0, N+3)):
        inside = [i for i in range(-N, N+1) if (slope*i+offset)**2 <= N]
        check(len(inside) <= 2*isqrt(N)+2)
        check(len(inside)**2 <= 16*N)
        if N >= slope**2:
            for i in range(-N, N):
                if (slope*i+offset)*(slope*(i+1)+offset) <= 0:
                    check(i in inside)
for N in range(3, 30):
    for x in range(N):
        for q in (F(2, 3), F(3, 4), F(7, 8)):
            check(sum(q**min((x-y) % N, (y-x) % N) for y in range(N)) <= 1+2*q/(1-q))
print(f"{passed} finite assertions passed")
