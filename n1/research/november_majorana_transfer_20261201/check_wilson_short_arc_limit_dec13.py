"""Exact Wilson short-arc spectral squares at unequal widths."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


for N in (36, 37, 48, 64, 72, 95):
    for s in (1, 3):
        lam = (F(1), F(3, 4), F(3, 4), F(1, 2))
        Z = sum(x**N for x in lam)
        ids = range(len(lam))
        slots = list(product(ids, repeat=2))
        A = {(i, k): F(3*i-5*k+s, 4) for i, k in slots}
        u = sum(lam[i]**(N-s)*A[i, i] for i in ids)/Z
        C = {(i, k): A[i, k]-(i == k)*lam[i]**s*u for i, k in slots}
        check("center", sum(lam[i]**(N-s)*C[i, i] for i in ids) == 0)
        for r in (2, 5, N//5, N//3):
            B = {(i, k): F(3*i*i-7*k+1, 3)*lam[k]**(r-1) for i, k in slots}
            for a in range(1, N//2-r-s+1):
                b = N-s-r-a
                h = a//4
                check("gaps", a+2*h <= min(N-2*s, N-2*r))
                check("duration", (N-2*s-a)+(N-2*r-a) == 2*b)
                v = sum(lam[i]**(N-r)*B[i, i] for i in ids)/Z

                def trace(M, gap):
                    return sum(lam[i]**(N-s-r-gap)*lam[k]**gap*M[i, k]*B[k, i]
                               for i, k in slots)/Z

                check("connected", trace(C, a) == trace(A, a)-u*v)
                Q = sum(lam[i]**(N-2*r-a)*lam[k]**a*B[k, i]**2
                        for i, k in slots)/Z
                for d in {0, h, -h}:
                    R = sum(lam[i]**(N-2*s-a-2*d)*lam[k]**(a+2*d)*C[i, k]**2
                            for i, k in slots)/Z
                    check("shifted square", trace(C, a+d)**2 <= Q*R)
                    abs_sum = sum(lam[i]**(b-d)*lam[k]**(a+d)*abs(C[i, k]*B[k, i])
                                  for i, k in slots)/Z
                    check("absolute", abs_sum**2 <= Q*R)
                for j in (1, 2, 3):
                    if h < 2*j:
                        continue
                    lhs = sum((-1)**(j-l)*comb(j, l)*trace(C, a+l) for l in range(j+1))
                    rhs = sum(lam[i]**b*lam[k]**a*(lam[k]/lam[i]-1)**j*C[i, k]*B[k, i]
                              for i, k in slots)/Z
                    check("difference", lhs == rhs)
                    # e>8/3 supplies the rational upper bound on (2j/e)^j.
                    for x in {lam[k]/lam[i] for i, k in slots}:
                        check("chord", (h*abs(x-1))**j <= F(3*j, 4)**j*(x**h+x**-h))
print("Wilson short arc limit:", sum(counts.values()), "exact checks passed")
