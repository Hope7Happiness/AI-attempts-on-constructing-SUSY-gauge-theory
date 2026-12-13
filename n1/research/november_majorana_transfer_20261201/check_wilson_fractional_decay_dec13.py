"""Exact orientation, kernel and commutator tests. Li Botao, OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product
from math import factorial

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


# For each xy layer the z-translates are disjoint.
for n in (5, 6, 7, 8, 9, 11, 12, 25, 36, 39, 54, 81):
    links = {}
    faces = {}
    for i, j in product(range(n), repeat=2):
        face = ((i, j, 0), (i, j, 1), (i, (j+1) % n, 0), ((i+1) % n, j, 1))
        faces[i, j] = face
        for e in face:
            links.setdefault(e, set()).add((i, j))
    check(len(links) == 2*n**2 and all(len(v) == 2 for v in links.values()))
    colors = {}
    used = [set() for _ in range(5)]
    for x, edges in faces.items():
        other = set().union(*(links[e] for e in edges))-{x}
        check(len(other) == 4)
        available = set(range(5))-{colors[y] for y in other if y in colors}
        k = min(available)
        check(not used[k].intersection(edges))
        colors[x] = k
        used[k].update(edges)
    check(sum(len(v) for v in used) == 4*n*n)

check(sum(F(1, factorial(i)) for i in range(5)) + F(1, 120)*F(6, 5) < F(11, 4))
check(F(11, 4)**2 < 8)
check((1-F(7, 8))/5 == F(1, 40))
check(F(7, 8)-F(4, 5)-F(8, 20**2) >= F(1, 20))
check(2*F(1, 20)**2/(3*4**2) == F(1, 9600))
for b in range(20, 83):
    for h in [1-F(2, b**3), 1-F(1, b**4), F(1)]:
        check(F(4, 5)*h**4+(1-h**4)*b <= F(4, 5)+F(8, b**2))
        check((1-h**4)*b <= 4*(1-h)*b)

# Symmetric positive rational kernels, with vector-valued multiplication.
def mv(Q, x):
    return [sum(q*v for q, v in zip(row, x)) for row in Q]


def point(a, x):
    return [u*v for u, v in zip(a, x)]


def diff(x, y):
    return [u-v for u, v in zip(x, y)]


def comm(Q, a, x):
    return diff(mv(Q, point(a, x)), point(a, mv(Q, x)))


def square(x):
    return sum(v*v for v in x)


for n, seed in product(range(3, 10), range(1, 7)):
    x = [F((seed*j+3*j*j) % 7 - 3) if j < n//2 else F(0) for j in range(n)]
    a = [[F((seed*j+3*k+j*k) % 9-4) for j in range(n)] for k in range(4)]
    Q = [[F(1, 2*n)+F(int(i == j), 2) for j in range(n)] for i in range(n)]
    Q2 = [mv(Q, row) for row in Q]
    D = range(2*n//3, n)
    C = range(n//2)
    for coeff in a:
        full = comm(Q2, coeff, x)
        right = comm(Q, coeff, mv(Q, x))
        left = mv(Q, comm(Q, coeff, x))
        check(diff(full, right) == left)
    actual = sum(comm(Q, coeff, x)[i]**2 for i in D for coeff in a)
    energy = [sum(Q[i][j]*(coeff[i]-coeff[j])**2 for j in range(n) for coeff in a)
              for i in range(n)]
    check(actual <= sum(energy[i]*sum(Q[i][j]*x[j]**2 for j in C) for i in D))
    check(actual <= max(energy)*square(x)*max(sum(Q[j][i] for i in D) for j in C))
    check(square(mv(Q, x)) <= max(sum(row[j] for j in C) for row in Q)*square(x))
    for r in (2, 3, 4):
        q, p = F(1, 3), F(3, 5)
        check((p*q**2+(1-p))**r <= p*q**(2*r)+(1-p))

print("Wilson fractional magnetic decay:", checks, "exact checks")
