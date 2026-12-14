"""Finite checks for wilson_growing_singlets_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. The finite arithmetic does
not establish convergence of an integral.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


check(Q(1, 2)+Q(1, 4)+Q(1, 4) == 1)
check(Q(3, 4)+Q(1, 8)+2*Q(1, 16) == 1)
check(Q(3, 4)*Q(4, 3) == 1 and Q(1, 4)*8 == 2)
for alpha, x, L, beta in product((Q(1, 5), Q(3, 7)), range(9), range(1, 11), range(1, 24)):
    check(9*x <= alpha*beta*x*x/L**2+81*L**2/(4*alpha*beta))
for alpha in (Q(1, 5), Q(3, 7)):
    check(Q(81, 32)/alpha/24**2 <= Q(1, 16))

# beta = r^2, log beta replaced by a formal positive variable u.
for r in range(3, 38):
    for a in (Q(1, 24), Q(1, 18)):
        for u in (1, 4, 9, 16):
            beta = r*r
            V = beta**4
            q2 = Q(u*u, beta)
            L2 = a*a*beta*u
            check(L2*q2**2 == a*a*u**5/beta)
            check(L2 <= beta*u/16)
            for d in (Q(0), Q(1, 3), Q(1)):
                mass = d/q2
                t = d/(V*q2)
                check((mass*beta*t)**2 <= mass*q2)
                check(beta*t <= q2)
                check((mass*beta*t)**2 <= 1)

# Absolute site tests need independent local phases. Translation on a
# noninvariant event gives only an inequality with the unrestricted sum.
for n in range(2, 7):
    for values in product((-2, 0, 1), repeat=n):
        phases = [1 if i >= 0 else -1 for i in values]
        cost = sum(p*x for p, x in zip(phases, values))
        check(cost == sum(map(abs, values)))
        for x in range(n):
            check(sum(abs(values[(x+s)%n]) for s in range(n)) == cost)
            check(sum(abs(values[(x+s)%n]) for s in range(n) if s%3 == 1) <= cost)

# Compare the complement sums with and without deleting the complete
# bulk polynomial at every bulk degree. Check external coefficients
# separately through saturation on each finite array.
for n, x, y, z in product(range(1, 9), (-2, 0, 3), (-1, 0, 2), (0, 1, 4)):
    for h in range(n+1):
        terms = [(j, k, (x**j*y**k*z**h)*comb(n, h)*comb(n-h, j)*comb(n-h-j, k))
                 for j in range(n-h+1) for k in range(n-h-j+1)]
        all_degrees = comb(n, h)*z**h*(1+x+y)**(n-h)
        check(sum(c for j, k, c in terms) == all_degrees)
        bulk = (1+x)**n if h == 0 else 0
        check(sum(c for j, k, c in terms if k+h > 0) == all_degrees-bulk)
        check(sum(c for j, k, c in terms if k+h == 0) == bulk)
        if not (y or z):
            check(all_degrees == bulk)
        check(sum(abs(c) for j, k, c in terms if k+h > 0) <=
              n*(abs(y)+z)*(1+abs(x)+abs(y)+z)**(n-1))

print(f"Wilson growing singlets: {checks} exact checks passed")
