"""Finite rational diagnostics for the joint overlap normalization estimate."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

hits = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


# The probabilities below are joint count laws with exactly unit total mean.
def calibrated(R, eta, mode):
    support = [(a, h) for a in range(1, R+1) for h in range(0, 2*R+2)
               if (a+h) % 2 == 0 and (mode == 0 or h == mode-1)]
    weights = {(a, h): 1+(3*a+2*h) % 17 for a, h in support}
    mean = sum((a+h)*v for (a, h), v in weights.items())
    q = {j: eta*v/mean for j, v in weights.items()}
    q[0, 2] = (1-eta)/2
    q[0, 0] = 1-sum(q.values())
    check('law', sum(q.values()) == 1 and q[0, 0] >= F(1, 2))
    check('mean', sum(v*(a+h) for (a, h), v in q.items()) == 1)
    check('share', sum(v for (a, h), v in q.items() if a) <= eta)
    return q


for R, n, mode in product((6, 8, 12), (2, 5, 31), range(4)):
    eta = F(1, n)
    u = eta**2
    q = calibrated(R, eta, mode)
    coeff = {(a, h): v/(q[0, 0]*u**(a+h)) for (a, h), v in q.items()}
    T = sum(v for (a, h), v in coeff.items() if not h)
    check('pure', 1 <= T <= 1+2*eta*u**(-R))
    factorial = sum(v*comb(a, R-1) for (a, h), v in q.items() if a+h == R)
    check('last two', factorial == q.get((R-1, 1), 0)+R*q.get((R, 0), 0))
    for rho, alpha in product((F(1), F(1, 3), F(1, T)), (2, 3, R-2, R-1, R, 2*R)):
        d = rho*u**alpha
        r = d/u
        positive = sum(v*(1+d)**a*d**h for (a, h), v in coeff.items())
        delta = positive-T
        pure = sum(v*((1+d)**a-1)/u**a for (a, h), v in q.items() if not h)
        mixed = sum(v*(1+d)**a*r**h/u**a for (a, h), v in q.items() if h)
        check('calibrated expansion', q[0, 0]*delta == pure+mixed)
        check('pure change', 0 <= pure <= R*2**(R-1)*d*T*q[0, 0])
        exceptional = sum(v*rho**h*u**((alpha-1)*h-a)
                          for (a, h), v in q.items() if h and a > (alpha-1)*h)
        check('finite list', exceptional <= delta <=
              2**(R+1)*(R*d*T+exceptional+rho*eta+r*r))
        if alpha == R-2:
            check('penultimate', 0 <= rho/u**2*factorial-exceptional
                  <= R*rho*u**(R-2)*T)
        if alpha >= R:
            check('empty list', not exceptional)
            check('absolute scalar', delta+(r*r+d)*T <=
                  (R+6)*2**(R+1)*rho*eta)
            if rho == 1/T:
                check('adaptive', (delta+(r*r+d)*T)*T <=
                      (R+6)*2**(R+1)*eta)

# Test pointwise bounds also on zero and saturated terminal coefficients.
for R in (6, 12):
    for x, V, s in product((F(1), F(1, 5)), (1, 16, 256), (F(0), F(1, 40))):
        E = V*s*s+s*x
        for a, h in product(range(R+1), range(5)):
            if (a+h) % 2:
                continue
            p = x**a if h == 0 else F(0)
            derivative = a*p/x
            w = (x+s)**a*s**h
            variance = s*x*(2*R*p*p-2*x*p*derivative)
            tail = V*s*s*p*p
            cost = w*w-p*p+variance+tail
            check('derivative', w-p >= s*derivative)
            check('vacancies', variance >= 0 and (a != R or not variance))
            check('field lower', cost >= max(w*w-p*p, E*p*p))
            check('product', (3+E)*(w*w-p*p)+2*(variance+tail)
                  >= (w+p)*(w-p+E*p))

for R, alpha in product(range(6, 38, 2), (2, 4)):
    power = R-alpha
    bad = {(a, h) for a, h in product(range(R+1), range(1, R+2))
           if (a+h) % 2 == 0 and a > (power-1)*h}
    check('threshold', all(h*(power-1) < R for _, h in bad))
    if alpha == 2:
        check('unique pair', bad == {(R-1, 1)})
print(dict(hits))
print('Overlap mixed normalization:', sum(hits.values()), 'exact checks passed')
