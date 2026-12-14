"""Degree extraction and sharp contact costs, using exact rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial

counts = Counter()


def ck(key, b):
    if not b:
        raise ArithmeticError(key)
    counts[key] += 1


def wedge(A, B):
    C = Counter()
    for J, a in A.items():
        for H, b in B.items():
            if set(J).isdisjoint(H):
                n = sum(j > h for j in J for h in H)
                C[tuple(sorted(J+H))] += (-1)**n*a*b
    return C


def quartet(z, t, s):
    # One chiral two-line block with undivided zero limit at z=0.
    G = wedge({(): 1, (0, 1): -s}, {(): 1, (2, 3): s})
    B = {(): z*z, (0, 3): z*t, (1, 2): -z*t, (0, 1, 2, 3): -t*t}
    return wedge(G, B), G


def inner(A, B):
    return [sum(x*B.get(J, 0) for J, x in A.items() if len(J) == 2*a)
            for a in range(3)]


def conv(x, y):
    z = [F(0)]*(len(x)+len(y)-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            z[i+j] += a*b
    return z


def D(j):
    return F(comb(a, j), comb(R, j))


for b, n, seed in product((1, 3, 27), (1, 2, 3, 6, 9), range(16)):
    s = F(b+1, 2*b)
    e = F(2, b)/s
    R = 2*n
    norm, low, cross, mix = [[F(1)] for _ in range(4)]
    u = [F(1)]
    for i in range(n):
        high = (2*i+seed) % 3 == 0
        z = F((i*5+seed) % 4+int(high))
        t = z*F((-1)**i*(seed % 3), b) if high else F((seed+7*i) % 9-4, b)
        A, G = quartet(z, t, s)
        L, _ = quartet(z, 0 if high else t, s)
        if high:
            v = t/z
            E = wedge({(): 1, (0, 3): v}, {(): 1, (1, 2): -v})
            ck('restoration', wedge(E, L) == A and abs(v) <= s*e)
        norm = conv(norm, inner(A, A))
        low = conv(low, inner(L, L))
        cross = conv(cross, inner(A, L))
        mix = conv(mix, inner(G, A))
        u = conv(u, [z*z, (t/s)**2])
    last = F(0)
    for a in range(R+1):
        g = comb(R, a)*s**(2*a)
        ck('contact', mix[a] == g*sum(D(2*i)*x for i, x in enumerate(u)))
        actual = norm[a]/g
        formula = sum(D(i+j)*x*y for i, x in enumerate(u) for j, y in enumerate(u))
        ck('ordinary', actual == formula >= last)
        last = actual
        inc = norm[a]-2*cross[a]+low[a]
        ck('two directions', 0 <= inc <= ((1+e)**a-1)**2*min(norm[a], low[a]))
        ck('upper', norm[a] <= (1+e)**(2*a)*low[a])
        ck('lower', low[a] <= (1+e)**(2*a)*norm[a])
        err = (norm[a]-2*u[0]*mix[a])/g+u[0]**2
        claim = 2*u[0]*sum((D(i)-D(2*i))*u[i] for i in range(1, n+1))
        claim += sum(D(i+j)*u[i]*u[j] for i in range(1, n+1) for j in range(1, n+1))
        ck('subtraction', err == claim >= 0)
        if a == 0:
            continue
        pieces = [F(a*(R-a), R*(R-1))*u[0]*u[1]]
        d = a//2
        pieces.extend(F(a, R)**(2*i)*u[i]**2 for i in range(1, d+1))
        if a % 2 and a > 1:
            pieces.append(F(a, R)**a*u[d]*u[d+1])
        ck('adjacent', F(factorial(a), a**a)*sum(pieces)
           <= err <= 2*(a+1)**2*sum(pieces))
        for i in range(a+1):
            ck('sampling', F(factorial(a), a**a)*F(a, R)**i <= D(i) <= F(a, R)**i)
            for j in range(i//2+1):
                if i-j <= n:
                    ck('center', u[j]*u[i-j] <= u[i//2]*u[(i+1)//2])
    ck('top', last == sum(u)**2)

# Incidence proof of the pair multiplication estimate, including lone slots.
for R in range(1, 8):
    for j in range(1, R+1):
        weights = Counter({(2*i, 2*i+1): (-1)**i*F(i+1, R) for i in range(R)})
        A = Counter({T: F((sum(T)+len(T)) % 11-5, 2)
                     for T in combinations(range(2*R), 2*j-2)})
        B = wedge(weights, A)
        ck('upper norm', sum(x*x for x in B.values())
           <= j*(R-j+1)*sum(x*x for x in A.values()))
        ones = {J: 1 for J in weights}
        equal = {tuple(i for pair in J for i in pair): 1
                 for J in combinations(ones, j-1)}
        image = wedge(ones, equal)
        ck('sharp', sum(x*x for x in image.values()) == j*(R-j+1)*len(equal))
        ck('ratio', j*(R-j+1)*comb(R, j-1) == j*j*comb(R, j))

print('Overlap ordinary degrees:', sum(counts.values()), 'exact checks passed')
