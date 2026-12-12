"""Finite checks for comparison, compatibility, joint and spatial. No sampled limits."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, factorial

checks = 0


def verify(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return list(map(list, zip(*a)))


# Invert the signed antiperiodic difference on the entire circle with
# rational exponential r. Thermal images must give the actual inverse.
for N in (6, 8, 12, 18):
    for r in (F(1, 5), F(1, 2), F(2, 3), F(5, 6)):
        u = (r + 1/r)/2
        sh = (1/r-r)/2
        def h(s):
            return (r**abs(s)-r**(N-abs(s)))/(sh*(1+r**N))
        H = [[h(i-j) for j in range(N)] for i in range(N)]
        L = [[u*(i == j) - F(1, 2)*(abs(i-j) == 1) + F(1, 2)*(abs(i-j) == N-1)
              for j in range(N)] for i in range(N)]
        verify(multiply(H, L) == [[int(i == j) for j in range(N)] for i in range(N)])
        for t, tp in product(range(1, N//2+1), repeat=2):
            s = t+tp-1
            U = (h(s-1)-h(s+1))/2
            for sign in (-1, 1):
                verify(U + sign*sh*h(s) ==
                       ((1+sign)*r**(t-1)*r**tp + (1-sign)*r**(N//2-t)*r**(N//2+1-tp))/(1+r**N))

# The opposite crossing integral is a projection, checked on the
# adjoint image of quaternion units with up to five tensor factors.
rotations = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
for d in range(6):
    for indices in product(range(3), repeat=d):
        p = F(sum(prod(rot[i] for i in indices) for rot in rotations), len(rotations))
        verify(p*p == p and p >= 0)
    verify((-1)**(d*(d-1)//2) * prod((-1)**j for j in range(d)) == 1)

# Full Wick chart round-trip with crossing contractions, all exterior
# monomials in six ordered coordinates. Left derivative signs included.
def contract(poly):
    ans = {}
    for key, c in poly.items():
        for i, j in combinations(range(len(key)), 2):
            pair = (key[i]+1)*(key[j]+2) + 1
            tail = key[:i]+key[i+1:j]+key[j+1:]
            ans[tail] = ans.get(tail, F(0)) + (-1)**(i+j-1)*pair*c
    return {k:v for k, v in ans.items() if v}


def chart(poly, sign):
    ans = {}
    for j in range(4):
        for key, c in poly.items():
            ans[key] = ans.get(key, F(0)) + F(sign**j, factorial(j))*c
        poly = contract(poly)
    return {k:v for k, v in ans.items() if v}


for d in range(7):
    for indices in combinations(range(6), d):
        a = {indices: F(1)}
        verify(chart(chart(a, -1), 1) == a)

c = F(0)
for j in range(14):
    verify(c == F(3**j-1, 2*3**j))
    c = (1+c)/3

# Open link cycles are independent by their private off-tree edge.
# A patch may have a large number of links compared with its cycles.
for x, y in product(range(2, 6), repeat=2):
    edges = [((i, j), (i+1, j)) for i in range(x-1) for j in range(y)]
    edges += [((i, j), (i, j+1)) for i in range(x) for j in range(y-1)]
    tree = [(a, b) for a, b in edges if a[1] == 0 or a[0] == b[0]]
    verify(len(tree) == x*y-1)
    def path(a):
        i, j = a
        return [((k, 0), (k+1, 0)) for k in range(i)] + [((i, k), (i, k+1)) for k in range(j)]
    chords = [e for e in edges if e not in tree]
    for edge in chords:
        a, b = edge
        flow = [int(e in path(a)) + int(e == edge) - int(e in path(b)) for e in edges]
        verify([flow[edges.index(e)] for e in chords] == [int(e == edge) for e in chords])
        verify(all(sum(t*(int(v == target)-int(v == source))
                       for t, (source, target) in zip(flow, edges)) == 0
                   for v in product(range(x), range(y))))

# Conditional six-dimensional radial moments in finite physical units
# and the literal opposite Majorana exponents at rational half angles.
for n, side in product((96, 288, 864), (1, 2, 5, 9)):
    N = n*side
    for k in range(1, 7):
        verify(F(n**(4*k), N**(4*k))*prod(6+2*j for j in range(k))
               == F(2**k*factorial(k+2), 2*side**(4*k)))
    for p in (F(1), F(2, 3), F(3, 7)):
        t = p/(2*n)
        v, w = 2*t/(1+t*t), 2*t*t/(1+t*t)
        verify(v*v + (w-1)**2 == 1)
        verify(v/((w*w+v*v)*n) == 1/p)
        verify(-v/(w*n) == -2/p)
print("PASS", checks, "exact thermal, frame, contact, cycle and scaling checks")
