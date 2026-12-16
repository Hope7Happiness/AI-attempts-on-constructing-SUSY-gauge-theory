"""Finite arithmetic behind the moving Wilson exclusion on issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

tested = Counter()


def check(topic, ok):
    if not ok:
        raise AssertionError((topic, tested))
    tested[topic] += 1


def bounds():
    for k, i in product((5, 9, 17, 41), range(1, 7)):
        eps = F(1, k)
        g = eps**100
        rho = eps**-2
        h = F(i, 2)*g*g
        d = eps*g*g
        c_g2 = h-d
        delta = c_g2+d/4
        check('absorption', rho*g**4/d == eps**197)
        check('remainder', h-delta-2*rho*h*h-4*rho*delta**2 > d/2)
        check('inverse', d/4+4*rho*(d/4)**2 < d/2)
        for j in range(21):
            m = -c_g2*j/21
            b = m+c_g2
            check('strip', b > 0 and -m+b+d/4 == delta)
            check('seam', 0 < 1-1/(1+b) <= b)
            for r in (F(0), d/4, d, g*g, g, 1):
                # Exact surplus after using ||D_S u|| <= ||f|| + delta ||u||.
                check('twice squared', 2*(r+delta)**2 <= 4*(r*r+delta**2))
                check('shift square', (r+h)**2 <= 2*(r*r+h*h))
        R = int(eps/g)
        check('volume', eps**9*R**4 >= eps**13/(16*g**4) > g**-2)
        check('defect scale', g*g*eps**-2 == eps**198 < eps**9)
    check('moving exponent', F(201, 100) == 2+F(1, 100))
    for j in (1, 2):
        check('log-log', F(3*j, 2)-3*F(1, 12)*F(1, 4)
              == (F(23, 16) if j == 1 else F(47, 16)))


def conditioning():
    # A dependent law. Each full conditional chance is bounded, without
    # product independence. Clear the denominators before forming ratios.
    for n in range(2, 9):
        for k in (2*n+1, 3*n, 5*n):
            weight = {mask: F(1, k**mask.bit_count()*(1+mask.bit_count()))
                      for mask in range(1 << n)}
            for i in range(n):
                for mask, w in weight.items():
                    if mask & (1 << i):
                        continue
                    w1 = weight[mask | (1 << i)]
                    check('conditional', w1/(w+w1) <= F(1, k))
            total = sum(weight.values())
            check('good probability', weight[0]/total >= 1-F(n, k) >= F(1, 2))
            for mask, w in weight.items():
                check('event ratio', w/weight[0] <= F(2, k**mask.bit_count()))
            check('subset expansion',
                  sum(F(comb(n, r), k**r) for r in range(1, n+1)) == (1+F(1, k))**n-1)


def determinant(a):
    a = [list(row) for row in a]
    ans = F(1)
    for j in range(len(a)):
        piv = next((i for i in range(j, len(a)) if a[i][j]), None)
        if piv is None:
            return F(0)
        if piv != j:
            ans = -ans
            a[j], a[piv] = a[piv], a[j]
        t = a[j][j]
        ans *= t
        for i in range(j+1, len(a)):
            r = a[i][j]/t
            for l in range(j, len(a)):
                a[i][l] -= r*a[j][l]
    return ans


def ring(a, w):
    # Directed cycle. The conjugate block is the transpose at 1/w.
    n = len(a)
    return [[a[i] if i == j else (-w if i == n-1 and j == 0 else
             F(-1) if j == i+1 else F(0)) for j in range(n)] for i in range(n)]


def reciprocal():
    zeros, negatives = 0, 0
    for n in range(2, 7):
        for h in (F(1, 2), F(1), F(2)):
            for j in range(1, n+1):
                a = [1+h]*n
                U = prod(a)
                q = (1+h/2)**(-n)
                check('exterior roots', 0 < 1/U < q < 1 < 1/q < U)
                for t in [F(-2), F(0), F(1, 2), F(1), F(3, 2), F(2)]:
                    at = [v-(h*t if l < j else 0) for l, v in enumerate(a)]
                    V = prod(at)
                    vals = {}
                    for w in (-1/q, -1, -q, q, 1, 1/q):
                        w = F(w)
                        M, Mt = ring(a, w), ring(at, w)
                        check('shifted', determinant(M) == U-w != 0)
                        check('polynomial', determinant(Mt) == V-w)
                        num = determinant(Mt)*determinant(ring(at, 1/w))
                        den = determinant(M)*determinant(ring(a, 1/w))
                        check('reciprocity', den == U**2*(1-w/U)*(1-1/(w*U)))
                        check('restoration', num == V*V-V*(w+1/w)+1)
                        vals[w] = num/den
                    for w in (F(-1), F(1)):
                        check('signed square', (V-w)**2 == (U-w)**2*vals[w])
                    # A zero of the sum need not be a zero of the difference.
                    check('division identity', ((V-1)**2-(V+1)**2)/(2*U)
                          == ((V-1)-(V+1))*V/U)
                    check('square zero', V != 0 or vals[1]*(U-1)**2 == 1)
                    zeros += int(t == 1 and V == 1)
                    negatives += int(V-1 < 0)
                    if t == 1:
                        check('unshifted difference', abs((V-1)-(V+1)) <= 2*q*(U+1))
    check('zero and negative cases', zeros > 0 and negatives > 0)


def pairs():
    for n in range(1, 6):
        for k in range(2, 8):
            q = F(1, 1000*k**3)
            for u in product((-q, q/2, q), repeat=n):
                p = prod((1-r)/(1+r) for r in u)
                check('ratio', p > 0 and abs(p-1) <= 8*n*q)
                for w in (-1, 1):
                    lhs = prod((1-r*w)*(1-F(r, w)) for r in u)
                    check('real endpoints', lhs == prod(1-r*w for r in u)**2)
            for j in range(1, 17):
                check('Laurent tail', sum(4*q**s for s in range(1, j+1, 2))
                      <= 4*q/(1-q))


if __name__ == '__main__':
    bounds()
    conditioning()
    reciprocal()
    pairs()
    print(dict(tested))
    print(sum(tested.values()), 'exact checks passed')
