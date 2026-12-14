"""Common translations, Wilson heat majorization and periodic sheets."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


def dot(a, b):
    return (a & b).bit_count() % 2


# On (Z/2)^4 the two Wilson half hops add in periodic directions
# and cancel across antiperiodic time. Keep the scalar majorant.
group = range(16)
for t in (F(1, 7), F(2, 3), F(4)):
    g = [sum((-1)**dot(x, k)/(t+2*k.bit_count()) for k in group)/16
         for x in group]
    h = [sum((-1)**dot(x, k)/(t+1+2*k.bit_count()) for k in range(8))/8
         if x < 8 else F(0) for x in group]
    for x in group:
        check("periodic", (4+t)*g[x]-sum(g[x ^ s] for s in (1, 2, 4, 8))
              == (x == 0))
        check("thermal", (4+t)*h[x]-sum(h[x ^ s] for s in (1, 2, 4))
              == (x == 0))
        check("domination", abs(h[x]) <= g[x])
    for d in range(4):
        for seed in range(1, 6):
            u = [((i+seed)**2 % 11) if i < 2**d else 0 for i in group]
            D = [sum(u[i]*u[i ^ z] for i in group) for z in group]
            check("mass", sum(D) == sum(u)**2)
            check("displacements", all(D[x] == 0 for x in group if x >= 2**d))
            A = sum(u[i]*u[j]*h[i ^ j]**2 for i, j in product(group, repeat=2))
            check("fourth compression", A <= sum(D[x]*g[x]**2 for x in group))
            for y in group:
                f = [((i+1)*seed+i*y+2) % 13-6 for i in group]
                energy = sum(f[i]*((4+t)*f[i]-sum(f[i ^ s] for s in (1, 2, 4)))
                             for i in group)
                bound = max(sum(g[i ^ j]*D[j ^ y] for j in group) for i in group)
                check("Schur", sum(D[i ^ y]*f[i]**2 for i in group) <= bound*energy)

# Two different fibers per site. Direct translation uses the same
# origin in both weights and the thermal signs in both matrix slots.
for N in (3, 4, 5, 7):
    rows = range(2*N)
    for seed in range(1, 14):
        w = [((i*i+seed*i+seed) % 9-4) for i in rows]
        u = [a*a+b*b for a, b in zip(w[::2], w[1::2])]
        D = [sum(x*u[(j+z) % N] for j, x in enumerate(u)) for z in range(N)]
        B = [[(i*i+j*seed+3*i*j+1) % 11-5 for j in rows] for i in rows]
        U = sum(D[(i//2-j//2) % N]*B[i][j]**2
                for i, j in product(rows, repeat=2))
        total = 0
        for z in range(N):
            a = [((j+2*z) % (2*N), (-1)**((j+2*z)//(2*N))) for j in rows]
            v = sum((w[i]*w[j]*s*r*B[k][l])**2 for i, (k, s) in enumerate(a)
                    for j, (l, r) in enumerate(a))
            total += v
            check("seam", v == sum((w[(i-2*z) % (2*N)]*B[i][j]*
                  w[(j-2*z) % (2*N)])**2 for i, j in product(rows, repeat=2)))
        check("common translation", total <= U)

for N in (3, 5, 6, 8):
    for d in range(4):
        # A flat d-plane in the four-dimensional torus. Distance in
        # transverse directions can only reduce the counts below.
        ball = Counter(sum(min(i, N-i) for i in z)
                       for z in product(range(N), repeat=d))
        for r in range(1, 2*N+1):
            check("periodic growth", sum(a for k, a in ball.items() if k <= r)
                  <= (3*r)**d)

for k in range(1, 31):
    # q=2^(-4k), theta=1/4 at a spatial sheet and 1/2 below dimension 2.
    # Use dyadic exponents divisible by four to keep the powers rational.
    for j, theta in ((1, F(1, 4)), (2, F(1, 2))):
        q = F(1, 2**(4*k))
        for l in range(k, 3*k+1):
            v = F(1, 2**(4*l))
            a = F(1, 2**(l*j))
            check("kinetic factor", a**4 == v**int(4*theta))
            check("breakpoint", a*min(1, q*q/v) <= F(1, 2**(2*k*j)))
print("Wilson source sheets:", sum(counts.values()), "exact checks passed")
